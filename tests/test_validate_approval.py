import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / 'config' / 'opencode-skills'
          / 'auto-abap-delivery' / 'scripts' / 'validate_approval.py')

BASE = {
    'task_id': 'T1',
    'spec_revision': 'R001',
    'spec_sha256': 'a' * 64,
    'target': {'sid': 'DS4', 'development_client': '100', 'runtime_client': '100',
               'package': 'ZTEST', 'language_version': 'Standard'},
    'identity': {'principal': 'pongg', 'tool_permission_enforcement': 'verified'},
    'mode': 'attended',
    'qualified': False,
    'objects': {'create': ['ZCL_A'], 'change': [], 'prohibited': ['ZSTANDARD']},
    'team': {'topology': 'T0', 'sap_writers': 1, 'read_only_specialists': 0},
    'budgets': {'repair_hypotheses_per_signature': 3, 'token_limit': None,
                'time_limit_minutes': None},
    'stop_conditions': ['wrong_client'],
    'terminal_target': 'READY_FOR_MANUAL_TEST',
    'approval': 'AWAITING_APPROVE_AND_START',
}

RUN_STATE = {
    'spec_revision': 'R001',
    'spec_sha256': 'a' * 64,
    'target': {'system': 'DS4', 'client': '100'},
    'interaction_policy': {'execution_mode': 'attended'},
}


def run(pkg, run_state=None):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'approval-package.json'
        path.write_text(json.dumps(pkg), encoding='utf-8')
        args = [sys.executable, str(SCRIPT), str(path)]
        if run_state is not None:
            state_path = Path(tmp) / 'run-state.json'
            state_path.write_text(json.dumps(run_state), encoding='utf-8')
            args += ['--run-state', str(state_path)]
        result = subprocess.run(args, capture_output=True, text=True)
        return result.returncode, json.loads(result.stdout)


class ValidateApprovalTest(unittest.TestCase):
    def test_valid_attended(self):
        code, out = run(BASE)
        self.assertEqual(code, 0, out)
        self.assertTrue(out['valid'])

    def test_valid_unattended_qualified(self):
        pkg = dict(BASE, mode='unattended', qualified=True)
        code, out = run(pkg)
        self.assertEqual(code, 0, out)

    def test_missing_field(self):
        pkg = dict(BASE)
        del pkg['budgets']
        code, out = run(pkg)
        self.assertEqual(code, 1)
        self.assertIn('missing field budgets', out['errors'])

    def test_bad_spec_hash(self):
        code, out = run(dict(BASE, spec_sha256='not-a-hash'))
        self.assertEqual(code, 1)

    def test_unattended_requires_qualification(self):
        code, out = run(dict(BASE, mode='unattended', qualified=False))
        self.assertEqual(code, 1)

    def test_unattended_requires_enforcement(self):
        pkg = dict(BASE, mode='unattended', qualified=True,
                   identity={'principal': 'pongg', 'tool_permission_enforcement': 'unverified'})
        code, out = run(pkg)
        self.assertEqual(code, 1)

    def test_two_writers_rejected(self):
        pkg = dict(BASE, team={'topology': 'T1', 'sap_writers': 2, 'read_only_specialists': 1})
        code, out = run(pkg)
        self.assertEqual(code, 1)

    def test_prohibited_overlap_rejected(self):
        pkg = dict(BASE, objects={'create': ['ZSTANDARD'], 'change': [], 'prohibited': ['ZSTANDARD']})
        code, out = run(pkg)
        self.assertEqual(code, 1)

    def test_unknown_terminal_rejected(self):
        code, out = run(dict(BASE, terminal_target='DONE'))
        self.assertEqual(code, 1)

    def test_verification_contract_hash(self):
        code, out = run(dict(BASE, verification_contract_sha256='b' * 64))
        self.assertEqual(code, 0, out)

    def test_bad_verification_contract_hash(self):
        code, out = run(dict(BASE, verification_contract_sha256='nope'))
        self.assertEqual(code, 1)

    def test_run_state_match(self):
        code, out = run(BASE, RUN_STATE)
        self.assertEqual(code, 0, out)

    def test_run_state_target_mismatch(self):
        state = dict(RUN_STATE, target={'system': 'SUS', 'client': '100'})
        code, out = run(BASE, state)
        self.assertEqual(code, 1)

    def test_run_state_hash_mismatch(self):
        state = dict(RUN_STATE, spec_sha256='b' * 64)
        code, out = run(BASE, state)
        self.assertEqual(code, 1)

    def test_optional_capability_fields(self):
        pkg = dict(BASE, capability_snapshot_sha256='c' * 64,
                   allowed_tools=['ai-dev-ds4-100.sap_read'])
        code, out = run(pkg)
        self.assertEqual(code, 0, out)

    def test_bad_capability_snapshot_hash(self):
        code, out = run(dict(BASE, capability_snapshot_sha256='nope'))
        self.assertEqual(code, 1)

    def test_bad_allowed_tools(self):
        code, out = run(dict(BASE, allowed_tools='sap_read'))
        self.assertEqual(code, 1)

    def test_blank_allowed_tool(self):
        code, out = run(dict(BASE, allowed_tools=['']))
        self.assertEqual(code, 1)


if __name__ == '__main__':
    unittest.main()
