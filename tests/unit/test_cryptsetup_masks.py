# SPDX-License-Identifier: MIT
# Assisted by OpenCode using model GPT-6.2 Astra
"""Verify mask selection, lifetime and failure cleanup on a real temporary tree."""
import errno
import fcntl
import os
import shutil
import stat
import sys
import tempfile
import unittest

try:
    from unittest import mock
except ImportError:
    import mock

from ansible.module_utils.storage_lsr.cryptsetup import CryptsetupMasks


class Device(object):
    def __init__(self, name, parents=(), map_name=None):
        self.path = '/dev/' + name
        self.ancestors = set([self])
        for parent in parents:
            self.ancestors.update(parent.ancestors)
        self.original_format = mock.Mock(type='luks' if map_name else 'ext4', exists=True, map_name=map_name)


class TestCryptsetupMasks(unittest.TestCase):
    def setUp(self):
        directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, directory)
        self.units = os.path.join(directory, 'units')
        os.mkdir(self.units)
        crypttab = os.path.join(directory, 'crypttab')
        with open(crypttab, 'w') as stream:
            stream.write('# comment\nbroken\none UUID=one -\ntwo /dev/vg/two - noauto\n')
        paths = mock.patch.multiple(CryptsetupMasks, unit_dir=self.units, crypttab=crypttab,
                                    lock_path=os.path.join(directory, 'lock'))
        paths.start()
        self.addCleanup(paths.stop)
        self.pool = Device('pool')
        self.one = Device('pool/one', [self.pool], 'one')
        self.two = Device('pool/two', [self.pool])
        self.raw = {'UUID=one': self.one, '/dev/vg/two': self.two}
        self.unit_source = '/dev/disk/by-uuid/source'
        self.tree = mock.Mock()
        self.tree.resolve_device.side_effect = self.raw.get
        self.run_program = mock.Mock(side_effect=self.command)
        self.states = {}
        self.reloads = 0

    def path(self, name):
        return os.path.join(self.units, 'systemd-cryptsetup@' + name + '.service')

    def new_guard(self, enabled=True):
        return CryptsetupMasks(self.tree, enabled, self.run_program)

    def command(self, args, **kwargs):
        if args == ['udevadm', 'settle']:
            return 0, ''
        if args[0] == 'systemd-escape':
            if '--unescape' in args:
                self.assertEqual(args[-1], r'dev-disk-by\x2duuid-source')
                return 0, self.unit_source
            self.assertEqual(args[:-1], ['systemd-escape', '--'])
            return 0, args[-1].replace('-', r'\x2d') + '\n'
        if 'BindsTo' in args:
            return 0, 'BindsTo="dev-disk-by\\\\x2duuid-source.device"\nRequires=-.mount'
        if args[1] == 'daemon-reload':
            self.reloads += 1
            return 0, ''
        self.assertEqual(args[1], 'show')
        state = self.states.get(args[-1])
        if state is None:
            state = 'masked' if os.path.islink(os.path.join(self.units, args[-1])) else 'loaded'
        return 0, 'LoadState=' + state

    def test_siblings_actions_and_disappearing_devices(self):
        guard = self.new_guard()
        self.raw.clear()
        guard.protect([Device('pool/sibling', [self.pool])])
        self.assertFalse(self.run_program.called)
        guard.protect([Device('mapper/one', [self.one])])
        self.assertEqual(os.readlink(self.path('one')), '/dev/null')
        self.assertFalse(os.path.lexists(self.path('two')))
        guard.protect([self.one])
        self.assertEqual(self.reloads, 1)
        guard.protect([self.pool])
        self.assertEqual(os.readlink(self.path('two')), '/dev/null')
        self.assertEqual(self.reloads, 2)
        guard.restore()
        self.assertEqual(os.listdir(self.units), [])
        self.assertEqual(self.reloads, 3)

    def test_future_backing_path(self):
        del self.raw['/dev/vg/two']
        guard = self.new_guard()
        self.raw['/dev/vg/two'] = self.two
        guard.protect([self.two])
        self.assertTrue(os.path.islink(self.path('two')))
        guard.restore()

    def test_reset_followed_by_planned_removal(self):
        self.pool.device_id = 'LVM-pool'
        guard = self.new_guard()
        rebuilt_pool = Device('new-alias')
        rebuilt_pool.device_id = self.pool.device_id
        self.raw.clear()
        guard.protect([rebuilt_pool])
        self.assertTrue(os.path.islink(self.path('one')))
        self.assertTrue(os.path.islink(self.path('two')))
        guard.restore()

    def test_reset_uses_current_ancestry(self):
        guard = self.new_guard()
        new_pool = Device('other-pool')
        self.raw['/dev/vg/two'] = Device('pool/two', [new_pool])
        guard.protect([Device('pool')])
        self.assertTrue(os.path.islink(self.path('one')))
        self.assertFalse(os.path.lexists(self.path('two')))
        guard.protect([new_pool])
        self.assertTrue(os.path.islink(self.path('two')))
        guard.restore()

    def test_explicit_foreign_name_takes_precedence_over_a_blivet_default(self):
        self.one.original_format.map_name = 'two'
        guard = self.new_guard()
        guard.protect([self.one])
        self.assertTrue(os.path.islink(self.path('one')))
        self.assertFalse(os.path.lexists(self.path('two')))
        guard.restore()

    def test_unlisted_unit_matches_its_backing_device(self):
        device = Device('outside', [self.pool], 'kernel-configured')
        self.raw[self.unit_source] = device
        guard = self.new_guard()
        guard.protect([device])
        self.assertTrue(os.path.islink(self.path(r'kernel\x2dconfigured')))
        guard.restore()

    def test_unlisted_unit_after_planned_removal(self):
        target = Device('pool/target', [self.pool], 'target')
        sibling = Device('pool/sibling', [self.pool], 'sibling')
        self.raw[self.unit_source] = target
        guard = self.new_guard()
        self.addCleanup(guard.restore)
        del self.raw[self.unit_source]

        # Both units depend on the target LV. Planning removed it from Blivet,
        # but its UUID link and LV path still identify the same block device.
        numbers = {self.unit_source: os.makedev(253, 1), target.path: os.makedev(253, 1),
                   sibling.path: os.makedev(253, 2)}
        real_stat = os.stat

        def stat_device(path, *args, **kwargs):
            if path in numbers:
                return mock.Mock(st_mode=stat.S_IFBLK, st_rdev=numbers[path])
            return real_stat(path, *args, **kwargs)

        with mock.patch.object(os, 'stat', side_effect=stat_device):
            guard.protect([target, sibling])
        self.assertTrue(os.path.islink(self.path('target')))
        self.assertFalse(os.path.lexists(self.path('sibling')))

    def test_unlisted_unit_needs_an_identifiable_block_device(self):
        device = Device('outside', [self.pool], 'outside')
        device.path = os.path.join(self.units, 'not-a-block-device')
        self.unit_source = device.path
        guard = self.new_guard()
        self.addCleanup(guard.restore)
        guard.protect([device])  # Missing node.
        with open(device.path, 'w'):
            guard.protect([device])  # Regular file.
        self.assertFalse(os.path.lexists(self.path('outside')))

    def test_unlisted_unit_named_for_another_disk(self):
        self.raw[self.unit_source] = self.two
        guard = self.new_guard()
        guard.protect([Device('outside', [self.pool], 'looks-managed')])
        self.assertFalse(os.path.lexists(self.path(r'looks\x2dmanaged')))
        guard.restore()

    def test_disabled_guard_and_non_systemd(self):
        for enabled, has_systemd in [(False, True), (True, False)]:
            with mock.patch.object(CryptsetupMasks, 'unit_dir', self.units if has_systemd else '/nonexistent/lsr'):
                guard = self.new_guard(enabled)
                guard.protect([self.one])
                guard.restore()
        self.assertFalse(self.tree.resolve_device.called)
        self.assertFalse(self.run_program.called)

    def test_admin_masks_are_not_owned(self):
        os.symlink('/dev/null', self.path('one'))
        for state in ('masked', 'loaded\nUnitFileState=masked-runtime'):
            self.states[os.path.basename(self.path('two'))] = state
            guard = self.new_guard()
            guard.protect([self.pool])
            guard.restore()
        self.assertTrue(os.path.islink(self.path('one')))
        self.assertFalse(os.path.lexists(self.path('two')))
        self.assertEqual(self.reloads, 0)

    def test_new_crypttab_entry_and_missing_inferred_unit(self):
        def absent_until_masked(args, **kwargs):
            if args[:2] == ['systemctl', 'show'] and not os.path.lexists(os.path.join(self.units, args[-1])):
                return 4, 'LoadState=not-found'
            return self.command(args, **kwargs)
        self.run_program.side_effect = absent_until_masked
        guard = self.new_guard()
        guard.protect([self.one, Device('outside', [self.pool], 'no-such-unit')])
        self.assertTrue(os.path.islink(self.path('one')))
        self.assertFalse(os.path.lexists(self.path(r'no\x2dsuch\x2dunit')))
        guard.restore()

    def test_partial_failure_does_not_remove_existing_unit(self):
        with open(self.path('two'), 'w') as stream:
            stream.write('local service')
        guard = self.new_guard()
        with self.assertRaises(OSError):
            guard.protect([self.pool])
        self.assertTrue(os.path.islink(self.path('one')))
        guard.restore()
        self.assertEqual(os.listdir(self.units), [os.path.basename(self.path('two'))])

    def test_replaced_link_is_not_removed(self):
        guard = self.new_guard()
        guard.protect([self.one])
        os.rename(self.path('one'), self.path('aside'))
        os.symlink('/dev/null', self.path('one'))
        guard.restore()
        self.assertTrue(os.path.islink(self.path('one')))

    def test_mask_replaced_during_publication_is_not_owned(self):
        link = os.link

        def publish_and_replace(source, dest, **kwargs):
            if sys.version_info[0] >= 3:
                self.assertIs(kwargs.get('follow_symlinks'), False)
            link(source, dest, **kwargs)
            os.unlink(dest)
            os.symlink('/dev/null', dest)

        guard = self.new_guard()
        with mock.patch.object(os, 'link', side_effect=publish_and_replace):
            guard.protect([self.one])
        guard.restore()
        self.assertEqual(os.listdir(self.units), [os.path.basename(self.path('one'))])
        self.assertEqual(os.readlink(self.path('one')), '/dev/null')

    def test_lock_held_until_masks_restored(self):
        guard = self.new_guard()
        guard.protect([self.one])
        self.assertEqual(os.stat(guard.lock_path).st_mode & 0o077, 0)
        self.assertTrue(fcntl.fcntl(guard.lock, fcntl.F_GETFD) & fcntl.FD_CLOEXEC)
        with open(guard.lock_path, 'a') as other:
            with self.assertRaises(IOError) as busy:
                fcntl.flock(other, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.assertIn(busy.exception.errno, (errno.EAGAIN, errno.EACCES))
            guard.restore()
            fcntl.flock(other, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def test_ineffective_mask_fails_and_is_cleaned(self):
        self.states[os.path.basename(self.path('one'))] = 'loaded'
        guard = self.new_guard()
        with self.assertRaises(RuntimeError):
            guard.protect([self.one])
        guard.restore()
        self.assertFalse(os.path.lexists(self.path('one')))

    def test_failed_reload_still_allows_cleanup(self):
        def fail_reload(args, **kwargs):
            if args[1] == 'daemon-reload':
                return 1, 'reload failed'
            return self.command(args, **kwargs)
        self.run_program.side_effect = fail_reload
        guard = self.new_guard()
        with self.assertRaises(RuntimeError):
            guard.protect([self.one])
        with self.assertRaises(RuntimeError):
            guard.restore()
        self.assertEqual(os.listdir(self.units), [])
        self.assertIsNone(guard.lock)

    def test_settle_failure_is_reported_after_restoration(self):
        def fail_settle(args, **kwargs):
            if args == ['udevadm', 'settle']:
                self.assertTrue(os.path.islink(self.path('one')))
                raise OSError(errno.ENOENT, 'udevadm missing')
            return self.command(args, **kwargs)
        self.run_program.side_effect = fail_settle
        guard = self.new_guard()
        guard.protect([self.one])
        with self.assertRaises(RuntimeError) as error:
            guard.restore()
        self.assertIn('udevadm missing', str(error.exception))
        self.assertEqual(os.listdir(self.units), [])
        self.assertEqual(self.reloads, 2)
