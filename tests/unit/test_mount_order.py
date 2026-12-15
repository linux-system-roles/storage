"""This module tests the order of the mounts returned by get_mount_info in blivet.py"""
from __future__ import absolute_import, division, print_function

__metaclass__ = type

try:
    from unittest import mock
except ImportError:  # py2
    import mock

import pytest

import blivet


class FakeFstab(object):
    def lookup(self, key, value):
        return None


def fake_get_format(fs_type, *args, **kwargs):
    """Stand-in for blivet.formats.get_format.

    library/blivet.py imports get_format from the blivet library, which is
    not available in the test environment.  The only behavior the tests rely
    on is the mount_type of the format, which can differ from the type to
    create, e.g. efi is mounted as vfat.
    """
    mount_type = "vfat" if fs_type == "efi" else fs_type
    return mock.Mock(mount_type=mount_type)


@pytest.fixture(autouse=True)
def mock_get_format():
    # library/blivet.py only defines get_format when the blivet library is
    # installed, hence create=True
    with mock.patch("blivet.get_format", fake_get_format, create=True):
        yield


def make_volume(name, mount_point, fs_type="ext4", state="present"):
    return dict(name=name,
                state=state,
                fs_type=fs_type,
                mount_point=mount_point,
                mount_options="defaults",
                mount_check=0,
                mount_passno=0,
                mount_user=None,
                mount_group=None,
                mount_mode=None,
                _device="/dev/%s" % name,
                _mount_id="UUID=%s" % name)


def make_pool(name, volumes, state="present"):
    return dict(name=name, state=state, volumes=volumes)


def paths(mount_info):
    return [mount["path"] for mount in mount_info]


def test_pool_with_children_before_pool_with_root():
    """The /boot and /boot/efi partitions come before the pool holding /"""
    pools = [
        make_pool("/dev/vda", [make_volume("vda1", "/boot"),
                               make_volume("vda2", "/boot/efi", fs_type="efi")]),
        make_pool("vg.rh", [make_volume("swap", None, fs_type="swap"),
                            make_volume("root", "/")]),
    ]

    mount_info = blivet.get_mount_info(pools, [], [], FakeFstab())

    assert paths(mount_info) == ["none", "/", "/boot", "/boot/efi"]
    assert [mount["state"] for mount in mount_info] == ["present", "mounted", "mounted", "mounted"]
    assert [mount["fstype"] for mount in mount_info] == ["swap", "ext4", "ext4", "vfat"]


def test_nested_mounts_in_reverse_order():
    pools = [make_pool("pool", [make_volume("a", "/var/lib/data"),
                                make_volume("b", "/var/lib"),
                                make_volume("c", "/var"),
                                make_volume("d", "/")])]

    mount_info = blivet.get_mount_info(pools, [], [], FakeFstab())

    assert paths(mount_info) == ["/", "/var", "/var/lib", "/var/lib/data"]


def test_standalone_volumes_are_ordered_too():
    volumes = [make_volume("a", "/boot/efi"), make_volume("b", "/")]
    pools = [make_pool("pool", [make_volume("c", "/boot")])]

    mount_info = blivet.get_mount_info(pools, volumes, [], FakeFstab())

    assert paths(mount_info) == ["/", "/boot", "/boot/efi"]


def test_same_depth_keeps_configured_order():
    pools = [make_pool("pool", [make_volume("b", "/srv"),
                                make_volume("a", "/data"),
                                make_volume("c", "/opt")])]

    mount_info = blivet.get_mount_info(pools, [], [], FakeFstab())

    assert paths(mount_info) == ["/srv", "/data", "/opt"]


# Assisted by OpenCode using model GPT-6.2 Astra
def test_fstab_only_relocation_does_not_unmount_or_chmod_the_underlay():
    volume = make_volume("manual", "/new")
    volume.update(encryption_luks_final_state="preserve", _fstab_only=True, _mounted_here=False, mount_mode="0700")
    fstab = mock.Mock()
    fstab.lookup.side_effect = lambda field, value: (dict(mount_point="/old", fs_type="ext4")
                                                     if field == "device_id" and value == volume["_mount_id"] else None)
    removed, added = blivet.get_mount_info([], [volume], [], fstab)
    assert removed == dict(path="/old", state="absent_from_fstab")
    assert added["path"] == "/new" and added["state"] == "present"
    assert added["mode"] is None


def test_trailing_slash_and_absent_volumes():
    pools = [make_pool("pool", [make_volume("a", "/boot/"),
                                make_volume("b", "/"),
                                make_volume("c", "/gone", state="absent")]),
             make_pool("removed", [make_volume("d", "/removed")], state="absent")]

    mount_info = blivet.get_mount_info(pools, [], [], FakeFstab())

    assert paths(mount_info) == ["/", "/boot/"]


@pytest.mark.parametrize("order", [(0, 1, 2), (2, 1, 0), (1, 2, 0)])
def test_result_independent_of_configured_order(order):
    mounts = ["/", "/boot", "/boot/efi"]
    pools = [make_pool("pool%d" % i, [make_volume("v%d" % i, mounts[i])]) for i in order]

    mount_info = blivet.get_mount_info(pools, [], [], FakeFstab())

    assert paths(mount_info) == mounts
