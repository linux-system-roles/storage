#!/usr/bin/python
# Assisted by OpenCode using model GPT-6.1 Sol
from __future__ import absolute_import, division, print_function

__metaclass__ = type

ANSIBLE_METADATA = {
    'metadata_version': '1.1',
    'status': ['preview'],
    'supported_by': 'community'
}

DOCUMENTATION = '''
---
module: blivet

short_description: Module for management of linux block device stacks

version_added: "2.13.0"

description:
    - "WARNING: Do not use this module directly! It is only for role internal use."
    - "Module configures storage pools and volumes to match the state specified
       in input parameters."

options:
    pools:
        description: pools
        type: list
        elements: dict
        suboptions:
            disks:
                description: disks
                type: list
                default: []
                elements: str
            encryption:
                description: encryption
                type: bool
            encryption_cipher:
                description: encryption_cipher
                type: str
                required: false
            encryption_key:
                description: encryption_key file, not the actual key
                type: str
                required: false
            encryption_key_size:
                description: encryption_key_size
                type: int
                required: false
            encryption_luks_version:
                description: encryption_luks_version
                type: str
                required: false
            encryption_password:
                description: encryption_password
                type: str
                required: false
            encryption_clevis_pin:
                description: encryption_clevis_pin
                type: str
            encryption_tang_url:
                description: encryption_tang_url
                type: str
            encryption_tang_thumbprint:
                description: encryption_tang_thumbprint
                type: str
            grow_to_fill:
                description: grow_to_fill
                type: bool
            name:
                description: name
                type: str
            raid_level:
                description: raid_level
                type: str
                required: false
            raid_device_count:
                description: raid_device_count
                type: int
                required: false
            raid_spare_count:
                description: raid_spare_count
                type: int
                required: false
            raid_metadata_version:
                description: raid_metadata_version
                type: str
                required: false
            raid_chunk_size:
                description: raid_chunk_size
                type: str
                required: false
            shared:
                description: shared
                type: bool
            state:
                description: state
                type: str
                default: present
                choices: ['present', 'absent']
            type:
                description: type
                type: str
            volumes:
                description: volumes
                type: list
                default: []
                elements: dict
                suboptions:
                    crypttab_options:
                        description: Comma-separated options for the LUKS volume in /etc/crypttab
                        type: str
                    encryption_tpm2:
                        description: Enroll a systemd TPM2 token for this LUKS2 volume
                        type: dict
                        suboptions:
                            pcrs:
                                description: PCR indices to bind (0 through 23)
                                type: list
                                elements: int
                                required: true
                            mode:
                                description: Keep existing unlock methods or create a new TPM-only volume
                                type: str
                                choices: [enroll, only]
                                default: enroll
                    encryption:
                        description: encryption
                        type: bool
                    encryption_cipher:
                        description: encryption_cipher
                        type: str
                    encryption_key:
                        description: encryption_key file, not the actual key
                        type: str
                    encryption_key_size:
                        description: encryption_key_size
                        type: int
                    encryption_luks_version:
                        description: encryption_luks_version
                        type: str
                    encryption_password:
                        description: encryption_password
                        type: str
                    fs_create_options:
                        description: fs_create_options
                        type: str
                    fs_label:
                        description: fs_label
                        type: str
                    fs_type:
                        description: fs_type
                        type: str
                    mount_options:
                        description: mount_options
                        type: str
                    mount_point:
                        description: mount_point
                        type: str
                    mount_user:
                        description: mount_user
                        type: str
                        required: false
                    mount_group:
                        description: mount_group
                        type: str
                        required: false
                    mount_mode:
                        description: mount_mode
                        type: str
                        required: false
                    name:
                        description: name
                        type: str
                    raid_level:
                        description: raid_level
                        type: str
                        required: false
                    size:
                        description: size
                        type: str
                    state:
                        description: state
                        type: str
                        default: present
                        choices: ['present', 'absent']
                    type:
                        description: type
                        type: str
                    cached:
                        description: cached
                        type: bool
                    cache_devices:
                        description: cache_devices
                        type: list
                        default: []
                        elements: str
                    cache_mode:
                        description: cache_mode
                        type: str
                        required: false
                    cache_size:
                        description: cache_size
                        type: str
                        required: false
                    compression:
                        description: compression
                        type: bool
                        required: false
                    deduplication:
                        description: deduplication
                        type: bool
                        required: false
                    raid_disks:
                        description: raid_disks
                        type: list
                        default: []
                        elements: str
                    raid_stripe_size:
                        description: raid_stripe_size
                        type: str
                        required: false
                    thin_pool_name:
                        description: thin_pool_name
                        type: str
                        required: false
                    thin_pool_size:
                        description: thin_pool_size
                        type: str
                        required: false
                    thin:
                        description: thin
                        type: bool
                        default: false
                    vdo_pool_size:
                        description: vdo_pool_size
                        type: str
                        required: false
                    part_type:
                        description: part_type
                        type: str
    volumes:
        description: volumes
        type: list
        elements: dict
        suboptions:
            crypttab_options:
                description: Comma-separated options for the LUKS volume in /etc/crypttab
                type: str
            encryption_tpm2:
                description: Enroll a systemd TPM2 token for this LUKS2 volume
                type: dict
                suboptions:
                    pcrs:
                        description: PCR indices to bind (0 through 23)
                        type: list
                        elements: int
                        required: true
                    mode:
                        description: Keep existing unlock methods or create a new TPM-only volume
                        type: str
                        choices: [enroll, only]
                        default: enroll
            encryption:
                description: encryption
                type: bool
            encryption_cipher:
                description: encryption_cipher
                type: str
                required: false
            encryption_key:
                description: encryption_key file, not the actual key
                type: str
                required: false
            encryption_key_size:
                description: encryption_key_size
                type: int
                required: false
            encryption_luks_version:
                description: encryption_luks_version
                type: str
                required: false
            encryption_password:
                description: encryption_password
                type: str
                required: false
            fs_create_options:
                description: fs_create_options
                type: str
            fs_label:
                description: fs_label
                type: str
            fs_type:
                description: fs_type
                type: str
            mount_options:
                description: mount_options
                type: str
            mount_point:
                description: mount_point
                type: str
            mount_user:
                description: mount_user
                type: str
                required: false
            mount_group:
                description: mount_group
                type: str
                required: false
            mount_mode:
                description: mount_mode
                type: str
                required: false
            name:
                description: name
                type: str
            raid_level:
                description: raid_level
                type: str
                required: false
            size:
                description: size
                type: str
            state:
                description: state
                type: str
                default: present
                choices: ['present', 'absent']
            type:
                description: type
                type: str
            disks:
                description: disks
                type: list
                default: []
                elements: str
            raid_device_count:
                description: raid_device_count
                type: int
                required: false
            raid_spare_count:
                description: raid_spare_count
                type: int
                required: false
            raid_metadata_version:
                description: raid_metadata_version
                type: str
                required: false
            raid_chunk_size:
                description: raid_chunk_size
                type: str
                required: false
    packages_only:
        description: packages_only
        type: bool
        default: false
    disklabel_type:
        description:
            - |
              disklabel type string (eg: 'gpt') to use, overriding the built-in logic in blivet
        type: str
        required: false
    safe_mode:
        description:
            - boolean indicating that we should fail rather than implicitly/automatically
              removing devices or formatting
        type: bool
        default: true
    pool_defaults:
        description: pool_defaults
        type: dict
    volume_defaults:
        description: volume_defaults
        type: dict
    use_partitions:
        description: boolean indicating whether to create partitions on disks for pool backing devices
        type: bool
        required: false
    destroy_partition_device:
        description: boolean indicating whether to destroy partition devices when removing pools
        type: bool
        default: true
    diskvolume_mkfs_option_map:
        description:
            - dict which maps filesystem names to additional mkfs options that should be used
              when creating a disk volume (that is, a whole disk filesystem)
        type: dict
        default: {}
    uses_kmod_kvdo:
        description:
            - bool - set if platform uses_kmod_kvdo
        type: bool
        default: false
author:
    - David Lehman (@dwlehman)
'''

EXAMPLES = '''
- name: Manage devices
  blivet:
    pools:
      - name: "{{ app_pool }}"
        disks: ["sdd", "sde"]
        volumes:
          - name: shared
            size: "10 GiB"
            mount_point: /opt/{{ app_pool }}/shared
          - name: web
            size: 8g
            mount_point: /opt/{{ app_pool }}/web
    volumes:
      - name: whole_disk1
        disks: ['sdc']
        mount_point: /whole_disk1
        fs_type: ext4
        mount_options: journal_checksum,async,noexec
'''

RETURN = '''
actions:
    description: list of dicts describing actions taken
    returned: success
    type: list
    elements: dict
leaves:
    description: list of paths to leaf devices
    returned: success
    type: list
    elements: dict
mounts:
    description: list of dicts describing mounts to set up
    returned: success
    type: list
    elements: dict
crypts:
    description: list of dicts describing crypttab entries to set up
    returned: success
    type: list
    elements: dict
tpm2_required:
    description: Whether any present volume requests TPM2 enrollment.
    returned: when checking packages for the requested storage
    type: bool
tpm2_enrollments:
    description: Pending enrollment requests with the backing device path, LUKS UUID, input indices and check-mode plan flag.
    returned: after managing the requested storage
    type: list
    elements: dict
pools:
    description: list of dicts describing the pools w/ device path for each volume
    returned: success
    type: list
    elements: dict
volumes:
    description: list of dicts describing the volumes w/ device path for each
    returned: success
    type: list
    elements: dict
'''

import copy
import errno
import logging
import os
import shutil
import tempfile
import traceback
import inspect
import re

BLIVET_PACKAGE = None
LIB_IMP_ERR3 = ""
LIB_IMP_ERR = ""

try:
    from blivet3 import Blivet
    from blivet3.callbacks import callbacks
    from blivet3 import devicelibs
    from blivet3 import devices
    from blivet3 import udev
    from blivet3.deviceaction import ActionConfigureFormat, ActionResizeFormat, ActionAddMember, ActionRemoveMember
    from blivet3.devicefactory import DEFAULT_THPOOL_RESERVE
    from blivet3.errors import LUKSError, RaidError
    from blivet3.flags import flags as blivet_flags
    from blivet3.formats import fslib, get_format
    from blivet3.partitioning import do_partitioning, parted
    from blivet3.size import Size
    from blivet3.static_data.lvm_info import pvs_info
    from blivet3.util import get_sysfs_attr, set_up_logging
    BLIVET_PACKAGE = 'blivet3'
except ImportError:
    LIB_IMP_ERR3 = traceback.format_exc()
    try:
        from blivet import Blivet
        from blivet.callbacks import callbacks
        from blivet import devicelibs
        from blivet import devices
        from blivet import udev
        from blivet.deviceaction import ActionConfigureFormat, ActionResizeFormat, ActionAddMember, ActionRemoveMember
        from blivet.devicefactory import DEFAULT_THPOOL_RESERVE
        from blivet.errors import LUKSError, RaidError
        from blivet.flags import flags as blivet_flags
        from blivet.formats import fslib, get_format
        from blivet.partitioning import do_partitioning, parted
        from blivet.size import Size
        from blivet.static_data.lvm_info import pvs_info
        from blivet.util import get_sysfs_attr, set_up_logging
        BLIVET_PACKAGE = 'blivet'
    except ImportError:
        LIB_IMP_ERR = traceback.format_exc()
        # make ansible-test import and compile tests happy

        class FakeDevices(object):
            def __getattr__(self, val):
                return val
        devices = FakeDevices()

from ansible.module_utils.basic import AnsibleModule
from ansible.module_utils.storage_lsr.argument_validator import STRING_TYPE, validate_parameters
from ansible.module_utils.storage_lsr.tpm2 import Enrollment, TPM2Error

if BLIVET_PACKAGE:
    from gi.repository import BlockDev, GLib  # pylint: disable=import-error

    blivet_flags.debug = True
    blivet_flags.allow_online_fs_resize = True
    blivet_flags.gfs2 = True
    set_up_logging()

    log = logging.getLogger(BLIVET_PACKAGE + ".ansible")

    # XXX add support for LVM RAID raid0 level
    devicelibs.lvm.raid_levels.add_raid_level(devicelibs.raid.RAID0)
    if "raid0" not in devicelibs.lvm.raid_seg_types:
        devicelibs.lvm.raid_seg_types.append("raid0")


MAX_TRIM_PERCENT = 2

use_partitions = None  # create partitions on pool backing device disks?
destroy_partition_device = None  # destroy partition backing devices when removing pools?
disklabel_type = None  # user-specified disklabel type
safe_mode = None       # do not remove any existing devices or formatting
check_mode = False
temporary_luks_formats = []
temporary_luks_udev = None
pool_defaults = dict()
volume_defaults = dict()

# names of parameters whose values the _update_from_device() methods can
# retrieve from an existing device; _apply_defaults() looks these up even
# when the role passes no default for them so that settings of pre-existing
# volumes and pools are reported in the module output
_COMMON_DEVICE_PARAM_NAMES = ('disks', 'encryption', 'encryption_key_size',
                              'encryption_key', 'encryption_cipher',
                              'encryption_luks_version')
_RAID_DEVICE_PARAM_NAMES = ('raid_chunk_size', 'raid_device_count',
                            'raid_level', 'raid_metadata_version',
                            'raid_spare_count')


def find_duplicate_names(dicts):
    """ Return a list of names that appear more than once in a list of dicts.

        Items can be a list of any dicts with a 'name' key; that's all we're
        looking at. """
    names = list()
    duplicates = list()
    for item in dicts:
        if item['name'] in names and item['name'] not in duplicates:
            duplicates.append(item['name'])
        else:
            names.append(item['name'])

    return duplicates


class BlivetAnsibleError(Exception):
    pass


