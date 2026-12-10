# SPDX-License-Identifier: MIT
# Assisted by OpenCode using models GPT-6.1 Sol, GPT-6.2 Astra
"""The actual role expressions must preserve pre-existing service masks."""
import os
import unittest

import jinja2
import yaml
from ansible.plugins.test.core import TestModule as AnsibleTestModule


class TestCryptsetupServices(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
        with open(os.path.join(root, 'tasks', 'main-blivet.yml')) as stream:
            tasks = yaml.safe_load(stream)
        cls.block = next(task for task in tasks if task['name'] == 'Manage storage devices and check for errors')
        cls.env = jinja2.Environment(undefined=jinja2.StrictUndefined)
        cls.env.tests.update(AnsibleTestModule().tests())

    def services(self, facts, check_mode=False):
        expression = self.block['vars']['storage_cryptsetup_services'].strip()[2:-2]
        return self.env.compile_expression(expression)(ansible_facts=facts, ansible_check_mode=check_mode)

    def test_absent_facts(self):
        self.assertEqual(self.services({}), [])

    def test_only_unmasked_cryptsetup_services_are_selected(self):
        rows = [dict(name='systemd-cryptsetup@' + status + '.service', status=status)
                for status in ('generated', 'enabled', 'masked', 'masked-runtime', 'not-found', 'failed')]
        rows += [dict(name='unrelated.service', status='enabled'), {}, dict(name='missing-status.service')]
        selected = self.services(dict(services=dict(enumerate(rows))))
        self.assertEqual(selected, ['systemd-cryptsetup@generated.service', 'systemd-cryptsetup@enabled.service'])

    def test_cached_facts_do_not_skip_refresh(self):
        task = self.block['block'][0]
        evaluate = self.env.compile_expression(' and '.join('(' + condition + ')' for condition in task['when']))
        self.assertTrue(evaluate(ansible_check_mode=False, storage_skip_checks=[]))
        self.assertFalse(evaluate(ansible_check_mode=False, storage_skip_checks=['cryptsetup_services']))
        self.assertFalse(evaluate(ansible_check_mode=True, storage_skip_checks=[]))

    def test_check_mode_never_masks_units_even_with_existing_facts(self):
        facts = dict(services={'unit': dict(name='systemd-cryptsetup@unrelated.service', status='generated')})
        self.assertEqual(self.services(facts, check_mode=True), [])
        mask = self.block['block'][1]
        unmask = self.block['always'][0]
        for task in (mask, unmask):
            self.assertNotIn('check_mode', task)
            self.assertEqual(task['loop'], '{{ storage_cryptsetup_services }}')
