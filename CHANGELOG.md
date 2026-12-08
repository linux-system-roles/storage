Changelog
=========

[1.23.1] - 2026-12-08
--------------------

### Other Changes

- refactor: Replace null placeholders with argument_specs validation (#704)
- ci: bump github/codeql-action from 4.39.3 to 4.39.5 in the all-actions group (#705)
- refactor: replace raw types with str for size and cache_size (#706)

[1.23.0] - 2026-11-23
--------------------

### New Features

- feat: Argument spec implementation for storage role (#654)
- feat: allow existing partitions as members of LVM pools (#671)

### Bug Fixes

- fix(packages): install mdadm for RAID support (#677)
- fix: mount according to mount_depth (#678)
- fix: mount an efi volume as vfat (#681)
- fix: reload systemd after crypttab changes (#688)
- fix: work around blivet < 3.4.1 failure to remove LVM pool members (#697)
- fix: ensure udev sees md raid member formats after array creation (#700)

### Other Changes

- ci: no CI test by default - implement slash commands for CI tests [citest_skip] (#662)
- ci: ansible-test-milestone is now version 2.23 - update sanity ignore files (#663)
- ci: allow lsr org members to run ci tests (#664)
- ci: Run Dependabot monthly and group changes in a single PR (#670)
- ci: bump tox-lsr version 3.21.0, myrotvorets/set-commit-status-action, support leap-16.0 (#672)
- ci: use shared actions and lock workflow dependencies (#673)
- ci: use shared actions and lock workflow dependencies (#674)
- ci: Use order 10 for centos vault task so that it runs first (#675)
- test: check invalid inputs for correct error message (#676)
- docs: add AI policy; update setup-python, codeql actions (#679)
- ci: retry centos vault repo failures using new package_retry yum/dnf plugin (#680)
- docs: tag markdown plain text blocks correctly (#682)
- ci: Use a fixed 5 minute backoff for CentOS vault repos (#683)
- ci: support Fedora 45, Ansible 2.22; drop Fedora 43 (#684)
- ci: use ubuntu 24.04 for test envs that use py39 (#685)
- ci: use ubuntu 26.04 with podman 5.x and disable apparmor restriction (#689)
- test: mock get_format to fix failing python unit tests (#692)
- test: fix findmnt args, use very invalid block size (#693)
- docs: add AGENTS.md with shared developer conventions from .github (#694)
- test: fix findmnt args, use very invalid block size (#696)
- test: remove all installed stratis packages in tests_stratis.yml cleanup (#698)
- docs: remove extra blank lines from .coderabbit.yaml (#699)
- ci: update tox-lsr for support for tests/module_utils (#701)
- test: move test-only modules to tests/library and tests/module_utils (#702)

[1.22.1] - 2026-09-17
--------------------

### Bug Fixes

- fix: Select mount module by managed node python version (#647)
- fix: Move mount calls to a shared include task file (#660)

### Other Changes

- ci: use commit hash for github action, add persist-credentials false [citest_skip] (#644)
- ci: refactor build_docs so that pandoc runs in isolated read-only job [citest_skip] (#645)
- ci: use exact match for systemroller instead of contains [citest_skip] (#646)
- ci(build_docs): fix pandoc container syntax [citest_skip] (#648)
- ci: [citest_skip] bump github/codeql-action/init from 4.37.4 to 4.37.9 (#649)
- ci: [citest_skip] bump myrotvorets/set-commit-status-action from 2774e1f040c82ed70a76b4b5cd53bb11ffaedd0a to c0f880c99d91381c6fdb97726f03feb8004409b4 (#650)
- ci: [citest_skip] bump actions/download-artifact from 7.0.0 to 8.0.1 (#651)
- ci: [citest_skip] bump codespell-project/actions-codespell from 2.1 to 2.2 (#652)
- ci: [citest_skip] bump github/codeql-action/analyze from 4.37.4 to 4.37.9 (#653)
- ci: tell flake8 to ignore copied mount_python_27.py (#655)
- refactor: Relax collection constraints, gate vendored modules by python version, update ci versions [citest_skip] (#656)
- ci: do not run ci tests by default, require citest comment or label [citest_skip] (#657)
- ci: replace weekly_ci with periodic_ci, stagger schedules [citest_skip] (#658)
- ci: update status when action triggered by issue comment (#659)

[1.22.0] - 2026-08-06
--------------------

### New Features

- feat: Write roles fingerprints to /var/log/sysroles.jsonl [citest_skip] (#641)

### Other Changes

- test: add debugging for raid tests (#625)
- ci: Bump codecov/codecov-action from 6 to 7 (#630)
- ci: Bump actions/checkout from 6 to 7 (#631)
- ci: Use our own pr_title_lint.py instead of NPM commitlint [citest_skip] (#633)
- ci: bump tox-lsr version to 3.20.0 to fix tox 4.58 api breakage [citest_skip] (#634)
- ci: Add support for Fedora 44 and drop Fedora 42 - use ansible-core 2.21 [citest_skip] (#636)
- ci: Bump actions/setup-python from 6 to 7 (#637)
- ci: Bump github/codeql-action from 4 to 4.37.3 (#638)
- ci: ensure dependabot updates do not invoke ci tests [citest_skip] (#639)
- ci: [citest_skip] Bump github/codeql-action from 4.37.3 to 4.37.4 (#640)

[1.21.3] - 2026-06-25
--------------------

### Other Changes

- docs: move ostree stratis to README.md ostree section [citest_skip] (#628)

[1.21.2] - 2026-06-24
--------------------

### Bug Fixes

- fix: only install stratis if requested (#624)

### Other Changes

- refactor: use ansible.posix 2.1.X for EL7 compatibility [citest_skip] (#621)
- ci: Add config file for CodeRabbit with custom rules (#622)
- ci: Skip reviews for PRs with [citest_skip] in the title (#623)
- test: remove unused files (#626)

[1.21.1] - 2026-05-07
--------------------

### Bug Fixes

- fix: add verbosity-based no_log to facts modules (#619)

### Other Changes

- test: refactor test setup to add device info (#617)
- ci: Bump actions/github-script from 8 to 9 (#618)

[1.21.0] - 2026-04-28
--------------------

### New Features

- feat: add role fingerprint to system journal (#614)

### Bug Fixes

- fix: use correct encryption_key parameter, improve error messages (#601)

### Other Changes

- test: ensure role gathers the facts it uses by having test clear_facts before include_role (#593)
- ci: Bump codecov/codecov-action from 5 to 6 (#602)
- ci: fix yum repos to use devel site instead of old site name [citest_skip] (#603)
- ci: use codecov @v6 [citest_skip] (#604)
- refactor: comply with Ansible partner certification checks [citest_skip] (#605)
- ci: update header for run_role_with_clear_facts [citest_skip] (#606)
- test: support ansible-test milestone version 2.22 (#610)
- ci: Comply with Ansible partner certification checking [citest_skip] (#612)
- ci: ansible-lint requires dependencies to be installed [citest_skip] (#613)
- test: add role fingerprints to syslog (#615)

[1.20.0] - 2026-03-16
--------------------

### New Features

- feat: Added support for debian 13 [WIP] (#598)

### Other Changes

- ci: bump actions/upload-artifact from 6 to 7 (#594)
- ci: tox-lsr 3.16.0 - fix qemu tox test failures - rename to qemu-ansible-core-X-Y [citest_skip] (#595)
- ci: tox-lsr 3.17.0 - container test improvements, use ansible 2.20 for fedora 43 [citest_skip] (#596)
- ci: tox-lsr 3.17.1 - previous update broke container tests, this fixes them [citest_skip] (#599)

[1.19.5] - 2026-02-23
--------------------

### Bug Fixes

- fix: ensure libblockdev-loop package on EL7 for loop mounts (#591)

### Other Changes

- ci: tox-lsr version 3.15.0 [citest_skip] (#588)
- ci: Add Fedora 43, remove Fedora 41 from Testing Farm CI (#589)
- ci: Ansible version must be string, not float [citest_skip] (#590)

[1.19.4] - 2026-02-06
--------------------

### Bug Fixes

- fix: Volume with no size is same as size 100% - fixes divide by zero error (#583)

### Other Changes

- ci: bump ansible/ansible-lint from 25 to 26 (#584)
- ci: skip most CI checks if title contains citest skip [citest_skip] (#585)
- ci: ansible-lint - remove .collection directory from converted collection [citest_skip] (#586)

[1.19.3] - 2026-01-13
--------------------

### Bug Fixes

- fix: add vdo package for Fedora OSTree (#579)

### Other Changes

- ci: use ANSIBLE_INJECT_FACT_VARS=false by default for testing (#580)

[1.19.2] - 2026-01-06
--------------------

### Bug Fixes

- fix: check for no disks specified and report correct error (#575)

### Other Changes

- ci: bump actions/checkout from 5 to 6 (#573)
- ci: add qemu tests for Fedora 43, drop Fedora 41 (#574)
- ci: bump actions/upload-artifact from 5 to 6 (#576)
- refactor: handle INJECT_FACTS_AS_VARS=false by using ansible_facts instead (#577)

[1.19.1] - 2025-11-17
--------------------

### Bug Fixes

- fix: cannot use community-general version 12 - no py27 and py36 support (#571)

### Other Changes

- ci: bump github/codeql-action from 3 to 4 (#566)
- ci: bump actions/upload-artifact from 4 to 5 (#567)
- ci: use versioned upload-artifact instead of master; bump codeql-action to v4; bump upload-artifact to v5 (#568)
- ci: bump tox-lsr to 3.13.0 (#569)
- ci: bump tox-lsr to 3.14.0 - this moves standard-inventory-qcow2 to tox-lsr (#570)

[1.19.0] - 2025-10-21
--------------------

### New Features

- feat: Add support for creating multiple partitions (#552)

### Bug Fixes

- fix: Allow running on systems without /etc/fstab present (#562)

### Other Changes

- ci: bump actions/checkout from 4 to 5 (#553)
- ci: rollout several recent changes to CI testing (#555)
- ci: support openSUSE Leap in qemu/kvm test matrix (#556)
- ci: use the new epel feature to enable EPEL for testing farm (#558)
- ci: use tox-lsr 3.12.0 for osbuild_config.yml feature (#560)
- ci: use JSON format for __bootc_validation (#561)
- ci: bump actions/setup-python from 5 to 6 (#563)
- ci: bump actions/github-script from 7 to 8 (#564)

[1.18.20] - 2025-08-01
--------------------

### Other Changes

- tests: Fix verification for LVM pool on top encrypted MD RAID (#549)
- test: fix error string checking for raid failures (#550)

[1.18.19] - 2025-07-24
--------------------

### Bug Fixes

- fix: Show better error when trying to create RAID without enough disks  (#545)
- fix: the encryption_key parameter should not be marked as no_log (#546)

### Other Changes

- test: test luks encryption key (#547)

[1.18.18] - 2025-07-09
--------------------

### Other Changes

- refactor: make task names unique; fix indentation (#542)
- refactor: correct volume names changed by previous fix (#543)

[1.18.17] - 2025-06-16
--------------------

### Bug Fixes

- fix: Fix getting PVs from raid_disks for RAID LVs (#536)

### Other Changes

- ci: Add Fedora 42; use tox-lsr 3.9.0; use lsr-report-errors for qemu tests (#534)
- ci: Add support for bootc end-to-end validation tests (#537)
- ci: Use ansible 2.19 for fedora 42 testing; support python 3.13 (#538)
- refactor: Ansible 2.19 support (#540)

[1.18.16] - 2025-05-16
--------------------

### Bug Fixes

- fix: Allow small size differences to match the device min size (#526)
- fix: Show error when trying to put LVM volume on partition pool (#531)

### Other Changes

- ci: bump tox-lsr to 3.8.0; rename qemu/kvm tests (#527)

[1.18.15] - 2025-05-02
--------------------

### Bug Fixes

- fix: Correctly check PVs for grow_to_fill feature (#523)

### Other Changes

- tests: Add a custom script for getting info about Stratis pools (#522)
- ci: bump sclorg/testing-farm-as-github-action from 3 to 4 (#524)

[1.18.14] - 2025-04-23
--------------------

### Other Changes

- ci: In test plans, prefix all relate variables with SR_ (#516)
- ci: Fix bug with ARTIFACTS_URL after prefixing with SR_ (#517)
- ci: several changes related to new qemu test, ansible-lint, python versions, ubuntu versions (#518)
- tests: Fix more cleanups; ci: Attach batch.txt and batch.report on failures (#519)
- ci: use tox-lsr 3.6.0; improve qemu test logging (#520)

[1.18.13] - 2025-03-06
--------------------

### Bug Fixes

- fix: there is no kmod-kvdo on EL10 and later (#514)

### Other Changes

- ci: Check spelling with codespell (#511)
- ci: Bump Ubuntu version for Python unit tests (#512)
- ci: Add test plan that runs CI tests and customize it for each role (#513)

[1.18.12] - 2025-02-02
--------------------

### Bug Fixes

- fix: ensure ostree has libblockdev and libblockdev-loop (#509)

### Other Changes

- ci: ansible-plugin-scan is disabled for now (#505)
- ci: bump ansible-lint to v25; provide collection requirements for ansible-lint (#508)

[1.18.11] - 2025-01-27
--------------------

### Bug Fixes

- fix: Fix PV grow_to_fill feature  (#502)

[1.18.10] - 2024-12-13
--------------------

### Other Changes

- tests: Do not 'fips-mode-setup' to enable FIPS on RHEL 10 (#489)
- test: skip fingerprint if fstab is not written (#496)
- test: add test for LUKS version 2 (#497)

[1.18.9] - 2024-12-04
--------------------

### Bug Fixes

- fix: VDO tests and packages fixes for Fedora and RHEL 10 (#490)

### Other Changes

- ci: bump codecov/codecov-action from 4 to 5 (#491)
- ci: Use Fedora 41, drop Fedora 39 (#492)
- ci: Use Fedora 41, drop Fedora 39 - part two (#493)

[1.18.8] - 2024-10-30
--------------------

### Other Changes

- ci: ansible-test action now requires ansible-core version (#484)
- ci: add YAML header to github action workflow files (#485)
- refactor: Use vars/RedHat_N.yml symlink for CentOS, Rocky, Alma wherever possible (#487)

[1.18.7] - 2024-08-29
--------------------

### Bug Fixes

- fix: Use blkid instead of lsblk in tests to get partition table (#480)
- fix: Skip Stratis tests on RHEL 8 and document Stratis support (#482)

### Other Changes

- ci: Add tags to TF workflow, allow more [citest bad] formats (#481)

[1.18.6] - 2024-08-21
--------------------

### Bug Fixes

- fix: add stratis to list of packages for ostree (#478)

[1.18.5] - 2024-08-19
--------------------

### Other Changes

- test: use pvcreate with a timeout and verbose logging (#476)

[1.18.4] - 2024-08-16
--------------------

### Bug Fixes

- fix: architecture is now a required fact (#473)

[1.18.3] - 2024-08-16
--------------------

### Other Changes

- chore: Add support for Oracle Linux 9.x (#469)

[1.18.2] - 2024-08-09
--------------------

### Bug Fixes

- fix: Add libblockdev s390 and FS plugins to blivet dependencies list (#467)

### Other Changes

- ci: Add workflow for ci_test bad, use remote fmf plan (#468)
- ci: Fix missing slash in ARTIFACTS_URL (#470)

[1.18.1] - 2024-08-01
--------------------

### Bug Fixes

- fix: Remove partition table from disk removed from a VG (#464)

### Other Changes

- ci: Add tft plan and workflow (#460)
- ci: Update fmf plan to add a separate job to prepare managed nodes (#463)
- ci: bump sclorg/testing-farm-as-github-action from 2 to 3 (#465)

[1.18.0] - 2024-07-23
--------------------

### New Features

- feat: write storage role fingerprint to /etc/fstab (#458)

### Other Changes

- docs: Fix multiple small issues in README.md (#456)

[1.17.1] - 2024-07-02
--------------------

### Bug Fixes

- fix: add support for EL10 (#452)

### Other Changes

- ci: ansible-lint action now requires absolute directory (#451)

[1.17.0] - 2024-06-11
--------------------

### New Features

- feat: PV resize support (#438)
- feat: Stratis support (#439)

### Bug Fixes

- fix: Fix 'possibly-used-before-assignment' pylint issues (#440)
- fix: Get same sector size disks for multi device LVM tests (#441)
- fix: Fix expected error message in tests_misc.yml (#446)

### Other Changes

- ci: use tox-lsr 3.3.0 which uses ansible-test 2.17 (#442)
- ci: tox-lsr 3.4.0 - fix py27 tests; move other checks to py310 (#445)
- test: lsblk can return LOG_SEC or LOG-SEC (#447)
- ci: Add supported_ansible_also to .ansible-lint (#448)
- test: lvm pool members test fix (#449)

[1.16.5] - 2024-04-22
--------------------

### Bug Fixes

- fix: Fix recreate check for formats without labelling support (#435)

[1.16.4] - 2024-04-04
--------------------

### Other Changes

- test: fix sector-based disk size calculation from ansible_devices (#433)

[1.16.3] - 2024-04-04
--------------------

### Other Changes

- ci: Bump ansible/ansible-lint from 6 to 24 (#429)
- ci: Bump mathieudutour/github-tag-action from 6.1 to 6.2 (#431)

[1.16.2] - 2024-02-13
--------------------

### Other Changes

- ci: Bump codecov/codecov-action from 3 to 4 (#422)
- ci: fix python unit test - copy pytest config to tests/unit (#423)
- test: skip lvm pool shared test if not supported (#426)

[1.16.1] - 2024-01-31
--------------------

### Other Changes

- test: disk size is ok if less than 4 percent of expected (#420)

[1.16.0] - 2024-01-27
--------------------

### New Features

- feat: Enable GFS2 support in blivet (#418)

[1.15.1] - 2024-01-16
--------------------

### Other Changes

- ci: Use supported ansible-lint action; run ansible-lint against the collection (#410)
- test: make comparison work with ansible 2.9/jinja 2.7 (#411)
- ci: Bump actions/setup-python from 4 to 5 (#412)
- ci: Bump github/codeql-action from 2 to 3 (#413)
- ci: Use supported ansible-lint action; run ansible-lint against the collection (#414)
- test: Ensure lvm pool shared test cleanup (#415)

[1.15.0] - 2023-12-12
--------------------

### New Features

- feat: Added support for creating shared LVM setups (#388)

### Other Changes

- ci: Bump actions/github-script from 6 to 7 (#405)
- refactor: get_ostree_data.sh use env shebang - remove from .sanity* (#406)

[1.14.1] - 2023-11-29
--------------------

### Other Changes

- refactor: improve support for ostree systems (#403)

[1.14.0] - 2023-11-09
--------------------

### New Features

- feat: Support for creating volumes without a FS (#400)

[1.13.0] - 2023-11-06
--------------------

### New Features

- feat: support for ostree systems (#399)

[1.12.5] - 2023-10-23
--------------------

### Bug Fixes

- fix: Do not remove swap at every run (#396)

### Other Changes

- chore: Add support for AlmaLinux 8 & 9 (#386)
- build(deps): Bump actions/checkout from 3 to 4 (#387)
- ci: ensure dependabot git commit message conforms to commitlint (#392)
- ci: use dump_packages.py callback to get packages used by role (#394)
- ci: tox-lsr version 3.1.1 (#397)

[1.12.4] - 2023-09-07
--------------------

### Other Changes

- docs: Make badges consistent, run markdownlint on all .md files (#379)

  - Consistently generate badges for GH workflows in README RHELPLAN-146921
  - Run markdownlint on all .md files
  - Add custom-woke-action if not used already
  - Rename woke action to Woke for a pretty badge
  
  Signed-off-by: Sergei Petrosian <spetrosi@redhat.com>

- ci: Remove badges from README.md prior to converting to HTML (#380)

  - Remove thematic break after badges
  - Remove badges from README.md prior to converting to HTML
  
  Signed-off-by: Sergei Petrosian <spetrosi@redhat.com>

[1.12.3] - 2023-08-17
--------------------

### Bug Fixes

- fix: use stat.pw_name, stat.gr_name instead of owner, group (#377)

### Other Changes

- ci: Add markdownlint, test_html_build, and build_docs workflows (#376)

[1.12.2] - 2023-07-19
--------------------

### Bug Fixes

- fix: RAID volume pre cleanup  (#169)
- fix: facts being gathered unnecessarily (#374)

### Other Changes

- ci: ansible-lint - ignore var-naming[no-role-prefix] (#371)
- ci: ansible-test ignores file for ansible-core 2.15 (#372)

[1.12.1] - 2023-07-08
--------------------

### Bug Fixes

- fix: Test issue when creating fs /w invalid param (#367)

### Other Changes

- ci: fix python 2.7 CI tests by manually installing python2.7 package (#366)
- test: fix undefined storage_safe_mode (#369)

[1.12.0] - 2023-06-22
--------------------

### New Features

- feat: Add support for filesystem online resize (#356)

### Other Changes

- ci: Add pull request template and run commitlint on PR title only (#363)
- ci: Rename commitlint to PR title Lint, echo PR titles from env var (#364)

[1.11.0] - 2023-06-06
--------------------

### New Features

- feat: Add support for setting stripe size for LVM RAID (#357)

### Other Changes

- test: enable FIPS testing; configurable LUKS cipher (#361)

[1.10.0] - 2023-05-30
--------------------

### New Features

- feat: User-specified mount point owner and permissions

### Bug Fixes

- fix: Allow using raid_chunk_size for RAID pools and volumes

### Other Changes

- docs: Consistent contributing.md for all roles - allow role specific contributing.md section
- docs: add Collection requirements section to README
- test: use SYSTEM_ROLES_REMOVE_CLOUD_INIT=1 with remove-cloud-init

[1.9.8] - 2023-04-13
--------------------

### Other Changes

- ansible-lint - use changed_when for conditional tasks; add line length comment (#344)

[1.9.7] - 2023-04-06
--------------------

### Other Changes

- Fix ansible-lint issues in tests (#340)
- Add README-ansible.md to refer Ansible intro page on linux-system-roles.github.io (#342)

[1.9.6] - 2023-02-01
--------------------

### New Features

- none

### Bug Fixes

- none

### Other Changes

- fix shellcheck issues (#327)
- Fix issues found by CodeQL (#329)
- restrict swap size to less than 128GB on EL7 (#331)

[1.9.5] - 2023-01-19
--------------------

### New Features

- none

### Bug Fixes

- none

### Other Changes

- ansible-lint 6.x fixes (#317)
- Improve skip tags handling in the tests_lvm_pool_members tests (#319)

[1.9.4] - 2022-12-16
--------------------

### New Features

- none

### Bug Fixes

- none

### Other Changes

- Tests - use a threshold of 2 percent in volume size check (#313)

There seems to be an issue calculating the expected size and the
actual size of the volume.  On some systems, the difference is
greater than 1% but less than 2%.  We are working on a better, more
reliable method of calculating the expected and actual sizes.  In
the meantime, make the threshold 2%.

[1.9.3] - 2022-12-06
--------------------

### New Features

- none

### Bug Fixes

- Thin pool test with large size volume fix (#310)

fixed size calculation for large size thin pools in the test
modified provision.fmf disk size to simulate larger disks in the tests

### Other Changes

- none

[1.9.2] - 2022-11-01
--------------------

### New Features

- none

### Bug Fixes

- Fixed calculation of relative thinp sizes (#299)

percent specified 'size' of thin pool volume is now properly
calculated from size of parent thinpool

- Fixed size and percentage handling for thin pools (#299)

percentage size thin volume now correctly references its parent device
for size calculation
percentage values are now accepted size for thin pool size

### Other Changes

- Add disks_needed for raid test cases (#300)

Creating raid will be failed if we don't have enough unused disks, set
disks_needed earlier.

Set disks_needed=2 for tests_swap.yml

- use block instead of end_play (#302)

Do not use `end_play` with the conditional `when` which uses variables
for the condition.  The problem is that `end_play` is executed in a
different scope where the variables are not defined, even when using
`set_fact`.  The fix is to instead use a `block` and a `when`.

- Modified lvmvdo check

VDO check was failing due to issue in 'vdostats'.
Modified vdo testing so 'lvs' is used to get data instead

[1.9.1] - 2022-07-26
--------------------

### New Features

- none

### Bug Fixes

- Update README.md with latest changes (#290)

* LVM thin provisioning support.
* Support for adding/removing disks to/from existing pools.
* Cache can now be attached to an pre-existing volume.

Fixes: #287
Fixes: #288
Fixes: #289

### Other Changes

- changelog_to_tag action - Use GITHUB_REF_NAME for main branch name

[1.9.0] - 2022-07-19
--------------------

### New Features

- Add support for attaching LVM cache to existing LVs (#273)

Fixes: #252

- Add support for managing pool members (#264)

For LVM pools this adds support for adding and removing members
(PVs) from the pool (VG).

* Do not allow removing members from existing pools in safe mode

### Bug Fixes

- loop variables are scoped local - no need to reset them (#282)

If you use
```yaml
  loop_control:
    loop_var: storage_test_pool
```
Then the variable `storage_test_pool` is scoped local to the task
and is undefined after the task.  In addition, referencing the
variable after the loop causes this warning:
```
[WARNING]: The loop variable 'storage_test_pool' is already in use. You should
set the `loop_var` value in the `loop_control` option for the task to something
else to avoid variable collisions and unexpected behavior.
```

- support ansible-core-2.13 (#278)

Looks like ansible-core-2.13 (or latest jinja3) does not support
constructs like this:
```
var: "{{ [some list] }} + {{ [other list] }}"
```
instead, the entire thing has to be evaluated in the same jinja
evaluation context:
```
var: "{{ [some list] + [other list] }}"
```
In addition - it is an Ansible antipattern to use
```yaml
- set_fact:
    var: "{{ var + item }}"
    loop: "{{ some_list }}"
```
so that was rewritten to use filters instead

### Other Changes

- ensure role works with gather_facts: false (#277)

Ensure tests work when using ANSIBLE_GATHERING=explicit

- ensure cryptsetup is available for testing (#279)

- make min_ansible_version a string in meta/main.yml (#281)

The Ansible developers say that `min_ansible_version` in meta/main.yml
must be a `string` value like `"2.9"`, not a `float` value like `2.9`.

- Skip the entire test_lvm_pool_members playbook with old blivet (#280)

Multiple bugs in blivet were fixed in order to make the feature
work and without the correct version even the most basic test to
remove a PV from a VG will fail so we should skip the entire test
with old versions of blivet.
Skip test on el7 if blivet version is too old
Add support for `is_rhel7`
Refactor EL platform and version checking code
Add a name for the `end_play` task

- Add CHANGELOG.md (#283)

[1.8.1] - 2022-06-12
--------------------

### New Features

- check for thinlv name before assigning to thinlv\_params

### Bug Fixes

- none

### Other Changes

- none

[1.8.0] - 2022-06-02
--------------------

### New Features

- LVM RAID raid0 level support
- Thin pool support

### Bug Fixes

- none

### Other Changes

- none

[1.7.3] - 2022-05-16
--------------------

### New Features

- add support for mount\_options

### Bug Fixes

- none

### Other Changes

- Use meta/collection-requirements.yml for collection dependencies
- bump tox-lsr version to 2.11.0; remove py37; add py310

[1.7.2] - 2022-04-19
--------------------

### New Features

- add xfsprogs for non-cloud-init systems
- allow role to work with gather\_facts: false
- add setup snapshot to install packages into snapshot

### Bug Fixes

- none

### Other Changes

- none

[1.7.1] - 2022-03-18
--------------------

### New Features

- Less verbosity by default

### Bug Fixes

- none

### Other Changes

- README-devel: Add information about the generated tests
- bump tox-lsr version to 2.10.1

[1.7.0] - 2022-01-10
--------------------

### New Features

- Add LVM RAID specific parameters to module\_args
- Added support for LVM RAID volumes
- Add support for creating and managing LVM cache volumes
- Nested module params checking
- Refined safe\_mode condition in create\_members

### Bug Fixes

- none

### Other Changes

- bump tox-lsr version to 2.8.3
- change recursive role symlink to individual role dir symlinks

[1.6.4] - 2021-12-01
--------------------

### New Features

- add support for storage\_udevadm\_trigger
- Add workaround for the service\_facts module for Ansible \< 2.12

### Bug Fixes

- none

### Other Changes

- remove py27 from github CI testing
- add tags to allow skipping lvm tests
- update tox-lsr version to 2.8.0

[1.6.3] - 2021-11-08
--------------------

### New Features

- support python 39, ansible-core 2.12, ansible-plugin-scan
- Add support for Rocky Linux 8

### Bug Fixes

- none

### Other Changes

- update tox-lsr version to 2.7.1
- add meta/requirements.yml; support ansible-core 2.11

[1.6.2] - 2021-10-04
--------------------

### New Features

- Replace crypttab with lineinfile
- replace json\_query with selectattr and map

### Bug Fixes

- none

### Other Changes

- Improve wording
- use apt-get install -y
- use tox-lsr version 2.5.1
- Added skip checks feature to speed up the tests

[1.6.0] - 2021-08-11
--------------------

### New Features

- Raise supported Ansible version to 2.9

### Bug Fixes

- none

### Other Changes

- none

[1.5.3] - 2021-08-07
--------------------

### New Features

- use volume1\_size; check for expected error

### Bug Fixes

- none

### Other Changes

- none

[1.5.2] - 2021-08-03
--------------------

### New Features

- none

### Bug Fixes

- none

### Other Changes

- tag tests that use NVME and SCSI

[1.5.1] - 2021-07-29
--------------------

### New Features

- none

### Bug Fixes

- omit unnecessary conditional - deadcode reported by static scanner

### Other Changes

- none

[1.5.0] - 2021-07-28
--------------------

### New Features

- percentage-based volume size \(lvm only\)

### Bug Fixes

- none

### Other Changes

- Allow a tolerance of up to 1% when verifying volume size in tests.
- skip vdo test if kernel module is not loadable
- Added support for NVME and SCSI HW test setup

[1.4.1] - 2021-07-14
--------------------

### New Features

- none

### Bug Fixes

- Fixed volume relabeling

### Other Changes

- none

[1.4.0] - 2021-06-23
--------------------

### New Features

- LVMVDO support

### Bug Fixes

- none

### Other Changes

- none

[1.3.1] - 2021-05-17
--------------------

### New Features

- Capture inherited volume type in return value.
- Look up pool by name without disk list
- Trim volume size as needed to fit in pool free space
- Be smarter in choosing expected partition name.

### Bug Fixes

- Fix issues found by linters - enable all tests on all repos - remove suppressions
- fix most ansible-test issues, suppress the rest

### Other Changes

- Remove python-26 environment from tox testing
- update to tox-lsr 2.4.0 - add support for ansible-test with docker
- CI: Add support for RHEL-9

[1.3.0] - 2021-02-14
--------------------

### New Features

- remove include\_vars, use public: true to export role vars, defaults
- Updated exception message
- add centos8

### Bug Fixes

- fix indentation in main-blivet.yml
- Fix centos6 repos; use standard centos images
- Confusing error message fix
- Non-existent pool removal fix
- Missing parameters

### Other Changes

- use tox-lsr 2.2.0
- use molecule v3, drop v2
- drop localhost from tests\_deps.yml
- remove ansible 2.7 support from molecule
- use tox for ansible-lint instead of molecule
- use new tox-lsr plugin
- use github actions instead of travis

[1.2.2] - 2020-10-28
--------------------

### New Features

- none

### Bug Fixes

- Fix yamllint warnings in tests

### Other Changes

- issue-67: Create storage\_lsr sub-directory under module\_utils and move size.py there
- lock ansible-lint version at 4.3.5; suppress role name lint warning
- sync collections related changes from template to storage role

[1.2.1] - 2020-09-24
--------------------

### New Features

- Disallow toggling encryption in safe mode

### Bug Fixes

- Make the var load test compatible with old Jinja2 \(2.7\)

### Other Changes

- Lock ansible-lint on version 4.2.0
- collections prep - use FQRN

[1.2.0] - 2020-08-23
--------------------

### New Features

- Pass -F to mke2fs for whole disks in RHEL
- TLS/crypto param and key naming consistency
- Advanced options support for raid pools
- Updated version of \#64
- Add tests for the optional encryption parameters
- Simplify device path checking
- Update supported Fedora versions
- MDRAID support for volumes
- Encrypted Pools
- Encrypted Volumes
- Do not report null\_blk devices as unused disks.
- MDRAID support for pools
- Check for duplicate pool/volume names.
- Streamline dependency gathering
- Determine too\_large\_size dynamically

### Bug Fixes

- Fix of overlooked pylint errors
- Don't try to set up mounts with invalid mount points.
- bug with current implementation of platform/version specific vars/tasks file include/import
- Resize fixes
- Avoid using ansible\_failed\_task in rescue blocks
- update the indent by two spaces
- Correctly Manage Swap Volumes

### Other Changes

- Update condition in tests\_misc.yml
- add 'disks\_needed: 3' to tests\_raid\_volume\_options.yml
- Add new test case for FS resize
- Avoid using Jinja2 template markers in assert
- workaround travis CI docker version issue
- sync with latest template including shellcheck
- Check Volume Size in Tests
- Improved RAID tests
- Add test for the include variable problem
- update to latest template
- use tox; use latest template code
- use molecule v2

[1.1.0] - 2020-01-14
--------------------

### New Features

- Make remaining class new-style \(derive from object\)
- Replace selectattr filter with json\_query filter
- Add flag to prevent implicit removal of existing device/fs.

### Bug Fixes

- Fail if there are not enough disks for testing
- Avoid missing\_required\_lib introduced only in 2.8
- Remove a forgotten `raise` found by Coverity

### Other Changes

- Fix issues found by lgtm.com
- Specify Python 2 for LGTM
- Remove empty files for unsupported OS versions

[1.0.2] - 2019-08-15
--------------------

### New Features

- none

### Bug Fixes

- none

### Other Changes

- Improve the YAML format of the example and of one test. Use the Galaxy prefix in README

[1.0.0] - 2019-08-14
--------------------

### Initial Release