# Assisted by OpenCode using model GPT-6.2 Astra
class CheckModeLUKSUdev(object):
    """Keep systemd from starting consumers of mappings opened only for inspection."""

    rules_dir = '/run/udev/rules.d'
    systemd_dir = '/run/systemd/system'

    def __init__(self, module):
        self.module = module
        self.directory = None
        self.dir_fd = None
        self.rule = None

    def _reload(self):
        rc, _unused, err = self.module.run_command(['udevadm', 'control', '--reload-rules'])
        if rc:
            raise BlivetAnsibleError("failed to reload temporary LUKS udev rule: %s" % err)

    def protect(self, name):
        if not os.path.isdir(self.systemd_dir):
            return
        if not name or '/' in name or '\x00' in name:
            raise BlivetAnsibleError("invalid temporary LUKS mapping name")

        if self.directory is None:
            try:
                os.mkdir(self.rules_dir, 0o755)
            except OSError as e:
                if e.errno != errno.EEXIST:
                    raise
            self.directory = tempfile.mkdtemp(prefix='99-zz-storage-luks-', dir=self.rules_dir)
            self.dir_fd = os.open(self.directory, os.O_RDONLY | os.O_DIRECTORY | getattr(os, 'O_CLOEXEC', 0))

        # Keep names out of udev syntax. The process-owned directory descriptor
        # makes the rule inert on exit, even if the module is interrupted.
        prefix = os.path.basename(self.directory) + '-'
        with open(os.path.join(self.directory, prefix + name), 'a'):
            pass
        if self.rule is None:
            with tempfile.NamedTemporaryFile(prefix='99-zz-storage-luks-', suffix='.rules',
                                             dir=self.rules_dir, mode='w', delete=False) as stream:
                self.rule = stream.name
                stream.write('SUBSYSTEM=="block", KERNEL=="dm-*", ENV{DM_UUID}=="CRYPT-LUKS*", '
                             'TEST=="/proc/%d/fd/%d/%s$env{DM_NAME}", ENV{SYSTEMD_READY}="0"\n'
                             % (os.getpid(), self.dir_fd, prefix))
            self._reload()

    def restore(self):
        if self.dir_fd is not None:
            os.close(self.dir_fd)
        if self.directory is not None:
            shutil.rmtree(self.directory)
        if self.rule is not None:
            os.unlink(self.rule)
            self._reload()


def get_existing_luks_map_name(blivet_obj, device):
    """Find an unambiguous, unused crypttab name for a closed LUKS device."""
    if not os.path.exists('/etc/crypttab'):
        return None

    entries = []
    with open('/etc/crypttab') as stream:
        for line in stream:
            if line.lstrip().startswith('#'):
                continue
            fields = line.split()
            if len(fields) >= 2:
                entries.append((fields[0], blivet_obj.devicetree.resolve_device(fields[1])))

    names = set(name for name, backing in entries if backing == device)
    if not names:
        return None
    if len(names) != 1:
        raise BlivetAnsibleError("ambiguous crypttab names for device '%s'" % device.path)

    name = names.pop()
    if any(entry_name == name and backing != device for entry_name, backing in entries):
        raise BlivetAnsibleError("ambiguous crypttab name '%s'" % name)
    if name in ('.', '..') or '/' in name or '\x00' in name:
        raise BlivetAnsibleError("invalid crypttab name '%s'" % name)

    path = '/dev/mapper/' + name
    if blivet_obj.devicetree.resolve_device(path) is not None or os.path.lexists(path):
        raise BlivetAnsibleError("crypttab name '%s' is already in use" % name)
    return name


class BlivetBase(object):
    blivet_device_class = None
    _type = None

    def __init__(self, blivet_obj, spec_dict):
        self._blivet = blivet_obj
        self._spec_dict = spec_dict
        self._device = None
        self._tpm = None

    def _get_format(self):
        # abstract method
        raise NotImplementedError()

    def _manage_one_encryption(self, device):
        ret = device
        # Make sure to handle adjusting both existing stacks and future stacks.
        if device == device.raw_device and self._spec_dict['encryption']:
            # add luks
            luks_name = "luks-%s" % device._name
            # Assisted by OpenCode using model GPT-6.1 Sol
            # New devices can already have a planned format that does not exist yet.
            if safe_mode and device.original_format.exists and (
                    device.original_format.type is not None
                    or device.original_format.name != get_format(None).name):
                raise BlivetAnsibleError("cannot remove existing formatting on device '%s' in safe mode due to adding encryption" %
                                         device._name)
            if not device.format.exists:
                fmt = device.format
            else:
                fmt = get_format(None)

            if self._tpm:
                if self._tpm.only and device.original_format.exists and (
                        device.original_format.type is not None or device.original_format.name != get_format(None).name):
                    raise TPM2Error("TPM-only creation requires a new or unformatted device")
                self._tpm.new(device.path)
            pending = self._tpm.pending if self._tpm else None
            fmt_args = dict(subsystem=pending.marker) if pending else {}
            luks = get_format("luks", name=luks_name,
                              cipher=self._spec_dict.get('encryption_cipher'),
                              key_size=self._spec_dict.get('encryption_key_size'),
                              luks_version=self._spec_dict.get('encryption_luks_version'),
                              passphrase=pending.password if pending else self._spec_dict.get('encryption_password') or None,
                              key_file=self._spec_dict.get('encryption_key') or None, **fmt_args)
            if pending and getattr(luks, 'subsystem', None) != pending.marker:
                raise TPM2Error("TPM-only creation requires Blivet with LUKS2 subsystem support")
            self._blivet.format_device(device, luks)

            if not device.format.has_key:
                raise BlivetAnsibleError("encrypted %s '%s' missing key/password" % (self._type, self._spec_dict['name']))

            luks_device = devices.LUKSDevice(luks_name,
                                             fmt=fmt,
                                             parents=[device])
            self._blivet.create_device(luks_device)
            ret = luks_device
        elif device != device.raw_device and not self._spec_dict['encryption']:
            # remove luks
            if safe_mode and (device.original_format.type is not None
                              or device.original_format.name != get_format(None).name):
                raise BlivetAnsibleError("cannot remove existing formatting on device '%s' in safe mode due to encryption removal" %
                                         device._name)
            if not device.format.exists:
                fmt = device.format
            else:
                fmt = get_format(None)

            ret = self._device.raw_device
            self._blivet.destroy_device(device)
            if fmt.type is not None:
                self._blivet.format_device(ret, fmt)

        # XXX: blivet has to store cipher, key_size, luks_version for existing before we
        #      can support re-encrypting based on changes to those parameters

        return ret

    def _new_mdarray(self, members, raid_name=""):

        if raid_name == "":
            raid_name = self._spec_dict["name"]

        raid_level = self._spec_dict["raid_level"]
        try:
            blivet_level = devicelibs.raid.get_raid_level(raid_level)
        except RaidError:
            raise BlivetAnsibleError("%s is not a valid RAID level" % raid_level)
        else:
            if len(members) < blivet_level.min_members:
                raise BlivetAnsibleError("not enough disks selected to create %s array, at least %d "
                                         "disks needed" % (raid_level, blivet_level.min_members))

        # calculate and verify active and spare devices counts
        active_count = len(members)
        spare_count = 0

        requested_actives = self._spec_dict.get("raid_device_count")
        requested_spares = self._spec_dict.get("raid_spare_count")

        if requested_actives is not None and requested_spares is not None:
            if (requested_actives + requested_spares != len(members)
                or requested_actives < 0 or requested_spares < 0):  # noqa: E129
                raise BlivetAnsibleError("failed to set up '%s': cannot create RAID "
                                         "with %s members (%s active and %s spare)"
                                         % (self._spec_dict["name"], len(members),
                                            requested_actives, requested_spares))

        if requested_actives is not None:
            active_count = requested_actives
            spare_count = len(members) - active_count

        if requested_spares is not None:
            spare_count = requested_spares
            active_count = len(members) - spare_count

        # get chunk_size
        chunk_size = self._spec_dict.get("raid_chunk_size")
        chunk_size = Size(chunk_size) if chunk_size is not None else None

        # chunk size should be divisible by 4 KiB but mdadm ignores that. why?
        if chunk_size is not None and chunk_size % Size("4 KiB") != Size(0):
            raise BlivetAnsibleError("chunk size must be multiple of 4 KiB")

        try:
            raid_array = self._blivet.new_mdarray(name=raid_name,
                                                  level=raid_level,
                                                  member_devices=active_count,
                                                  total_devices=len(members),
                                                  parents=members,
                                                  chunk_size=chunk_size,
                                                  metadata_version=self._spec_dict.get("raid_metadata_version"),
                                                  fmt=self._get_format())
        except ValueError as e:
            raise BlivetAnsibleError("cannot create RAID '%s': %s" % (raid_name, str(e)))

        return raid_array


