import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'memory_check.py'

REQUIRED_TEXT = {
    'README.md': '# Memory\n',
    'user-profile.md': '# Profile\n',
    'corrections.md': ('| date | ai_did | correct_behavior | root_cause | fix_level | evidence | status |\n'
                       '|---|---|---|---|---|---|---|\n'),
    'skill-candidates.md': ('| candidate | trigger | evidence | target_level | status |\n'
                            '|---|---|---|---|---|\n'),
    'agent-registry.md': '# Agents\n',
    'tool-map.md': '# Tools\n',
    'expertise.md': '# Expertise\n',
    'knowledge/README.md': '# Knowledge\n',
}


def entry(status_line=''):
    return ('## A rule\n\n'
            '- **Rule:** do the thing\n'
            '- **Why:** because\n'
            '- **Break it, and:** it fails\n'
            '- **Seen:** 1 · **Confidence:** medium · **Last confirmed:** 2026-12-25\n'
            f'- **Evidence:** a test result\n{status_line}')


def check(entry_text):
    with tempfile.TemporaryDirectory() as tmp:
        mem = Path(tmp) / 'memory'
        (mem / 'knowledge').mkdir(parents=True)
        for name, text in REQUIRED_TEXT.items():
            (mem / name).write_text(text, encoding='utf-8')
        (mem / 'knowledge' / 'sap-abap.md').write_text(
            '# ABAP\n\n' + entry_text, encoding='utf-8')
        env = dict(os.environ, ABAP_WORKSPACE=tmp)
        result = subprocess.run([sys.executable, str(SCRIPT), '--brief'],
                                capture_output=True, text=True, env=env)
        return result.returncode, result.stdout


class MemoryLifecycleTest(unittest.TestCase):
    def test_valid_entry_without_status(self):
        code, out = check(entry())
        self.assertEqual(code, 0, out)
        self.assertNotIn('revalidation_required', out)

    def test_revalidation_required_is_a_warning(self):
        code, out = check(entry('- **Status:** revalidation_required\n'))
        self.assertEqual(code, 0, out)
        self.assertIn('revalidation_required', out)
        self.assertIn('issues 0, warnings 1', out)

    def test_superseded_is_valid(self):
        code, out = check(entry('- **Status:** superseded · **Superseded by:** New rule\n'))
        self.assertEqual(code, 0, out)

    def test_invalid_status_is_an_issue(self):
        code, out = check(entry('- **Status:** obsolete\n'))
        self.assertEqual(code, 1, out)
        self.assertIn('has status', out)


if __name__ == '__main__':
    unittest.main()
