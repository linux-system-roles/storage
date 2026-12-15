# SPDX-License-Identifier: MIT
# Assisted by OpenCode using model GPT-6.2 Astra
"""Temporarily prevent systemd from unlocking devices being changed by Blivet."""
from __future__ import absolute_import, division, print_function

__metaclass__ = type

import errno
import fcntl
import os
import shutil
import stat
import sys
import tempfile


def _device_id(device):
    # Blivet 3.9 added device_id; older releases expose the block device path.
    return getattr(device, 'device_id', None) or device.path


def _backing_ids(device):
    if device is not None:
        return _device_id(device), {_device_id(parent) for parent in device.ancestors}
    return None


def _block_device_number(path):
    try:
        info = os.stat(path)
    except OSError as exc:
        if exc.errno in (errno.ENOENT, errno.ENOTDIR):
            return None
        raise
    return info.st_rdev if stat.S_ISBLK(info.st_mode) else None


class CryptsetupMasks(object):
    unit_dir = '/run/systemd/system'
    lock_path = '/run/linux-system-roles-storage-cryptsetup.lock'
    crypttab = '/etc/crypttab'

    def __init__(self, tree, enabled, run_program):
        self.tree = tree
        self.enabled = enabled and os.path.isdir(self.unit_dir)
        self.run_program = run_program
        self.entries = []
        self.owned = {}
        self.private_dir = None
        self.lock = None
        if self.enabled and os.path.exists(self.crypttab):
            with open(self.crypttab) as stream:
                for line in stream:
                    fields = line.split()
                    if len(fields) >= 2 and not fields[0].startswith('#'):
                        name, source = fields[:2]
                        self.entries.append((name, source, _backing_ids(tree.resolve_device(source))))

    def _command(self, args):
        rc, output = self.run_program(args, stderr_to_stdout=True)
        if rc:
            raise RuntimeError("%s failed: %s" % (' '.join(args), output.strip()))
        return output.strip()

    def _state(self, unit):
        # Older systemctl lacks --value and may return nonzero for not-found.
        args = ['systemctl', 'show', '-p', 'LoadState', '-p', 'UnitFileState', unit]
        rc, output = self.run_program(args, stderr_to_stdout=True)
        props = dict(line.split('=', 1) for line in output.splitlines() if '=' in line)
        if props.get('UnitFileState') in ('masked', 'masked-runtime'):
            return 'masked'
        if props.get('LoadState') == 'not-found':
            return 'not-found'
        if rc or not props.get('LoadState'):
            raise RuntimeError("cannot determine state of %s: %s" % (unit, output.strip()))
        return props['LoadState']

    def _matches_backing_device(self, path, backing_devices):
        device = self.tree.resolve_device(path)
        if device is not None:
            device_id = _device_id(device)
            return any(_device_id(backing) == device_id for backing in backing_devices)

        # A planned destroy removes the LV from Blivet before it removes the
        # block device. The unit and the LV may refer to different /dev aliases.
        number = _block_device_number(path)
        return number is not None and any(
            _block_device_number(backing.path) == number for backing in backing_devices)

    def _uses_backing_device(self, unit, backing_devices):
        # A default Blivet mapper name may also be the name of a local unit
        # for another disk. For units outside crypttab, verify the dependency.
        output = self._command(['systemctl', 'show', '-p', 'BindsTo', '-p', 'Requires', unit])
        for line in output.splitlines():
            for value in line.partition('=')[2].split():
                # Newer systemctl quotes unit names containing backslashes.
                dependency = value.strip('"').replace('\\\\', '\\')
                if dependency.startswith('dev-') and dependency.endswith('.device'):
                    path = self._command(['systemd-escape', '--unescape', '--path', '--', dependency[:-7]])
                    if self._matches_backing_device(path, backing_devices):
                        return True
        return False

    def _install_mask(self, unit):
        if self.private_dir is None:
            self.private_dir = tempfile.mkdtemp(prefix='.lsr-cryptsetup-', dir=self.unit_dir)
            os.symlink('/dev/null', os.path.join(self.private_dir, 'mask'))
        # Pin the inode until restore. Publish the symlink itself without
        # following /dev/null or replacing a destination that appeared meanwhile.
        source = os.path.join(self.private_dir, 'mask')
        created = os.lstat(source)
        path = os.path.join(self.unit_dir, unit)
        try:
            if sys.version_info[0] == 2:
                os.link(source, path)  # Python 2 calls Linux link(2), which never follows the source.
            else:
                os.link(source, path, follow_symlinks=False)
        except OSError as exc:
            if exc.errno == errno.EEXIST and self._state(unit) == 'masked':
                return False
            raise
        self.owned[unit] = created
        return True

    def protect(self, devices):
        if not self.enabled or not devices:
            return

        # Compare actual ancestors in either direction, not common disks:
        # changing one LV does not mean changing its siblings in the same VG.
        touched = set(devices)
        touched_ids = {_device_id(dev) for dev in touched}
        ancestors = {parent for dev in touched for parent in dev.ancestors}
        ancestor_ids = {_device_id(dev) for dev in ancestors}
        names = set()
        for name, source, original in self.entries:
            # A reset rebuilds the objects; a planned destroy can remove the
            # source entirely. Use the current ancestry when available.
            backing = _backing_ids(self.tree.resolve_device(source)) or original
            if backing is None:
                continue
            backing_id, backing_ancestors = backing
            if backing_id in ancestor_ids or not touched_ids.isdisjoint(backing_ancestors):
                names.add(name)
        # Also recognize units for existing LUKS formats discovered by Blivet
        # even if they were configured outside /etc/crypttab.
        configured_names = {entry[0] for entry in self.entries}
        inferred = {}
        for dev in ancestors:
            fmt = dev.original_format
            if fmt.type == 'luks' and fmt.exists and fmt.map_name and fmt.map_name not in configured_names:
                inferred.setdefault(fmt.map_name, set()).add(dev)
        if not names and not inferred:
            return

        if self.lock is None:
            # A second role invocation must not borrow a mask which its owner
            # will remove before that second storage transaction finishes.
            self.lock = os.open(self.lock_path, os.O_CREAT | os.O_RDWR, 0o600)
            fcntl.fcntl(self.lock, fcntl.F_SETFD, fcntl.FD_CLOEXEC)
            fcntl.flock(self.lock, fcntl.LOCK_EX)
        added = []
        for name in sorted(names.union(inferred)):
            # systemd 219 rejects --template for systemd-cryptsetup@.service.
            instance = self._command(['systemd-escape', '--', name])
            unit = 'systemd-cryptsetup@%s.service' % instance
            if unit in self.owned:
                continue
            state = self._state(unit)
            # A reload can generate a just-added crypttab entry for the first
            # time. Protect it before reloading; skip absent inferred names.
            if state == 'masked':
                continue
            if name in inferred and (state == 'not-found' or not self._uses_backing_device(unit, inferred[name])):
                continue
            if self._install_mask(unit):
                added.append(unit)
        if added:
            self._command(['systemctl', 'daemon-reload'])
            for unit in added:
                if self._state(unit) != 'masked':
                    raise RuntimeError("runtime mask did not take effect for %s" % unit)

    def restore(self):
        errors = []
        try:
            if self.owned:
                # Last device events (including those from failed actions)
                # still need to see the masks while udev processes them.
                try:
                    self._command(['udevadm', 'settle'])
                except Exception as exc:
                    errors.append(str(exc))
            for unit, created in self.owned.items():
                path = os.path.join(self.unit_dir, unit)
                try:
                    if os.path.samestat(created, os.lstat(path)):
                        os.unlink(path)
                except OSError as exc:
                    if exc.errno != errno.ENOENT:
                        errors.append(str(exc))
            if self.owned:
                try:
                    self._command(['systemctl', 'daemon-reload'])
                except Exception as exc:
                    errors.append(str(exc))
        finally:
            if self.private_dir is not None:
                try:
                    shutil.rmtree(self.private_dir)
                except OSError as exc:
                    errors.append(str(exc))
                self.private_dir = None
            self.owned.clear()
            if self.lock is not None:
                os.close(self.lock)
                self.lock = None
        if errors:
            raise RuntimeError('; '.join(errors))