class BlivetVolume(BlivetBase):
    _type = "volume"

    _device_param_names = _COMMON_DEVICE_PARAM_NAMES + (
        'fs_type', 'fs_label', 'mount_point', 'size')

    def __init__(self, blivet_obj, volume, bpool=None):
        super(BlivetVolume, self).__init__(blivet_obj, volume)
        self._blivet_pool = bpool

    @property
    def _volume(self):
        return self._spec_dict

    @property
    def required_packages(self):
        packages = list()
        if not self.ultimately_present:
            return packages

        if self.__class__.blivet_device_class is not None:
            packages.extend(self.__class__.blivet_device_class._packages)

        fmt = get_format(self._volume.get('fs_type'))
        packages.extend(fmt.packages)
        if self._volume.get('encryption'):
            packages.extend(get_format('luks').packages)
        if self._volume.get('compression') or self._volume.get('deduplication'):
            packages.append('vdo')
            if uses_kmod_kvdo:
                packages.append('kmod-kvdo')
        return packages

    @property
    def ultimately_present(self):
        """ Should this volume be present when we are finished? """
        return (self._volume.get('state', 'present') == 'present'
                and (self._blivet_pool is None or self._blivet_pool.ultimately_present))

    def _type_check(self):  # pylint: disable=no-self-use
        """ Is self._device of the correct type? """
        return True

    def _get_device_id(self):
        """ Return an identifier by which to try looking the volume up. """
        return self._volume['name']

    def _look_up_device(self):
        """ Try to look up this volume in blivet's device tree. """
        if self._device:
            return

        device_id = self._get_device_id()
        if device_id is None:
            return

        device = self._blivet.devicetree.resolve_device(device_id)
        if device is None:
            return

        if device.format.type == 'luks':
            if self._tpm:
                self._tpm.existing(device.path, device.format.uuid)
            # Assisted by OpenCode using models GPT-6.1 Sol, GPT-6.2 Astra
            # Keep both formats configured for subsequent action processing.
            for fmt in (device.format, device.original_format):
                if self._volume.get('encryption_key'):
                    if hasattr(fmt, '_key_file'):
                        # Older Blivet exposes this field through a read-only property.
                        fmt._key_file = self._volume['encryption_key']
                    else:
                        fmt.key_file = self._volume['encryption_key']
                if self._volume.get('encryption_password'):
                    fmt.passphrase = self._volume['encryption_password']
                if self._tpm and self._tpm.pending and self._tpm.token is None:
                    fmt.passphrase = self._tpm.pending.password
            if device.isleaf:
                use_token = (self._tpm is not None and self._tpm.token is not None
                             and not (self._volume.get('encryption_password') or self._volume.get('encryption_key')))
                if (use_token or device.format.has_key) and self._volume.get('encryption') is not False:
                    # Populate discovers mappings but does not reopen known formats.
                    was_open = device.format.status
                    if not was_open:
                        name = get_existing_luks_map_name(self._blivet, device)
                        if name:
                            for fmt in (device.format, device.original_format):
                                fmt.map_name = name
                        if check_mode:
                            temporary_luks_udev.protect(device.format.map_name)
                    try:
                        if use_token and not was_open:
                            self._tpm.token_open(device.format.map_name)
                        else:
                            device.format.setup()
                    except LUKSError as e:
                        raise BlivetAnsibleError("failed to unlock volume '%s': %s" % (self._volume['name'], str(e)))
                    if check_mode and not was_open:
                        temporary_luks_formats.append(device.format)
                    # The backing device is already known. Discover its mapper
                    # without re-probing unrelated disks (notably multipath).
                    udev.settle()
                    path = "/dev/mapper/%s" % device.format.map_name
                    info = udev.get_device(device_node=path)
                    if info is not None:
                        self._blivet.devicetree.handle_device(info)
                    if device.isleaf:
                        raise BlivetAnsibleError("failed to discover unlocked volume '%s'" % self._volume['name'])
                else:
                    self._blivet.devicetree.populate()

            if not device.isleaf:
                device = device.children[0]

        self._device = device

        # check that the type is correct, raising an exception if there is a name conflict
        if not self._type_check():
            self._device = None
            return  # TODO: see if we can create this device w/ the specified name

    # pylint doesn't understand that "luks_fmt" is always set when "encrypted" is true
    # pylint: disable=unknown-option-value
    # pylint: disable=possibly-used-before-assignment
    def _update_from_device(self, param_name):
        """ Return True if param_name's value was retrieved from a looked-up device. """
        log.debug("Updating volume settings from device: %r", self._device)
        encrypted = "luks" in self._device.type or self._device.format.type == "luks"
        if encrypted and "luks" in self._device.type:
            luks_fmt = self._device.parents[0].format
        elif encrypted:
            luks_fmt = self._device.format

        if param_name == 'size':
            self._volume['size'] = int(self._device.raw_device.size.convert_to())
        elif param_name == 'fs_type' and (self._device.format.type or self._device.format.name != get_format(None).name):
            self._volume['fs_type'] = self._device.format.type
        elif param_name == 'fs_label':
            self._volume['fs_label'] = getattr(self._device.format, 'label', "") or ""
        elif param_name == 'mount_point':
            self._volume['mount_point'] = getattr(self._device.format, 'mountpoint', None)
        elif param_name == 'disks':
            self._volume['disks'] = [d.name for d in self._device.disks]
        elif param_name == 'encryption':
            self._volume['encryption'] = encrypted
        elif param_name == 'encryption_key_size' and encrypted:
            self._volume['encryption_key_size'] = luks_fmt.key_size
        elif param_name == 'encryption_key' and encrypted:
            self._volume['encryption_key'] = luks_fmt.key_file
        elif param_name == 'encryption_cipher' and encrypted:
            self._volume['encryption_cipher'] = luks_fmt.cipher
        elif param_name == 'encryption_luks_version' and encrypted:
            self._volume['encryption_luks_version'] = luks_fmt.luks_version
        elif param_name == 'crypttab_options' and encrypted:
            # Leave the entry alone rather than applying a creation default.
            return True
        else:
            return False

        return True

    def _apply_defaults(self):
        # iterate over the defaults and over the parameters that can be
        # looked up on an existing device so that the device values are
        # reported even when the role passes no default for them
        names = list(volume_defaults)
        names += [name for name in self._device_param_names
                  if name not in names]
        for name in names:
            if name in self._volume and self._volume[name] not in [None, list(), dict()]:
                continue

            default = volume_defaults.get(name)
            default = None if default in ('none', 'None', 'null') else default

            if self._device:
                # Apply values from the device if it already exists.
                if not self._update_from_device(name):
                    self._volume[name] = default
            else:
                if self._volume.get(name) is None:
                    self._volume[name] = default

    def _get_format(self):
        """ Return a blivet.formats.DeviceFormat instance for this volume. """

        if self._volume['fs_type'].lower() == 'unformatted':
            # Do not create any fs when user explicitly said so
            return None

        fmt = get_format(self._volume['fs_type'],
                         mountpoint=self._volume.get('mount_point'),
                         label=self._volume['fs_label'],
                         create_options=self._volume['fs_create_options'])
        if not fmt.supported or not fmt.formattable:
            raise BlivetAnsibleError("required tools for file system '%s' are missing" % self._volume['fs_type'])

        return fmt

    def _get_size(self):
        spec = self._volume['size']
        if isinstance(spec, str) and '%' in spec and self._blivet_pool:
            try:
                percentage = int(spec[:-1].strip())
            except ValueError:
                raise BlivetAnsibleError("invalid percentage '%s' size specified for volume '%s'" % (self._volume['size'], self._volume['name']))

            parent = self._blivet_pool._device
            size = parent.size * (percentage / 100.0)
        else:
            try:
                size = Size(spec)
            except Exception:
                raise BlivetAnsibleError("invalid size specification for volume '%s': '%s'" % (self._volume['name'], self._volume['size']))

        return size

    def _create(self):
        """ Schedule actions as needed to ensure the volume exists. """
        pass

    def _destroy(self):
        """ Schedule actions as needed to ensure the volume does not exist. """
        if self._device is None:
            return

        # save device identifiers for use by the role
        self._volume['_device'] = self._device.path
        self._volume['_raw_device'] = self._device.raw_device.path
        self._volume['_mount_id'] = self._device.fstab_spec

        # schedule removal of this device and any descendant devices
        self._blivet.devicetree.recursive_remove(self._device.raw_device)

    def _manage_encryption(self):
        self._device = self._manage_one_encryption(self._device)

    def _manage_cache(self):
        pass

    # Assisted by OpenCode using model GPT-6.2 Astra
    def _check_luks_resize(self, raw, size):
        """Validate a direct, existing LUKS mapping before scheduling any resize."""
        try:
            if hasattr(BlockDev, "crypto_luks_get_metadata_size"):  # libblockdev 2
                offset = Size(BlockDev.crypto_luks_get_metadata_size(raw.path))
            else:  # libblockdev 3
                offset = Size(BlockDev.crypto_luks_info(raw.path).metadata_size)
        except (GLib.Error, AttributeError) as e:
            raise BlivetAnsibleError("cannot read LUKS data offset for '%s': %s" % (raw.path, e))

        payload_size = raw.size - offset
        unused = payload_size - self._device.size
        if unused:
            # Older Blivet has no sector_size property. Only accept a tail
            # smaller than one logical sector of the actual mapper.
            sector_size = int(get_sysfs_attr(self._device.sysfs_path, "queue/logical_block_size") or 0)
            if not 0 < unused < sector_size:
                raise BlivetAnsibleError("LUKS mapping '%s' is %s, but its backing device has %s of payload"
                                         % (self._device.name, self._device.size, payload_size))
        if size != raw.size:
            # Older Blivet planners subtract the same constant for both LUKS versions.
            planned_offset = getattr(raw.format, '_header_size', None) or devicelibs.crypto.LUKS_METADATA_SIZE
            if planned_offset != offset:
                raise BlivetAnsibleError("cannot resize '%s': Blivet assumes a LUKS data offset of %s, but the on-disk offset is %s"
                                         % (raw.path, planned_offset, offset))

    def _resize(self):
        """ Schedule actions as needed to ensure the device has the desired size. """
        size = self._get_size()
        # Match creation: size describes the backing volume, not the LUKS payload.
        device = self._device.raw_device

        if size and self._device.exists and self._device.type == "luks/dm-crypt" and self._device.parents[0] == device:
            self._check_luks_resize(device, size)

        if size and device.size != size:
            if device != self._device:
                # LUKS resizability depends on size information for both layers.
                device.format.update_size_info()
            try:
                self._device.format.update_size_info()
            except AttributeError:
                # Error handling is done next.
                pass

            if not device.resizable or not self._device.resizable:
                if device == self._device:
                    # Preserve the role's no-op for unsupported plain devices.
                    return
                raise BlivetAnsibleError("volume '%s' cannot be resized from %s to %s" %
                                         (self._volume['name'], device.size, size))

            # Keep filesystem limits in the same size domain as the raw target.
            metadata_size = device.size - self._device.size
            min_size = max(device.min_size, self._device.min_size + metadata_size)
            max_size = min(device.max_size, self._device.max_size + metadata_size)
            if size > device.size:
                trim_percent = abs((1.0 - float(max_size / size)) * 100)
                log.debug("resize: size=%s->%s ; trim=%s", device.size, size, trim_percent)
                if size > max_size and trim_percent <= MAX_TRIM_PERCENT:
                    log.info("adjusting %s resize target from %s to %s to fit in free space",
                             self._volume['name'],
                             size,
                             max_size)
                    size = max_size
                    if size == device.size:
                        return
            elif size < device.size:
                trim_percent = abs((1.0 - float(min_size / size)) * 100)
                log.debug("resize: size=%s->%s ; trim=%s", device.size, size, trim_percent)
                if size < min_size and trim_percent <= MAX_TRIM_PERCENT:
                    log.info("adjusting %s resize target from %s to %s match device min size",
                             self._volume['name'],
                             size,
                             min_size)
                    size = min_size
                    if size == device.size:
                        return

            if not min_size <= size <= max_size:
                raise BlivetAnsibleError("volume '%s' cannot be resized to '%s'" % (self._volume['name'], size))

            def _fs_unmount():
                if safe_mode:
                    raise BlivetAnsibleError("device '%s' must be unmounted to be resized in safe mode" %
                                             self._device.name)

                log.info("unmounting device %s for offline resize", self._device.name)

                try:
                    self._device.format.teardown()
                except Exception as e:
                    raise BlivetAnsibleError("failed to unmount '%s' to allow offline resize: %s" % (self._device.name, str(e)))

            if self._device.format.status and self._device.format.mountable:
                if hasattr(self._device.format, "_resize_support") and hasattr(fslib, "FSResize"):
                    if size > device.size:
                        # online grow
                        if self._device.format._resize_support & fslib.FSResize.ONLINE_GROW:
                            log.debug("filesystem '%s' supports online grow, will attempt to resize '%s' while mounted",
                                      self._device.format.type, self._device.name)
                        else:
                            # online grow not supported, try unmount the device
                            _fs_unmount()
                    elif size < device.size:
                        # online shrink
                        if self._device.format._resize_support & fslib.FSResize.ONLINE_SHRINK:
                            log.debug("filesystem '%s' supports online shrink, will attempt to resize '%s' while mounted",
                                      self._device.format.type, self._device.name)
                        else:
                            # online shrink not supported, try unmount the device
                            _fs_unmount()
                else:
                    # online resize not supported by blivet
                    _fs_unmount()

            try:
                self._blivet.resize_device(device, size)
            except ValueError as e:
                raise BlivetAnsibleError("volume '%s' cannot be resized from %s to %s: %s" %
                                         (self._device.name, device.size, size, str(e)))

    def _reformat(self):
        """ Schedule actions as needed to ensure the volume is formatted as specified. """
        fmt = self._get_format()

        if ((fmt is None and self._device.format.type is None)
                or (fmt is not None and self._device.format.type == fmt.type)):
            # format is the same, no need to run reformatting
            if not hasattr(self._device.format, "label"):
                # not all formats support labels
                return
            dev_label = '' if self._device.format.label is None else self._device.format.label
            if dev_label != fmt.label:
                # ...but the label has changed - schedule modification action
                conf_fmt_action = ActionConfigureFormat(self._device, 'label', fmt.label)
                self._blivet.devicetree.actions.add(conf_fmt_action)
            return

        if safe_mode and (self._device.format.type is not None or self._device.format.name != get_format(None).name):
            raise BlivetAnsibleError("cannot remove existing formatting on volume '%s' in safe mode" % self._volume['name'])

        if self._device.format.status and (self._device.format.mountable or self._device.format.type == "swap"):
            self._device.format.teardown()
        if not self._device.isleaf or fmt is None:
            self._blivet.devicetree.recursive_remove(self._device, remove_device=False)
        if fmt is not None:
            self._blivet.format_device(self._device, fmt)

    def manage(self):
        """ Schedule actions to configure this volume according to the yaml input. """
        if self.ultimately_present and self._volume.get('encryption_tpm2') is not None:
            if isinstance(self, BlivetStratisVolume):
                raise TPM2Error("encryption_tpm2 is for LUKS2 volumes, not Stratis")
            for field in ('encryption_key', 'encryption_password'):
                if self._volume.get(field) is None:
                    self._volume[field] = volume_defaults.get(field)
            self._tpm = Enrollment(self._volume, check_mode)
            self._blivet._storage_tpm_enrollments[id(self._volume)] = self._tpm
        # look up the device
        self._look_up_device()

        inherit_size = self._device is not None and self._volume.get('size') is None
        self._apply_defaults()
        if self._tpm:
            if not self._volume['encryption']:
                raise TPM2Error("encryption_tpm2 requires an encrypted volume")
            if self._volume.get('encryption_luks_version') not in (None, 'luks2'):
                raise TPM2Error("encryption_tpm2 requires a LUKS2 volume")
            if self._tpm.only and (self._volume.get('encryption_key') or self._volume.get('encryption_password')):
                raise TPM2Error("TPM-only mode cannot use password or key file defaults")
            if self._device and self._device != self._device.raw_device and self._tpm.path is None:
                self._tpm.existing(self._device.raw_device.path, self._device.raw_device.format.uuid)
            if self._volume.get('encryption_luks_version') is None:
                self._volume['encryption_luks_version'] = 'luks2'

        # schedule destroy if appropriate
        if not self.ultimately_present:
            self._destroy()
            return

        options = self._volume.get('crypttab_options')
        if options is not None:
            if not self._volume['encryption']:
                raise BlivetAnsibleError("crypttab_options requires a LUKS volume: '%s'" % self._volume['name'])
            if self._device and self._device.format.type == 'luks' and self._device == self._device.raw_device:
                raise BlivetAnsibleError("cannot manage crypttab_options for closed LUKS volume '%s'"
                                         % self._volume['name'])
            if not isinstance(options, STRING_TYPE) or re.search(r'[\s\x00]|^#', options):
                raise BlivetAnsibleError("crypttab_options must be a single crypttab field for volume '%s'"
                                         % self._volume['name'])

        # schedule create if appropriate
        self._create()

        # at this point we should have a blivet.devices.StorageDevice instance
        if self._device is None:
            raise BlivetAnsibleError("failed to look up or create device '%s'" % self._volume['name'])

        self._manage_encryption()
        self._manage_cache()

        # schedule reformat if appropriate
        if self._device.raw_device.exists:
            self._reformat()

        if self.ultimately_present and self._volume['mount_point'] and not self._device.format.mountable:
            raise BlivetAnsibleError("volume '%s' has a mount point but no mountable file system" % self._volume['name'])

        # schedule resize if appropriate
        if self._device.raw_device.exists and self._volume['size'] and not inherit_size:
            self._resize()

        # save device identifiers for use by the role
        self._volume['_device'] = self._device.path
        self._volume['_raw_device'] = self._device.raw_device.path
        self._volume['_mount_id'] = self._device.fstab_spec


class BlivetDiskVolume(BlivetVolume):
    blivet_device_class = devices.DiskDevice

    def _get_device_id(self):
        disks = self._volume.get('disks', [])
        if not disks:
            return None
        return self._volume['disks'][0]

    def _type_check(self):
        return self._device.raw_device.is_disk

    def _get_format(self):
        fmt = super(BlivetDiskVolume, self)._get_format()
        # pass -F to mke2fs on whole disks in RHEL7
        mkfs_options = diskvolume_mkfs_option_map.get(self._volume['fs_type'])
        if mkfs_options:
            if fmt.create_options:
                fmt.create_options += " "
            else:
                fmt.create_options = ""
            fmt.create_options += mkfs_options

        return fmt

    def _create(self):
        self._reformat()

    def _look_up_device(self):
        super(BlivetDiskVolume, self)._look_up_device()
        if not self._get_device_id():
            raise BlivetAnsibleError("no disks specified for volume '%s'" % self._volume['name'])
        elif not isinstance(self._volume['disks'], list):
            raise BlivetAnsibleError("volume disks must be specified as a list")

        if self._device is None:
            raise BlivetAnsibleError("unable to resolve disk specified for volume '%s' (%s)" % (self._volume['name'], self._volume['disks']))


