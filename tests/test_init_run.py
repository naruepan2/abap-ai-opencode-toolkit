import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INIT = (ROOT / 'config' / 'opencode-skills' / 'auto-abap-delivery' / 'scripts'
        / 'init_run.py')
VALIDATE = INIT.with_name('validate_run.py')


def init_run(base, *extra):
    args = [sys.executable, str(INIT), '--base', str(base), '--run-id', 'RUN-1',
            '--task-id', 'T1', '--system', 'DS4', '--client', '100',
            '--spec-revision', 'R001', '--write-mode', 'direct', *extra]
    return subprocess.run(args, capture_output=True, text=True)


class InitRunTest(unittest.TestCase):
    def test_unqualified_attended_defaults_to_guided(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = init_run(tmp)
            self.assertEqual(result.returncode, 0, result.stderr)
            state = json.loads(
                (Path(tmp) / 'RUN-1' / 'run-state.json').read_text(encoding='utf-8'))
            self.assertEqual(state['interaction_policy']['execution_mode'], 'attended')
            self.assertEqual(state['interaction_policy']['review_level'], 'guided')
            check = subprocess.run([sys.executable, str(VALIDATE),
                                    str(Path(tmp) / 'RUN-1')],
                                   capture_output=True, text=True)
            self.assertEqual(check.returncode, 0, check.stdout)

    def test_standard_remains_opt_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = init_run(tmp, '--review-level', 'standard')
            self.assertEqual(result.returncode, 0, result.stderr)
            state = json.loads(
                (Path(tmp) / 'RUN-1' / 'run-state.json').read_text(encoding='utf-8'))
            self.assertEqual(state['interaction_policy']['review_level'], 'standard')

    def test_unattended_still_requires_not_applicable(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = init_run(tmp, '--execution-mode', 'unattended')
            self.assertNotEqual(result.returncode, 0)


if __name__ == '__main__':
    unittest.main()