class BlivetPartitionVolume(BlivetVolume):
    blivet_device_class = devices.PartitionDevice

    def _type_check(self):
        return self._device.raw_device.type == 'partition'

    def _update_from_device(self, param_name):
        """ Return True if param_name's value was retrieved from a looked-up device. """
        if param_name == 'part_type':
            if self._device.raw_device.is_primary:
                self._volume['part_type'] = 'primary'
            elif self._device.raw_device.is_extended:
                self._volume['part_type'] = 'extended'
            elif self._device.raw_device.is_logical:
                self._volume['part_type'] = 'logical'
        elif param_name == 'fs_type':
            if self._device.raw_device.is_extended:
                self._volume['fs_type'] = 'unformatted'
            else:
                return super(BlivetPartitionVolume, self)._update_from_device(param_name)
        else:
            return super(BlivetPartitionVolume, self)._update_from_device(param_name)

        return True

    def _get_part_by_partnum(self, partnum):
        return next((p for p in self._blivet_pool._disks[0].children if (p.parted_partition and p.parted_partition.number == partnum)),
                    None)

    def _get_device_id(self):
        name = self._volume['name']
        if self._blivet_pool._disks and self._blivet_pool._disks[0].partitioned:
            if name in (p.name for p in self._blivet_pool._disks[0].children):
                # partition is specified by its name, e.g. "sda1"
                return name
            elif name and name.isdigit():
                # partition is specified by its partition number, e.g. "1"
                part = self._get_part_by_partnum(int(name))
                if part:
                    return os.path.basename(part.path)
            elif name and name[-1].isdigit():
                # this might be something like "test1", not really supported but we used it previously
                # with the "single partition spanning whole disk" approach so lets just keep this
                # supported for backwards compatibility
                match = re.search(r'\d+$', name)
                if match:
                    part = self._get_part_by_partnum(int(match.group()))
                    if part:
                        return os.path.basename(part.path)
        return None

    def _manage_cache(self):
        if self._volume['cached']:
            raise BlivetAnsibleError("caching is not supported for partition volumes")

    def _get_part_weight(self):
        # XXX make sure the newly created partitions are in right order. We use the partition
        # number as weight, otherwise blivet would create the partitions in random order breaking
        # the idempotency
        name = self._volume['name']
        match = re.search(r'\d+$', name)
        if match:
            return -int(match.group()) * 100
        return 0

    def _create(self):
        if self._device:
            return

        if self._blivet_pool:
            parent = self._blivet_pool._device
        else:
            parent = self._blivet.devicetree.resolve_device(self._volume['pool'])

        if parent is None:
            raise BlivetAnsibleError("failed to find pool '%s' for volume '%s'" % (self._blivet_pool['name'], self._volume['name']))

        size = self._get_size()
        if size == Size(0):
            # backward compatibility with the old "single partition spanning whole disk"
            # approach -- Size 0 means to use the entire disk
            size = Size("256 MiB")
            grow = True
        else:
            grow = False

        part_type = self._volume['part_type']
        if part_type == "primary":
            parted_type = parted.PARTITION_NORMAL
        elif part_type == "extended":
            parted_type = parted.PARTITION_EXTENDED
        elif part_type == "logical":
            parted_type = parted.PARTITION_LOGICAL
        else:
            parted_type = None
        if part_type in ("extended", "logical") and parent.format.label_type != "msdos":
            raise BlivetAnsibleError("extended and logical partitions can be created only on MSDOS disk")
        if part_type == "extended":
            if self._volume['encryption']:
                raise BlivetAnsibleError("extended partitions cannot be encrypted")
            if self._volume['mount_point']:
                raise BlivetAnsibleError("extended partitions cannot be mounted")
        if part_type == "extended":
            fmt = None
            self._volume['fs_type'] = 'unformatted'
        else:
            fmt = self._get_format()

        try:
            device = self._blivet.new_partition(parents=[parent], size=size, grow=grow, fmt=fmt,
                                                weight=self._get_part_weight(),
                                                part_type=parted_type)
        except Exception:
            raise BlivetAnsibleError("failed set up volume '%s'" % self._volume['name'])

        self._blivet.create_device(device)
        try:
            do_partitioning(self._blivet)
        except Exception:
            raise BlivetAnsibleError("partition allocation failed for volume '%s'" % self._volume['name'])

        self._device = device


class BlivetLVMVolume(BlivetVolume):
    blivet_device_class = devices.LVMLogicalVolumeDevice

    def _get_device_id(self):
        if not self._blivet_pool._device:
            return None
        return "%s-%s" % (self._blivet_pool._device.name, self._volume['name'])

    def _get_size(self):

        spec = self._volume['size']
        if self._volume['thin'] and isinstance(spec, str) and '%' in spec:
            try:
                percentage = int(spec[:-1].strip())
            except ValueError:
                raise BlivetAnsibleError("invalid percentage '%s' size specified for thin volume '%s'" % (self._volume['size'], self._volume['name']))

            parent = self._get_parent_thinpool_by_name(self._volume.get('thin_pool_name'))
            size = parent.size * (percentage / 100.0)
        else:
            size = super(BlivetLVMVolume, self)._get_size()

        if isinstance(self._volume['size'], str) and '%' in self._volume['size']:
            size = self._blivet_pool._device.align(size, roundup=True)
        return size

    def _trim_size(self, size, parent_device):
        if size == Size(0):
            log.info("auto-fill volume '%s': using all available free space (%s)",
                     self._volume['name'], parent_device.free_space)
            return parent_device.free_space
        trim_percent = (1.0 - float(parent_device.free_space / size)) * 100
        log.debug("size: %s ; %s", size, trim_percent)

        if size > parent_device.free_space:
            if trim_percent > MAX_TRIM_PERCENT:
                raise BlivetAnsibleError("specified size for volume '%s' '%s' exceeds available space in pool '%s' (%s)" % (self._volume['name'],
                                                                                                                            size,
                                                                                                                            parent_device.name,
                                                                                                                            parent_device.free_space))
            else:
                log.info("adjusting %s size from %s to %s to fit in %s free space",
                         self._volume['name'],
                         size,
                         parent_device.free_space,
                         parent_device.name)
                return parent_device.free_space
        return size

    def _get_params_create_vdo(self):
        # Create parent vdopool and return vdo specific parameters for LV creation
        parent_device = self._blivet_pool._device
        size = self._get_size()

        pool_size = parent_device.free_space if size > parent_device.free_space else size

        if self._volume['vdo_pool_size']:
            try:
                pool_size = self._trim_size(Size(self._volume['vdo_pool_size']), parent_device)
            except BlivetAnsibleError:
                # Literally the same error just more specific description
                raise BlivetAnsibleError("specified 'vdo_pool_size' '%s' for volume '%s' "
                                         "exceeds available space in pool '%s' (%s)" % (self._volume['vdo_pool_size'],
                                                                                        self._volume['name'],
                                                                                        parent_device.name,
                                                                                        parent_device.free_space))

        try:
            vdopool = self._blivet.new_lv(name='vdopool', vdo_pool=True,
                                          parents=[parent_device], compression=self._volume['compression'],
                                          deduplication=self._volume['deduplication'],
                                          size=pool_size)
        except Exception as e:
            raise BlivetAnsibleError("failed to set up VDO pool '%s': %s" % (self._volume['name'], str(e)))

        self._blivet.create_device(vdopool)

        return dict(vdo_lv=True, parents=[vdopool])

    def _get_params_lvmraid(self):
        # Return lvmraid specific parameters for LV creation
        parent_device = self._blivet_pool._device

        if self._volume['raid_disks']:
            pvs = list()

            for path in self._volume['raid_disks']:
                disk = self._blivet.devicetree.resolve_device(path)
                if disk:
                    for pv in parent_device.pvs:
                        if pv == disk or disk in pv.ancestors:
                            pvs.append(pv)
                            break
                    else:
                        raise BlivetAnsibleError("Disk %s specified in raid_disks doesn't seem "
                                                 "to be a PV of %s" % (path, parent_device.name))
                else:
                    raise BlivetAnsibleError("disk %s specified in raid_disks not found" % path)

        else:
            pvs = parent_device.pvs

        # get stripe size
        stripe_size = self._spec_dict.get("raid_stripe_size")
        if stripe_size is not None:
            stripe_size = Size(stripe_size)
            return dict(seg_type=self._volume['raid_level'], pvs=pvs, stripe_size=stripe_size)

        return dict(seg_type=self._volume['raid_level'], pvs=pvs)

    def _detach_cache(self):
        """ Detach cache from the volume and remove the unused cache pool """
        try:
            cpool_name = self._device.cache.detach()
        except Exception as e:
            raise BlivetAnsibleError("failed to detach cache from volume '%s': %s" % (self._device.name, str(e)))

        # full reset is needed for the cache pool to be added to the devicetree so we can remove it
        self._blivet.reset()

        cpool_name = cpool_name.rstrip("_cpool")
        cpool_device = self._blivet.devicetree.resolve_device("%s-%s" % (self._device.vg.name, cpool_name))

        self._blivet.destroy_device(cpool_device)

    def _get_cache_pvs(self):
        parent = self._blivet_pool._device
        fast_pvs = []
        for cache_spec in self._volume['cache_devices']:
            cache_device = self._blivet.devicetree.resolve_device(cache_spec)
            if cache_device is None:
                raise BlivetAnsibleError("cache device '%s' not found" % cache_spec)

            pv_device = next((pv for pv in parent.pvs if cache_device.name in [an.name for an in pv.ancestors]),
                             None)
            if pv_device is None:
                raise BlivetAnsibleError("cache device '%s' doesn't seems to be a physical volume or its parent" % cache_spec)
            fast_pvs.append(pv_device)

        return fast_pvs

    def _attach_cache(self):
        """ Create a new cache pool and attach it to the volume """

        if not hasattr(devices.lvm, "LVMCachePoolMixin"):
            raise BlivetAnsibleError("adding cache to an existing volume is currently not supported")

        fast_pvs = self._get_cache_pvs()
        cpool = self._blivet.new_lv(size=Size(self._volume['cache_size']),
                                    parents=[self._blivet_pool._device],
                                    cache_mode=self._volume['cache_mode'],
                                    pvs=fast_pvs,
                                    cache_pool=True,
                                    attach_to=self._device)
        self._blivet.create_device(cpool)

    def _manage_cache(self):
        if not self._device:
            # cache for newly created LVs is managed in _create
            return

        if self._volume['cached'] and not self._device.raw_device.cached:
            self._attach_cache()
        if not self._volume['cached'] and self._device.raw_device.cached:
            self._detach_cache()

    def _get_params_lvmcache(self):
        fast_pvs = self._get_cache_pvs()
        cache_request = devices.lvm.LVMCacheRequest(size=Size(self._volume['cache_size']),
                                                    mode=self._volume['cache_mode'],
                                                    pvs=fast_pvs)

        return dict(cache_request=cache_request)

    def _get_parent_thinpool_by_name(self, thin_pool_name):

        if thin_pool_name is None:
            if len(self._blivet_pool._thinpools) != 1:
                raise BlivetAnsibleError("cannot determine thinpool for assigning volume '%s' " % self._volume.get('name'))
            else:
                return self._blivet_pool._thinpools[0]

        for thinp in self._blivet_pool._thinpools:
            if thin_pool_name == thinp.lvname:
                return thinp
        return None

    def _create(self):
        if self._device:
            return

        if self._blivet_pool._device and self._blivet_pool._device.type != "lvmvg":
            raise BlivetAnsibleError("LVM volume can be placed only on LVM pool")

        thin_pool = self._volume.get('thin')
        use_vdo = self._volume['deduplication'] or self._volume['compression']
        use_lvmraid = self._volume['raid_level']

        if thin_pool:
            parent_device = self._get_parent_thinpool_by_name(self._volume.get('thin_pool_name'))
            if parent_device is None:
                raise BlivetAnsibleError("failed to find thin pool '%s' for volume '%s'" % (self._volume.get('thin_pool_name'), self._volume['name']))
        else:
            parent_device = self._blivet_pool._device
            if parent_device is None:
                raise BlivetAnsibleError("failed to find pool for volume '%s'" % self._volume['name'])

        if use_vdo:
            # VDO size is technically unlimited, so no size checks needed when it is used
            size = self._get_size()
        else:
            size = self._trim_size(self._get_size(), parent_device)

        # generic arguments preparation for blivet.new_lv call
        newlv_arguments = dict(fmt=self._get_format(),
                               name=self._volume['name'],
                               parents=[parent_device],
                               size=size)

        if thin_pool:
            thin_arguments = dict(thin_volume=True)
            newlv_arguments.update(thin_arguments)

        if use_vdo:
            vdo_arguments = self._get_params_create_vdo()
            newlv_arguments.update(vdo_arguments)

        if use_lvmraid:
            lvmraid_arguments = self._get_params_lvmraid()
            newlv_arguments.update(lvmraid_arguments)

        if self._volume['cached']:
            lvmcache_arguments = self._get_params_lvmcache()
            newlv_arguments.update(lvmcache_arguments)

        try:
            device = self._blivet.new_lv(**newlv_arguments)
        except Exception as e:
            raise BlivetAnsibleError("failed to set up volume '%s': %s" % (self._volume['name'], str(e)))

        self._blivet.create_device(device)
        self._device = device


class BlivetMDRaidVolume(BlivetVolume):
    _device_param_names = (BlivetVolume._device_param_names
                           + _RAID_DEVICE_PARAM_NAMES)

    def _create_raid_members(self, member_names):
        members = list()

        for member_name in member_names:
            member_disk = self._blivet.devicetree.resolve_device(member_name)
            if member_disk is not None:
                if use_partitions:
                    # create partition table
                    label = get_format("disklabel", device=member_disk.path)
                    self._blivet.format_device(member_disk, label)

                    # create new partition
                    member = self._blivet.new_partition(parents=[member_disk], grow=True)
                    self._blivet.create_device(member)
                    self._blivet.format_device(member, fmt=get_format("mdmember"))
                    members.append(member)
                else:
                    self._blivet.format_device(member_disk, fmt=get_format("mdmember"))
                    members.append(member_disk)

        return members

    def _update_from_device(self, param_name):
        """ Return True if param_name's value was retrieved from a looked-up device. """
        if param_name == 'raid_level':
            self._volume['raid_level'] = self._device.level.name
        elif param_name == 'raid_chunk_size':
            self._volume['raid_chunk_size'] = str(self._device.chunk_size)
        elif param_name == 'raid_device_count':
            self._volume['raid_device_count'] = self._device.member_devices
        elif param_name == 'raid_spare_count':
            self._volume['raid_spare_count'] = self._device.spares
        elif param_name == 'raid_metadata_version':
            self._volume['raid_metadata_version'] = self._device.metadata_version
        else:
            return super(BlivetMDRaidVolume, self)._update_from_device(param_name)

        return True

    def _create(self):
        if self._device:
            return

        for spec in self._volume["disks"]:
            disk = self._blivet.devicetree.resolve_device(spec)
            if not disk.isleaf or disk.format.type is not None:
                if safe_mode and (disk.format.type is not None or disk.format.name != get_format(None).name):
                    raise BlivetAnsibleError("cannot remove existing formatting and/or devices on disk '%s' in safe mode" % disk.name)
                else:
                    self._blivet.devicetree.recursive_remove(disk)

        # begin creating the devices
        members = self._create_raid_members(self._volume["disks"])

        if use_partitions:
            try:
                do_partitioning(self._blivet)
            except Exception as e:
                raise BlivetAnsibleError("failed to allocate partitions for mdraid '%s': %s" % (self._volume['name'], str(e)))

        raid_array = self._new_mdarray(members)

        self._blivet.create_device(raid_array)

        self._device = raid_array

    def _destroy(self):
        """ Schedule actions as needed to ensure the pool does not exist. """

        if self._device is None:
            return

        ancestors = self._device.ancestors
        self._blivet.devicetree.recursive_remove(self._device)
        ancestors.remove(self._device)

        leaves = [a for a in ancestors if a.isleaf]
        while leaves:
            for ancestor in leaves:
                log.info("scheduling destruction of %s", ancestor.name)
                if ancestor.is_disk:
                    self._blivet.devicetree.recursive_remove(ancestor)
                else:
                    self._blivet.destroy_device(ancestor)

                ancestors.remove(ancestor)

            leaves = [a for a in ancestors if a.isleaf]


class BlivetStratisVolume(BlivetVolume):
    blivet_device_class = devices.StratisFilesystemDevice if hasattr(devices, "StratisFilesystemDevice") else None

    def _update_from_device(self, param_name):
        if param_name == 'fs_type':
            # Blivet internally uses "stratis xfs" as filesystem type for stratis to distinguish
            # between "xfs" and "xfs on stratis" but we want to use "xfs" here because that's
            # the type used for mounting and what the other system tools see
            self._volume['fs_type'] = self._device.format.mount_type
            return True
        else:
            return super()._update_from_device(param_name)

    def _get_device_id(self):
        if not self._blivet_pool._device:
            return None
        return "%s/%s" % (self._blivet_pool._device.name, self._volume['name'])

    def _get_size(self):
        size = super(BlivetStratisVolume, self)._get_size()
        if isinstance(self._volume['size'], str) and '%' in self._volume['size']:
            size = self._blivet_pool._device.align(size, roundup=True)
        return size

    def _trim_size(self, size, parent_device):
        trim_percent = (1.0 - float(parent_device.free_space / size)) * 100
        log.debug("size: %s ; %s", size, trim_percent)

        if size > parent_device.free_space:
            if trim_percent > MAX_TRIM_PERCENT:
                raise BlivetAnsibleError("specified size for volume '%s' '%s' exceeds available space in pool '%s' (%s)" % (self._volume['name'],
                                                                                                                            size,
                                                                                                                            parent_device.name,
                                                                                                                            parent_device.free_space))
            else:
                log.info("adjusting %s size from %s to %s to fit in %s free space",
                         self._volume['name'],
                         size,
                         parent_device.free_space,
                         parent_device.name)
                return parent_device.free_space
        return size

    def _get_format(self):
        if self._volume['fs_type'] and self._volume['fs_type'] not in ('xfs', 'stratis xfs'):
            raise BlivetAnsibleError("format cannot be specified for Stratis volumes")

    def _reformat(self):
        if self._volume['fs_type'] and self._volume['fs_type'] not in ('xfs', 'stratis xfs'):
            raise BlivetAnsibleError("format cannot be changed for Stratis volumes")

    def _manage_cache(self):
        if self._volume['cached']:
            raise BlivetAnsibleError("caching is not supported for Stratis volumes")

    def _create(self):
        if self._device:
            return

        parent_device = self._blivet_pool._device
        if parent_device is None:
            raise BlivetAnsibleError("failed to find pool for volume '%s'" % self._volume['name'])

        size = self._trim_size(self._get_size(), parent_device)

        try:
            device = self._blivet.new_stratis_filesystem(name=self._volume['name'],
                                                         parents=[parent_device],
                                                         size=size)
        except Exception as e:
            raise BlivetAnsibleError("failed to set up volume '%s': %s" % (self._volume['name'], str(e)))

        self._blivet.create_device(device)
        self._device = device


_BLIVET_VOLUME_TYPES = {
    "disk": BlivetDiskVolume,
    "lvm": BlivetLVMVolume,
    "partition": BlivetPartitionVolume,
    "raid": BlivetMDRaidVolume,
    "stratis": BlivetStratisVolume,
}


def _get_blivet_volume(blivet_obj, volume, bpool=None):
    """ Return a BlivetVolume instance appropriate for the volume dict. """
    volume_type = volume.get('type', None)
    if volume_type is None:
        volume_type = bpool._pool['type'] if bpool else volume_defaults['type']
    if volume_type not in _BLIVET_VOLUME_TYPES:
        raise BlivetAnsibleError("Volume '%s' has unknown type '%s'" % (volume['name'], volume_type))

    volume['type'] = volume_type
    return _BLIVET_VOLUME_TYPES[volume_type](blivet_obj, volume, bpool=bpool)


class BlivetPool(BlivetBase):
    _type = "pool"

    _device_param_names = (_COMMON_DEVICE_PARAM_NAMES
                           + _RAID_DEVICE_PARAM_NAMES)

    def __init__(self, blivet_obj, pool):
        super(BlivetPool, self).__init__(blivet_obj, pool)
        self._disks = list()
        self._blivet_volumes = list()

    @property
    def _pool(self):
        return self._spec_dict

    @property
    def required_packages(self):
        packages = list()
        if self.ultimately_present and self.__class__.blivet_device_class is not None:
            packages.extend(self.__class__.blivet_device_class._packages)

        if self._pool.get('encryption'):
            packages.extend(get_format('luks').packages)
        return packages

    @property
    def ultimately_present(self):
        """ Should this pool be present when we are finished? """
        return self._pool.get('state', 'present') == 'present'

    @property
    def _is_raid(self):
        return self._pool.get('raid_level') not in [None, "null", ""]

    def _member_management_is_destructive(self):
        return False

    def _create(self):
        """ Schedule actions as needed to ensure the pool exists. """
        pass

    def _destroy(self):
        """ Schedule actions as needed to ensure the pool does not exist. """
        if self._device is None:
            return

        ancestors = self._device.ancestors  # ascending distance ordering
        log.debug("%s", [a.name for a in ancestors])
        self._blivet.devicetree.recursive_remove(self._device)
        ancestors.remove(self._device)
        leaves = [a for a in ancestors if a.isleaf]
        while leaves:
            for ancestor in leaves:
                log.info("scheduling destruction of %s", ancestor.name)
                if ancestor.is_disk:
                    self._blivet.devicetree.recursive_remove(ancestor)
                elif ancestor.type == "partition":
                    # any partition below the pool (listed by the user or not): wipe its
                    # contents first, then optionally destroy the partition itself
                    self._blivet.devicetree.recursive_remove(ancestor, remove_device=False)
                    if destroy_partition_device:
                        self._blivet.destroy_device(ancestor)
                else:
                    self._blivet.destroy_device(ancestor)

                ancestors.remove(ancestor)

            leaves = [a for a in ancestors if a.isleaf]

        self._device = None

    def _type_check(self):  # pylint: disable=no-self-use
        return True

    def _look_up_disks(self):
        """ Look up the pool's disks in blivet's device tree. """
        if self._disks:
            return

        if not self._device and not self._pool['disks']:
            raise BlivetAnsibleError("no disks specified for pool '%s'" % self._pool['name'])
        elif not isinstance(self._pool['disks'], list):
            raise BlivetAnsibleError("pool disks must be specified as a list")

        disks = list()
        for spec in self._pool['disks']:
            device = self._blivet.devicetree.resolve_device(spec)
            if device is not None:  # XXX fail if any disk isn't resolved?
                disks.append(device)

        if self._pool['disks'] and not self._device and not disks:
            raise BlivetAnsibleError("unable to resolve any disks specified for pool '%s' (%s)" % (self._pool['name'], self._pool['disks']))

        self._disks = disks

    def _look_up_device(self):
        """ Look up the pool in blivet's device tree. """
        device = self._blivet.devicetree.resolve_device(self._pool['name'])
        if device is None:
            return

        self._device = device

        # check that the type is correct, raising an exception if there is a name conflict
        if not self._type_check():
            self._device = None
            return  # TODO: see if we can create this device w/ the specified name

        # Apply encryption keys as appropriate
        if any(d.encrypted for d in self._device.parents):
            passphrase = self._pool.get("encryption_password")
            key_file = self._pool.get("encryption_key")
            for member in self._device.parents:
                if member.parents[0].format.type == "luks":
                    if passphrase:
                        member.parents[0].format.passphrase = passphrase
                        member.parents[0].original_format.passphrase = passphrase
                    if key_file:
                        member.parents[0].format.key_file = key_file
                        member.parents[0].original_format.key_file = key_file

    def _update_from_device(self, param_name):
        """ Return True if param_name's value was retrieved from a looked-up device. """
        # We wouldn't have the pool device if the member devices weren't unlocked, so we do not
        # have to consider the case where the devices are unlocked like we do for volumes.
        encrypted = bool(self._device.parents) and all("luks" in d.type for d in self._device.parents)
        raid = len(self._device.parents) == 1 and hasattr(self._device.parents[0].raw_device, 'level')
        log.debug("BlivetPool._update_from_device: %s", self._device)

        if param_name == 'disks':
            self._pool['disks'] = [d.name for d in self._device.disks]
        elif param_name == 'encryption':
            self._pool['encryption'] = encrypted
        elif param_name == 'encryption_key_size' and encrypted:
            self._pool['encryption_key_size'] = self._device.parents[0].parents[0].format.key_size
        elif param_name == 'encryption_key' and encrypted:
            self._pool['encryption_key'] = self._device.parents[0].parents[0].format.key_file
        elif param_name == 'encryption_cipher' and encrypted:
            self._pool['encryption_cipher'] = self._device.parents[0].parents[0].format.cipher
        elif param_name == 'encryption_luks_version' and encrypted:
            self._pool['encryption_luks_version'] = self._device.parents[0].parents[0].format.luks_version
        elif param_name == 'raid_level' and raid:
            self._pool['raid_level'] = self._device.parents[0].raw_device.level.name
        elif param_name == 'raid_chunk_size' and raid:
            self._pool['raid_chunk_size'] = str(self._device.parents[0].raw_device.chunk_size)
        elif param_name == 'raid_device_count' and raid:
            self._pool['raid_device_count'] = self._device.parents[0].raw_device.member_devices
        elif param_name == 'raid_spare_count' and raid:
            self._pool['raid_spare_count'] = self._device.parents[0].raw_device.spares
        elif param_name == 'raid_metadata_version' and raid:
            self._pool['raid_metadata_version'] = self._device.parents[0].raw_device.metadata_version
        else:
            return False

        return True

    def _apply_defaults(self):
        # iterate over the defaults and over the parameters that can be
        # looked up on an existing device so that the device values are
        # reported even when the role passes no default for them
        names = list(pool_defaults)
        names += [name for name in self._device_param_names
                  if name not in names]
        for name in names:
            if name in self._pool and self._pool[name] not in [None, list(), dict()]:
                continue

            default = pool_defaults.get(name)
            default = None if default in ('none', 'None', 'null') else default

            if self._device:
                if not self._update_from_device(name):
                    self._pool[name] = default
            else:
                if self._pool.get(name) is None:
                    self._pool[name] = default

    def _create_one_member(self, disk):
        # an existing partition specified by the user is used as the member as it is:
        # never delete the partition itself, only what is on it
        is_partition = disk.type == "partition"

        if is_partition and disk.is_extended:
            raise BlivetAnsibleError("'%s' specified for pool '%s' is not a usable partition" % (disk.name, self._pool['name']))

        if is_partition and not disk.format.exists and disk.format.type == ("mdmember" if self._is_raid else self._get_format().type):
            # the partition is scheduled for creation in this very run (e.g. by a partition volume
            # with fs_type 'lvmpv') and already has the right format
            return disk

        if not disk.isleaf or disk.format.type is not None:
            if safe_mode and disk.format.name != get_format(None).name:
                raise BlivetAnsibleError(
                    "cannot remove existing formatting (%s) and/or devices on disk '%s' (pool '%s') in safe mode" %
                    (disk.format.type, disk.name, self._pool['name'])
                )
            else:
                self._blivet.devicetree.recursive_remove(disk, remove_device=not is_partition)

        if use_partitions and not is_partition:
            label = get_format("disklabel", device=disk.path)
            self._blivet.format_device(disk, label)
            member = self._blivet.new_partition(parents=[disk], size=Size("256MiB"), grow=True)
            self._blivet.create_device(member)
        else:
            member = disk

        if self._is_raid:
            self._blivet.format_device(member, fmt=get_format("mdmember"))
        else:
            self._blivet.format_device(member, self._get_format())

        if use_partitions and not is_partition:
            try:
                do_partitioning(self._blivet)
            except Exception:
                raise BlivetAnsibleError("failed to allocate partitions for pool '%s'" % self._pool['name'])

        return member

    def _create_members(self):
        """ Schedule actions as needed to ensure pool member devices exist. """
        members = list()

        for disk in self._disks:
            member = self._create_one_member(disk)
            members.append(member)

        if self._is_raid:
            raid_name = "%s-1" % self._pool['name']

            raid_array = self._new_mdarray(members, raid_name=raid_name)

            self._blivet.create_device(raid_array)
            result = [raid_array]
        else:
            result = members

        return result

    def _get_volumes(self):
        """ Set up BlivetVolume instances for this pool's volumes. """
        for volume in self._pool.get('volumes', []):
            bvolume = _get_blivet_volume(self._blivet, volume, self)
            self._blivet_volumes.append(bvolume)

    def _manage_volumes(self):
        """ Schedule actions as needed to configure this pool's volumes. """
        self._get_volumes()
        for bvolume in self._blivet_volumes:
            bvolume.manage()

    def _manage_members(self):
        """ Schedule actions as needed to configure this pool's members. """

    def manage(self):
        """ Schedule actions to configure this pool according to the yaml input. """
        # look up the device
        self._look_up_device()
        self._apply_defaults()
        self._look_up_disks()

        # schedule destroy if appropriate, including member type change
        if not self.ultimately_present:
            self._manage_volumes()
            self._destroy()
            return
        elif self._member_management_is_destructive():
            if safe_mode:
                raise BlivetAnsibleError("cannot remove and recreate existing pool '%s' in safe mode" % self._pool['name'])
            else:
                self._destroy()

        # schedule create if appropriate
        self._create()

        if self._device:
            self._manage_members()

        self._manage_volumes()


class BlivetPartitionPool(BlivetPool):
    def _type_check(self):
        return self._device.partitionable

    def _look_up_device(self):
        device = self._blivet.devicetree.resolve_device(self._pool['name'])
        if device is not None:
            self._device = device
        else:
            self._look_up_disks()
            self._device = self._disks[0]

    def _create(self):
        if self._device.format.type != "disklabel" or \
           (disklabel_type and self._device.format.label_type != disklabel_type):
            if safe_mode and self._device.format.name != get_format(None).name:
                raise BlivetAnsibleError("cannot remove existing formatting and/or devices on disk '%s' "
                                         "(pool '%s') in safe mode" % (self._device.name, self._pool['name']))
            else:
                self._blivet.devicetree.recursive_remove(self._device, remove_device=False)

            label = get_format("disklabel", device=self._device.path, label_type=disklabel_type)
            self._blivet.format_device(self._device, label)


class BlivetLVMPool(BlivetPool):
    blivet_device_class = devices.LVMVolumeGroupDevice

    def _type_check(self):
        return self._device.type == "lvmvg"

    def _member_management_is_destructive(self):
        if self._device is None:
            return False

        if self._pool['encryption'] and not all(m.encrypted for m in self._device.parents):
            return True
        elif not self._pool['encryption'] and any(m.encrypted for m in self._device.parents):
            return True

        return False

    def _get_format(self):
        fmt = get_format("lvmpv")
        if not fmt.supported or not fmt.formattable:
            raise BlivetAnsibleError("required tools for managing LVM are missing")

        return fmt

    def _manage_encryption(self, members):
        managed_members = list()
        for member in members:
            managed_members.append(self._manage_one_encryption(member))

        return managed_members

    def _manage_thin_pools(self, pool_device):

        def str_to_size(spec, hundredpercent=None):
            # Convert given 'spec' string to Size. When input string can be in percent
            # (e.g. '50%'), use the optional parameter (type Size) as a reference
            if isinstance(spec, str) and ('%' in spec):
                try:
                    percentage = int(spec[:-1].strip())
                except ValueError:
                    raise BlivetAnsibleError("invalid percentage '%s' size specified in pool '%s'" % (spec, pool_device.name))

                size = Size(hundredpercent * (percentage / 100.0))
            else:
                try:
                    size = Size(spec)
                except Exception:
                    raise BlivetAnsibleError("invalid size specification '%s' in pool '%s'" % (spec, pool_device.name))

            return size

        existing_thinlvs_obj = [d for d in pool_device.children if d.is_thin_pool]

        existing_thinlvs = list()

        for thinlv_obj in existing_thinlvs_obj:
            name = thinlv_obj.name.split(self._pool['name'] + '-')[-1]
            size = thinlv_obj.size
            existing_thinlvs.append({'name': name, 'size': size})

        thinlvs_to_create = list()
        new_thinlvs_obj = list()

        # Calculate auto size of thin LVs as follows:
        # <available space for all autos> = <size of VG> - <20% of VG for thin metadata> - <all user given sizes>
        # <auto size> = <available space for all autos> / (<count of thinLVs> + <count of regular LVs>)
        auto_size_dev_count = 0
        reserved_space = Size(0)

        # Thin pool will take 20% of VG space as a safety spare. At least 1GiB, at most 100GiB
        thin_meta_space = DEFAULT_THPOOL_RESERVE.percent * (pool_device.size * 0.01)
        if thin_meta_space < DEFAULT_THPOOL_RESERVE.min:
            thin_meta_space = DEFAULT_THPOOL_RESERVE.min
        elif thin_meta_space > DEFAULT_THPOOL_RESERVE.max:
            thin_meta_space = DEFAULT_THPOOL_RESERVE.max

        available_space = pool_device.size - thin_meta_space

        for volume in self._pool.get('volumes'):
            if not volume['state']:
                continue

            if volume['thin']:
                thin_name = volume.get('thin_pool_name')
                thin_size = volume.get('thin_pool_size')
                if thin_size is not None:
                    thin_size = str_to_size(thin_size, available_space)

                if thin_name not in [t['name'] for t in thinlvs_to_create] + [d['name'] for d in existing_thinlvs]:
                    thinlvs_to_create.append({'name': thin_name, 'size': thin_size})

                if thin_size is None:
                    auto_size_dev_count += 1
                else:
                    reserved_space += thin_size
            else:
                # regular LV just take its size
                vol_size = volume.get('size')
                if vol_size is None:
                    auto_size_dev_count += 1
                else:
                    reserved_space += str_to_size(vol_size, pool_device.size)

        if auto_size_dev_count > 0:
            calculated_thinlv_size = available_space / auto_size_dev_count
        else:
            calculated_thinlv_size = available_space

        for thinlv in thinlvs_to_create:

            if thinlv['size'] is None:
                tlv_size = Size(calculated_thinlv_size)
            else:
                tlv_size = thinlv['size']

            thinlv_params = dict(thin_pool=True, size=tlv_size, parents=[pool_device])

            if thinlv['name'] is not None:
                thinlv_params.update(dict(name=thinlv['name']))

            try:
                new_thinlv_obj = self._blivet.new_lv(**thinlv_params)
            except Exception as e:
                raise BlivetAnsibleError("failed to set up thin pool '%s': %s" % (self._pool['name'], str(e)))
            self._blivet.create_device(new_thinlv_obj)
            new_thinlvs_obj.append(new_thinlv_obj)

        return existing_thinlvs_obj + new_thinlvs_obj

    def _manage_members(self):
        """ Schedule actions as needed to configure this pool's members. """
        if not self._device:
            return

        add_disks = [d for d in self._disks if d not in self._device.ancestors]
        remove_pvs = [pv for pv in self._device.pvs if not any(d in pv.ancestors for d in self._disks)]

        if self._pool['grow_to_fill']:
            grow_pv_candidates = [pv for pv in self._device.pvs if pv not in remove_pvs and pv not in add_disks]

            for pv in grow_pv_candidates:
                pv.format.update_size_info()  # set pv to be resizable

                if not pv.format.resizable:
                    log.warning("cannot grow/resize PV '%s', format is not resizable", pv.name)
                    continue

                if abs(pv.size - pv.format.size) > 2 * self._device.pe_size:
                    pv.format.grow_to_fill = True
                    ac = ActionResizeFormat(pv, pv.size)
                    self._blivet.devicetree.actions.add(ac)

        if not (add_disks or remove_pvs):
            return

        if remove_pvs and safe_mode:
            raise BlivetAnsibleError("cannot remove members '%s' from pool '%s' in safe mode" %
                                     (", ".join(d.name for d in remove_pvs),
                                      self._device.name))

        if self._is_raid:
            raise BlivetAnsibleError("managing pool members is not supported with RAID")

        for disk in add_disks:
            member = self._create_one_member(disk)
            member = self._manage_one_encryption(member)

            try:
                ac = ActionAddMember(self._device, member)
                self._blivet.devicetree.actions.add(ac)
            except Exception as e:
                raise BlivetAnsibleError("failed to add disk '%s' to pool '%s': %s" % (disk.name,
                                                                                       self._pool['name'],
                                                                                       str(e)))

        for pv in remove_pvs:
            if self._device.free_space < pv.size:
                raise BlivetAnsibleError("member '%s' cannot be removed from pool '%s'" % (pv.name,
                                                                                           self._pool['name']))

            try:
                ac = ActionRemoveMember(self._device, pv)
                # XXX: scheduling ActionRemoveMember is currently broken, we need to execute
                # the action now manually, see https://bugzilla.redhat.com/show_bug.cgi?id=2076956
                # self._blivet.devicetree.actions.add(ac)
                ac.apply()
                # XXX workaround for a bug fixed in blivet 3.4.1
                # (https://github.com/storaged-project/blivet/commit/bb52a4ef): applying
                # ActionRemoveMember sets pv.format.free to None
                # (LVMVolumeGroupDevice._remove_parent) and the LVMPhysicalVolume.free
                # getter then crashes with "'unicode'/'str' object has no attribute 'path'"
                # because it does pvs_info.cache.get(self.device.path) where format.device
                # is a (unicode) string, not a device; re-populate the cached value the same
                # way the fixed getter does so that ac.execute() below works
                if pv.format._free is None:
                    # drop the cache first so that the value reflects the current on-disk
                    # state: removing earlier members (pvmove/vgreduce) may have changed
                    # the free space on this PV - without this, a PV that received extents
                    # from an earlier pvmove would look empty and its extents would not be
                    # moved away before the vgreduce
                    pvs_info.drop_cache()
                    pv_info = pvs_info.cache.get(pv.path)
                    if pv_info is not None:
                        pv.format.free = Size(pv_info.pv_free)
                ac.execute()
            except Exception as e:
                log.error(traceback.format_exc())
                raise BlivetAnsibleError("failed to remove member '%s' from pool '%s': %s\n%s" % (pv.name,
                                                                                                  self._pool['name'],
                                                                                                  str(e),
                                                                                                  traceback.format_exc()))
            # XXX workaround for https://github.com/storaged-project/blivet/pull/1040
            pv.format.vg_name = None

            if pv.raw_device.type == "partition" and not destroy_partition_device:
                # any partition member (listed by the user or not): only wipe it, keep the
                # partition and the disklabel
                self._blivet.devicetree.recursive_remove(pv.raw_device, remove_device=False)
                continue

            self._blivet.devicetree.recursive_remove(pv.raw_device)

            # if we are using partitions remove also the disklabel from the disk (but make sure
            # there aren't other partitions first)
            if use_partitions and not pv.is_disk:
                for disk in pv.disks:
                    if disk.format.type == "disklabel" and not disk.format.partitions:
                        self._blivet.devicetree.recursive_remove(disk)

    def _create(self):
        if not self._device:
            members = self._manage_encryption(self._create_members())
            try:
                if self._pool['shared']:
                    pool_device = self._blivet.new_vg(name=self._pool['name'],
                                                      parents=members,
                                                      shared=self._pool['shared'])
                else:
                    # Makes it compatible with older blivet versions that does not support shared VGs
                    pool_device = self._blivet.new_vg(name=self._pool['name'],
                                                      parents=members)
            except Exception as e:
                raise BlivetAnsibleError("failed to set up pool '%s': %s" % (self._pool['name'], str(e)))

            self._blivet.create_device(pool_device)
            self._device = pool_device

        self._thinpools = self._manage_thin_pools(self._device)

    def _look_up_device(self):
        self._thinpools = list()
        super(BlivetLVMPool, self)._look_up_device()
        if self._device:
            self._thinpools = [d for d in self._device.children if d.type == 'lvmthinpool']


class BlivetStratisPool(BlivetPool):
    blivet_device_class = devices.StratisPoolDevice if hasattr(devices, "StratisPoolDevice") else None

    def _type_check(self):
        return self._device.type == "stratis pool"

    def _update_from_device(self, param_name):
        """ Return True if param_name's value was retrieved from a looked-up device. """
        log.debug("BlivetStratisPool._update_from_device: %s", self._device)

        if param_name == 'disks':
            self._pool['disks'] = [d.name for d in self._device.disks]
        elif param_name == 'encryption':
            self._pool['encryption'] = self._device.encrypted
        elif param_name == 'encryption_clevis_pin':
            self._pool['encryption_clevis_pin'] = self._device._clevis.pin
        elif param_name == 'encryption_tang_url':
            self._pool['encryption_tang_url'] = self._device._clevis.tang_url
        elif param_name == 'encryption_tang_thumbprint':
            self._pool['encryption_tang_thumbprint'] = self._device._clevis.tang_thumbprint
        else:
            return False

        return True

    def _member_management_is_destructive(self):
        if self._device is None:
            return False

        if self._pool['encryption'] and not self._device.encrypted:
            return True
        elif not self._pool['encryption'] and self._device.encrypted:
            return True

        return False

    def _manage_members(self):
        """ Schedule actions as needed to configure this pool's members. """
        if not self._device:
            return

        add_disks = [d for d in self._disks if d not in self._device.ancestors]
        remove_disks = [bd for bd in self._device.blockdevs if not any(d in bd.ancestors for d in self._disks)]

        if remove_disks:
            raise BlivetAnsibleError("cannot remove members '%s' from pool '%s': Stratis doesn't "
                                     "support removing members from existing pools" %
                                     (", ".join(d.name for d in remove_disks),
                                      self._device.name))

        if not add_disks:
            return

        for disk in add_disks:
            member = self._create_one_member(disk)
            try:
                ac = ActionAddMember(self._device, member)
                self._blivet.devicetree.actions.add(ac)
            except Exception as e:
                raise BlivetAnsibleError("failed to add disk '%s' to pool '%s': %s" % (disk.name,
                                                                                       self._pool['name'],
                                                                                       str(e)))

    def _get_format(self):
        fmt = get_format("stratis")
        if not fmt.supported or not fmt.formattable:
            raise BlivetAnsibleError("required tools for managing Stratis are missing")

        return fmt

    def _create(self):
        if not self._device:
            members = self._create_members()
            try:
                if self._spec_dict['encryption'] and self._spec_dict['encryption_clevis_pin']:
                    clevis_config = devices.stratis.StratisClevisConfig(pin=self._spec_dict['encryption_clevis_pin'],
                                                                        tang_url=self._spec_dict['encryption_tang_url'],
                                                                        tang_thumbprint=self._spec_dict['encryption_tang_thumbprint'])
                    pool_device = self._blivet.new_stratis_pool(name=self._pool['name'],
                                                                parents=members,
                                                                encrypted=self._spec_dict['encryption'],
                                                                passphrase=self._spec_dict.get('encryption_password') or None,
                                                                key_file=self._spec_dict.get('encryption_key') or None,
                                                                clevis=clevis_config)
                else:
                    pool_device = self._blivet.new_stratis_pool(name=self._pool['name'],
                                                                parents=members,
                                                                encrypted=self._spec_dict['encryption'],
                                                                passphrase=self._spec_dict.get('encryption_password') or None,
                                                                key_file=self._spec_dict.get('encryption_key') or None)

            except Exception as e:
                raise BlivetAnsibleError("failed to set up pool '%s': %s" % (self._pool['name'], str(e)))

            self._blivet.create_device(pool_device)
            self._device = pool_device


_BLIVET_POOL_TYPES = {
    "partition": BlivetPartitionPool,
    "lvm": BlivetLVMPool,
    "stratis": BlivetStratisPool,
}


def _get_blivet_pool(blivet_obj, pool):
    """ Return an appropriate BlivetPool instance for the pool dict. """
    if 'type' not in pool or pool['type'] is None:
        pool['type'] = pool_defaults['type']

    if pool['type'] not in _BLIVET_POOL_TYPES:
        raise BlivetAnsibleError("Pool '%s' has unknown type '%s'" % (pool['name'], pool['type']))

    return _BLIVET_POOL_TYPES[pool['type']](blivet_obj, pool)


def manage_volume(b, volume):
    """ Schedule actions as needed to manage a single standalone volume. """
    bvolume = _get_blivet_volume(b, volume)
    bvolume.manage()
    volume['_device'] = bvolume._volume.get('_device', '')
    volume['_raw_device'] = bvolume._volume.get('_raw_device', '')
    volume['_mount_id'] = bvolume._volume.get('_mount_id', '')


def manage_pool(b, pool):
    """ Schedule actions as needed to manage a single pool and its volumes. """
    bpool = _get_blivet_pool(b, pool)
    bpool.manage()
    for (volume, bvolume) in zip(pool['volumes'], bpool._blivet_volumes):
        volume['_device'] = bvolume._volume.get('_device', '')
        volume['_raw_device'] = bvolume._volume.get('_raw_device', '')
        volume['_mount_id'] = bvolume._volume.get('_mount_id', '')


class FSTab(object):
    def __init__(self, blivet_obj):
        self._blivet = blivet_obj
        self._entries = list()
        self.parse()

    def lookup(self, key, value):
        return next((e for e in self._entries if e.get(key) == value), None)

    def reset(self):
        self._entries = list()

    def parse(self):
        if self._entries:
            self.reset()

        if not os.path.exists('/etc/fstab'):
            return

        with open('/etc/fstab') as f:
            for line in f.readlines():
                if line.lstrip().startswith("#"):
                    continue

                fields = line.split()
                if len(fields) < 6:
                    continue

                device = self._blivet.devicetree.resolve_device(fields[0])
                self._entries.append(dict(device_id=fields[0],
                                          device_path=getattr(device, 'path', None),
                                          fs_type=fields[2],
                                          mount_point=fields[1],
                                          mount_options=fields[3]))


def get_mount_info(pools, volumes, actions, fstab):
    """ Return a list of argument dicts to pass to the mount module to manage mounts.

        The overall approach is to remove existing mounts associated with file systems
        we are removing and those with changed mount points, re-adding them with the
        new mount point later.

        Removed mounts go directly into the mount_info list, which is the return value,
        while added/active mounts to a list that gets appended to the mount_info list
        at the end to ensure that removals happen first.
    """
    mount_info = list()
    mount_vols = list()

    # account for mounts removed by removing or reformatting volumes
    if actions:
        for action in actions:
            if action.is_destroy and action.is_format and action.format.type is not None:
                mount = fstab.lookup('device_path', action.device.path)
                if mount is not None:
                    mount_info.append({"src": mount['device_id'], "path": mount['mount_point'],
                                       'state': 'absent', 'fstype': mount['fs_type']})

    def handle_new_mount(volume, fstab):
        replace = None
        mounted = False

        mount = fstab.lookup('device_path', volume['_device'])
        if (volume['mount_point'] and volume['mount_point'].startswith('/')) \
           or volume['fs_type'] == 'swap':
            mounted = True

        # handle removal of existing mounts of this volume
        if mount and mount['fs_type'] != 'swap' and mount['mount_point'] != volume['mount_point']:
            replace = dict(path=mount['mount_point'], state="absent")

        return mounted, replace

    # account for mounts that we set up or are replacing in pools
    for pool in pools:
        for volume in pool['volumes']:
            if pool['state'] == 'present' and volume['state'] == 'present':
                mounted, replace = handle_new_mount(volume, fstab)
                if replace:
                    mount_info.append(replace)
                if mounted:
                    mount_vols.append(volume)

    # account for mounts that we set up or are replacing in standalone volumes
    for volume in volumes:
        if volume['state'] == 'present':
            mounted, replace = handle_new_mount(volume, fstab)
            if replace:
                mount_info.append(replace)
            if mounted:
                mount_vols.append(volume)

    # mount parents before their children (e.g. / before /boot before /boot/efi)
    # regardless of the order of the pools and volumes in the configuration;
    # the sort is stable, so unrelated mounts and swap keep their order
    def mount_depth(volume):
        if volume['fs_type'] == "swap":
            return 0
        return len([part for part in volume['mount_point'].split('/') if part])

    mount_vols.sort(key=mount_depth)

    # the type to mount with can differ from the type to create, e.g. efi is mounted as vfat
    def mount_fstype(volume):
        return getattr(get_format(volume['fs_type']), 'mount_type', volume['fs_type'])

    for volume in mount_vols:
        mount_info.append({'src': volume['_mount_id'],
                           'path': volume['mount_point'] if volume['fs_type'] != "swap" else "none",
                           'fstype': mount_fstype(volume),
                           'opts': volume['mount_options'],
                           'dump': volume['mount_check'],
                           'passno': volume['mount_passno'],
                           'state': 'mounted' if volume['fs_type'] != "swap" else "present",
                           'owner': volume['mount_user'],
                           'group': volume['mount_group'],
                           'mode': volume['mount_mode']})

    return mount_info


# Assisted by OpenCode using model GPT-6.2 Astra
class CryptTab(object):
    """Snapshot boot identities before blivet renames or removes devices."""

    def __init__(self, devicetree, path='/etc/crypttab'):
        self.entries = []
        if not os.path.exists(path):
            return
        with open(path) as stream:
            for line in stream:
                fields = line.split()
                if len(fields) < 2 or fields[0].startswith('#'):
                    continue
                backing = devicetree.resolve_device(fields[1])
                if backing is None and fields[1].startswith('/dev/'):
                    # Some blivet versions do not resolve all device symlinks.
                    real_path = os.path.realpath(fields[1])
                    backing = next((d for d in devicetree.devices if os.path.realpath(d.path) == real_path), None)
                self.entries.append((getattr(backing, 'path', fields[1]), fields[0], line.rstrip('\r\n')))

    def lookup(self, device, map_name):
        matches = [entry for entry in self.entries if entry[0] == device.path]
        if len(matches) > 1:
            raise BlivetAnsibleError("multiple crypttab entries for device '%s'" % device.path)
        name = matches[0][1] if matches else map_name
        if any(backing != device.path and other == name for backing, other, unused in self.entries):
            raise BlivetAnsibleError("crypttab name '%s' refers to a different device" % name)
        return matches[0][2] if matches else None


def get_volume_crypttab_options(devicetree, pools, volumes):
    options = {}
    volumes = volumes[:]
    for pool in pools:
        if pool['state'] == 'present':
            volumes.extend(pool['volumes'])
    for volume in volumes:
        if volume['state'] != 'present' or volume.get('crypttab_options') is None:
            continue
        raw = devicetree.resolve_device(volume['_raw_device'])
        if raw is None or raw.format.type != 'luks':
            raise BlivetAnsibleError("no LUKS backing device for volume '%s'" % volume['name'])
        if raw in options and options[raw] != volume['crypttab_options']:
            raise BlivetAnsibleError("conflicting crypttab_options for device '%s'" % raw.path)
        options[raw] = volume['crypttab_options']
    return options


def set_crypttab_options(line, options):
    """Replace only field four, retaining the original spelling, spacing and comment."""
    fields = []
    for field in re.finditer(r'\S+', line):
        if field.group().startswith('#'):
            break
        fields.append(field)
    if len(fields) not in (2, 3, 4):
        raise BlivetAnsibleError("invalid crypttab entry for '%s'" % line.split()[0])
    if len(fields) == 4:
        start = fields[3].start() if options else fields[2].end()
        return line[:start] + options + line[fields[3].end():]
    if options:
        end = fields[-1].end()
        return line[:end] + (' - ' if len(fields) == 2 else ' ') + options + line[end:]
    return line


def get_crypt_info(actions, options=None, crypttab=None):
    """Account for LUKS lifecycle actions and explicitly managed boot options."""
    options = options or {}
    changes = []
    for action in actions:
        if not (action.is_format and action.format.type == 'luks'
                and (action.is_create or action.is_destroy)):
            continue
        changes.append((action.device, action.format, 'present' if action.is_create else 'absent'))

    created = {dev for dev, fmt, state in changes if state == 'present'}
    removed = {dev.path for dev, fmt, state in changes if state == 'absent'}
    changes.extend((dev, dev.format, 'present') for dev in options if dev not in created)

    info = []
    for device, fmt, state in changes:
        entry = dict(backing_device=device.path, name=fmt.map_name, password=fmt.key_file or '-', state=state)
        old = None
        # A replacement format must not retain the old LUKS UUID or key file.
        if crypttab is not None and (state == 'absent' or (device in options and device.path not in removed)):
            old = crypttab.lookup(device, fmt.map_name)
        if old:
            fields = old.split()
            entry['name'], entry['backing_device'] = fields[:2]
            # The third column is a boot-time key file, not the password used to unlock the volume.
            entry['password'] = fields[2] if len(fields) > 2 and not fields[2].startswith('#') else '-'
        if state == 'present' and device in options:
            if old:
                entry['line'] = set_crypttab_options(old, options[device])
                if entry['line'] == old:
                    continue
            elif options[device]:
                entry['line'] = '%(name)s %(backing_device)s %(password)s ' % entry + options[device]
        info.append(entry)

    return sorted(info, key=lambda e: e['state'])


def get_required_packages(b, pools, volumes):
    packages = list()
    for pool in pools:
        bpool = _get_blivet_pool(b, pool)
        packages.extend(bpool.required_packages)
        bpool._get_volumes()
        for bvolume in bpool._blivet_volumes:
            packages.extend(bvolume.required_packages)

    for volume in volumes:
        bvolume = _get_blivet_volume(b, volume)
        packages.extend(bvolume.required_packages)

    return sorted(list(set(packages)))


def update_fstab_identifiers(b, pools, volumes):
    """ Update fstab device identifiers.

        This is to pick up new UUIDs for newly-formatted devices.
    """
    all_volumes = volumes[:]
    for pool in pools:
        if not pool['state'] == 'present':
            continue

        all_volumes += pool['volumes']

    for volume in all_volumes:
        if volume['state'] == 'present':
            device = b.devicetree.resolve_device(volume['_mount_id'])
            if device is None and volume['encryption']:
                device = b.devicetree.resolve_device(volume['_raw_device'])
                if device is not None and not device.isleaf:
                    device = device.children[0]
                    volume['_device'] = device.path

            if device is None:
                raise BlivetAnsibleError("failed to look up device for volume %s (%s/%s)" % (volume['name'], volume['_device'], volume['_mount_id']))
            volume['_mount_id'] = device.fstab_spec
            # Do not activate swap on a mapping opened only for check-mode inspection.
            if device.format.type == 'swap' and not (check_mode and device.raw_device.format in temporary_luks_formats):
                device.format.setup()

            if device.status:
                volume['_kernel_device'] = os.path.realpath(device.path)
            if device.raw_device.status:
                volume['_raw_kernel_device'] = os.path.realpath(device.raw_device.path)


def activate_swaps(b, pools, volumes):
    """ Activate all swaps specified as present. """
    all_volumes = volumes[:]
    for pool in pools:
        if not pool['state'] == 'present':
            continue

        all_volumes += pool['volumes']

    for volume in all_volumes:
        if volume['state'] == 'present':
            device = b.devicetree.resolve_device(volume['_mount_id'])
            if device.format.type == 'swap' and not (check_mode and device.raw_device.format in temporary_luks_formats):
                device.format.setup()


def format_option(name, option, input, indent):
    output = input
    space = " " * indent
    output = output + space + name + ":\n"
    space = space + (" " * 4)
    opt_type = option.get("type")
    opt_description = option.get("description", name)
    output = output + space + "description: " + opt_description + "\n"
    output = output + space + "type: " + opt_type + "\n"
    opt_default = option.get("default")
    if opt_default is not None:
        if opt_type == "list" and not opt_default:
            opt_default = "[]"
        elif opt_type == "dict" and not opt_default:
            opt_default = "{}"
        elif opt_type == "bool":
            if opt_default is True or opt_default is False:
                opt_default = str(opt_default).lower()
        elif opt_type == "str" and opt_default == "":
            opt_default = "''"
        output = output + space + "default: " + opt_default + "\n"
    if option.get("required"):
        output = output + space + "required: true\n"
    if "choices" in option:
        output = output + space + "choices: " + str(option["choices"]) + "\n"
    if "elements" in option:
        output = output + space + "elements: " + str(option["elements"]) + "\n"
    if "aliases" in option:
        output = output + space + "aliases: " + str(option["aliases"]) + "\n"
    return output


def generate_module_doc(module_args, input="", indent=4):
    init_space = " " * indent
    opt_space = init_space + (" " * 4)
    output = input
    for key, value in module_args.items():
        output = format_option(key, value, output, indent)
        suboptions = value.get("options")
        if suboptions:
            output = output + opt_space + "suboptions:\n"
            output = generate_module_doc(suboptions, output, indent + 8)
    return output


def run_module():
    # available arguments/parameters that a user can pass
    # NOTE: The encryption_key parameter is the name of the key file, not the
    # actual key.  This is confusing because it is also referred to as "password"
    # in the crypts dict.  Since this is just a filename, it does not need to
    # be marked as no_log - however, since the name is "encryption_key", Ansible
    # thinks that it should be marked as no_log, so we have to explicitly mark
    # it as no_log=False for ansible-test.
    # see https://github.com/linux-system-roles/storage/pull/546
    common_volume_opts = dict(crypttab_options=dict(type='str'),
                              encryption_tpm2=dict(type='dict', default=None,
                                                   options=dict(pcrs=dict(type='list', elements='int', required=True),
                                                                mode=dict(type='str', choices=['enroll', 'only'], default='enroll'))),
                              encryption=dict(type='bool'),
                              encryption_cipher=dict(type='str'),
                              encryption_key=dict(type='str', no_log=False),
                              encryption_key_size=dict(type='int'),
                              encryption_luks_version=dict(type='str'),
                              encryption_password=dict(type='str', no_log=True),
                              fs_create_options=dict(type='str'),
                              fs_label=dict(type='str'),
                              fs_type=dict(type='str'),
                              mount_options=dict(type='str'),
                              mount_point=dict(type='str'),
                              mount_user=dict(type='str'),
                              mount_group=dict(type='str'),
                              mount_mode=dict(type='str'),
                              name=dict(type='str'),
                              raid_level=dict(type='str'),
                              size=dict(type='str'),
                              state=dict(type='str', default='present', choices=['present', 'absent']),
                              type=dict(type='str'))
    volume_opts = copy.deepcopy(common_volume_opts)
    volume_opts.update(
        dict(disks=dict(type='list', elements='str', default=list()),
             raid_device_count=dict(type='int'),
             raid_spare_count=dict(type='int'),
             raid_metadata_version=dict(type='str'),
             raid_chunk_size=dict(type='str')))
    pool_volume_opts = copy.deepcopy(common_volume_opts)
    pool_volume_opts.update(
        dict(cached=dict(type='bool'),
             cache_devices=dict(type='list', elements='str', default=list()),
             cache_mode=dict(type='str'),
             cache_size=dict(type='str'),
             compression=dict(type='bool'),
             deduplication=dict(type='bool'),
             part_type=dict(type='str'),
             raid_disks=dict(type='list', elements='str', default=list()),
             raid_stripe_size=dict(type='str'),
             thin_pool_name=dict(type='str'),
             thin_pool_size=dict(type='str'),
             thin=dict(type='bool', default=False),
             vdo_pool_size=dict(type='str')))

    module_args = dict(
        pools=dict(type='list', elements='dict',
                   options=dict(disks=dict(type='list', elements='str', default=list()),
                                encryption=dict(type='bool'),
                                encryption_cipher=dict(type='str'),
                                encryption_key=dict(type='str', no_log=False),
                                encryption_key_size=dict(type='int'),
                                encryption_luks_version=dict(type='str'),
                                encryption_password=dict(type='str', no_log=True),
                                encryption_clevis_pin=dict(type='str'),
                                encryption_tang_url=dict(type='str'),
                                encryption_tang_thumbprint=dict(type='str'),
                                grow_to_fill=dict(type='bool'),
                                name=dict(type='str'),
                                raid_level=dict(type='str'),
                                raid_device_count=dict(type='int'),
                                raid_spare_count=dict(type='int'),
                                raid_metadata_version=dict(type='str'),
                                raid_chunk_size=dict(type='str'),
                                shared=dict(type='bool'),
                                state=dict(type='str', default='present', choices=['present', 'absent']),
                                type=dict(type='str'),
                                volumes=dict(type='list', elements='dict', default=list(),
                                             options=pool_volume_opts))),
        volumes=dict(type='list', elements='dict',
                     options=volume_opts),
        packages_only=dict(type='bool', required=False, default=False),
        disklabel_type=dict(type='str', required=False, default=None),
        safe_mode=dict(type='bool', required=False, default=True),
        pool_defaults=dict(type='dict', required=False),
        volume_defaults=dict(type='dict', required=False),
        use_partitions=dict(type='bool', required=False),
        destroy_partition_device=dict(type='bool', required=False, default=True),
        diskvolume_mkfs_option_map=dict(type='dict', required=False, default={}),
        uses_kmod_kvdo=dict(type='bool', required=False, default=False),
    )

    # comment this out if not generating module docs
    # mod_arg_str = generate_module_doc(module_args)

    # seed the result dict in the object
    result = dict(
        changed=False,
        actions=list(),
        leaves=list(),
        mounts=list(),
        crypts=list(),
        pools=list(),
        volumes=list(),
        packages=list(),
        # mod_arg_str=mod_arg_str,
    )

    module = AnsibleModule(argument_spec=module_args,
                           supports_check_mode=True)

    # Generic defaults are dictionaries rather than typed volume parameters.
    for field in ('volume_defaults', 'pool_defaults'):
        password = (module.params.get(field) or {}).get('encryption_password')
        if password:
            module.no_log_values.add(password)

    errors, updated_params = validate_parameters(module_args, module.params)
    if errors:
        module.fail_json(msg="Parameter check failed: %s" % errors)

    module.params.update(updated_params)

    if not BLIVET_PACKAGE:
        module.fail_json(msg="Failed to import the blivet or blivet3 Python modules",
                         exception=inspect.cleandoc("""
                         blivet3 exception:
                         {}
                         blivet exception:
                         {}""").format(LIB_IMP_ERR3, LIB_IMP_ERR))

    if not module.params['pools'] and not module.params['volumes']:
        module.exit_json(**result)

    global disklabel_type
    disklabel_type = module.params['disklabel_type']

    global use_partitions
    use_partitions = module.params['use_partitions']

    global destroy_partition_device
    destroy_partition_device = module.params['destroy_partition_device']

    global safe_mode
    safe_mode = module.params['safe_mode']

    global diskvolume_mkfs_option_map
    diskvolume_mkfs_option_map = module.params['diskvolume_mkfs_option_map']

    global pool_defaults
    if 'pool_defaults' in module.params:
        pool_defaults = module.params['pool_defaults']

    global volume_defaults
    if 'volume_defaults' in module.params:
        volume_defaults = module.params['volume_defaults']
        if volume_defaults and volume_defaults.get('encryption_tpm2') is not None:
            module.fail_json(msg="set encryption_tpm2 on the individual volume, not in volume_defaults")

    global uses_kmod_kvdo
    uses_kmod_kvdo = module.params['uses_kmod_kvdo']

    global check_mode
    check_mode = module.check_mode
    del temporary_luks_formats[:]
    global temporary_luks_udev
    temporary_luks_udev = CheckModeLUKSUdev(module) if check_mode else None

    # Finish discovery and restore temporary mappings before emitting any JSON.
    errors = []
    try:
        _run_storage(module, result)
    except Exception as e:
        errors.append(str(e))
    finally:
        while temporary_luks_formats:
            fmt = temporary_luks_formats.pop()
            try:
                fmt.teardown()
            except Exception as e:
                errors.append("failed to close temporary LUKS mapping '%s': %s" % (fmt.map_name, str(e)))
        if temporary_luks_udev is not None:
            try:
                temporary_luks_udev.restore()
            except Exception as e:
                errors.append("failed to remove temporary LUKS udev rule: %s" % e)

    if errors:
        module.fail_json(msg="; ".join(errors), **result)
    module.exit_json(**result)


def _run_storage(module, result):
    """Collect results before returning control for cleanup and JSON output."""
    b = Blivet()
    b.reset()
    fstab = FSTab(b)
    actions = list()

    if module.params['packages_only']:
        result['packages'] = get_required_packages(b, module.params['pools'], module.params['volumes'])
        groups = [module.params['volumes']] + [p['volumes'] for p in module.params['pools'] if p['state'] == 'present']
        result['tpm2_required'] = any(v.get('encryption_tpm2') is not None and v['state'] == 'present' for group in groups for v in group)
        return

    crypttab = CryptTab(b.devicetree)
    b._storage_tpm_enrollments = {}

    def record_action(action):
        if action.is_format and action.format.type is None:
            return

        actions.append(action)

    def udev_trigger_device(device):
        """Trigger a udev change event for the device and wait for udev."""
        sys_path = device.path
        if os.path.islink(sys_path):
            sys_path = os.readlink(sys_path)
        udev.trigger(action='change', subsystem='block', name=os.path.basename(sys_path))

    # Assisted by goose using model(s) glm-5-3
    def ensure_udev_update(action):
        if action.is_create or action.is_configure:
            udev_trigger_device(action.device)

            # The md superblocks of the member devices are written by mdadm
            # when the array is created, which is after the "create format
            # mdmember" actions for the members have already triggered udev
            # updates for the members above.  If udev never processes a
            # change event for a member after its superblock has been
            # written, the udev database will not show the member as being
            # part of the array.  A subsequent run will then not recognize
            # the member as an md member and may schedule destructive
            # actions (e.g. destroying and recreating the array).  blivet
            # >= 3.12.0 does this in MDRaidArrayDevice._create() (upstream
            # commit 8f0585933d); do it here so that the role also works
            # with older versions of blivet.
            if isinstance(action.device, devices.MDRaidArrayDevice):
                for member in action.device.members:
                    udev_trigger_device(member)

    def action_dict(action):
        return dict(action=action.type_desc_str,
                    fs_type=action.format.type if action.is_format else None,
                    device=action.device.path)

    duplicates = find_duplicate_names(module.params['pools'])
    if duplicates:
        raise BlivetAnsibleError("multiple pools with the same name: {0}".format(",".join(duplicates)))
    for pool in module.params['pools']:
        duplicates = find_duplicate_names(pool.get('volumes', list()))
        if duplicates:
            raise BlivetAnsibleError("multiple volumes in pool '{0}' with the "
                                     "same name: {1}".format(pool['name'], ",".join(duplicates)))
        manage_pool(b, pool)

    duplicates = find_duplicate_names(module.params['volumes'])
    if duplicates:
        raise BlivetAnsibleError("multiple volumes with the same name: {0}".format(",".join(duplicates)))
    for volume in module.params['volumes']:
        manage_volume(b, volume)

    scheduled = b.devicetree.actions.find()
    crypttab_options = get_volume_crypttab_options(b.devicetree, module.params['pools'], module.params['volumes'])
    # Catch ambiguous boot identities before committing storage changes.
    result['crypts'] = get_crypt_info(scheduled, crypttab_options, crypttab)
    result['packages'] = b.packages[:]

    for enrollment in b._storage_tpm_enrollments.values():
        enrollment.before_commit()

    for action in scheduled:
        if action.is_destroy and action.is_format and action.format.exists and \
           (action.format.mountable or action.format.type == "swap"):
            action.format.teardown()

    if scheduled:
        # execute the scheduled actions, committing changes to disk
        callbacks.action_executed.add(record_action)
        callbacks.action_executed.add(ensure_udev_update)

        try:
            b.devicetree.actions.process(devices=b.devicetree.devices, dry_run=module.check_mode)
        except Exception as e:
            # Assisted by OpenCode using model GPT-6.2 Astra
            # Only completed actions are known to have changed storage.
            result['changed'] = bool(actions)
            raise BlivetAnsibleError("Failed to commit changes to disk: %s" % str(e))
        else:
            # A successful dry run predicts a change without executing actions.
            result['changed'] = True
        finally:
            result['actions'] = [action_dict(a) for a in actions]

    # Return only device identity and input indices, never unlock material.
    # The role runs enrollment *after* restoring the service masks, but before
    # publishing a boot entry. This also keeps token-only edits out of actions.
    result['tpm2_enrollments'] = []
    groups = [(-1, module.params['volumes'])] + [(idx, pool['volumes']) for idx, pool in enumerate(module.params['pools'])]
    for pi, vols in groups:
        for vi, vol in enumerate(vols):
            enrollment = b._storage_tpm_enrollments.get(id(vol))
            if not enrollment or (enrollment.token is not None and not enrollment.pending):
                continue
            raw = b.devicetree.resolve_device(vol['_raw_device'])
            if raw is None or raw.format.type != 'luks' or raw.format.luks_version != 'luks2':
                raise TPM2Error("cannot resolve the requested LUKS2 backing volume")
            result['tpm2_enrollments'].append(dict(pool=pi, volume=vi, path=raw.path, uuid=raw.format.uuid,
                                                   planned=bool(module.check_mode and enrollment.is_new)))

    update_fstab_identifiers(b, module.params['pools'], module.params['volumes'])
    activate_swaps(b, module.params['pools'], module.params['volumes'])

    result['mounts'] = get_mount_info(module.params['pools'], module.params['volumes'], actions, fstab)
    if not module.check_mode and scheduled:
        # Blivet assigns final LUKS mapper names during format creation.
        result['crypts'] = get_crypt_info(actions, crypttab_options, crypttab)
    result['leaves'] = [d.path for d in b.devicetree.leaves]
    result['pools'] = module.params['pools']
    result['volumes'] = module.params['volumes']


def main():
    run_module()


if __name__ == '__main__':
    main()
