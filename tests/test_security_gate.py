"""Release scans fail closed: a failed or unavailable scan cannot permit shipping."""
import contextlib
import io
import subprocess
import sys
import unittest
from unittest import mock

from scripts import security_gate


class SecurityGate(unittest.TestCase):
    def call(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return security_gate.require_release_scan('repo', 'a' * 40)

    def test_only_a_successful_receipt_permits_shipping(self):
        with mock.patch.object(security_gate.shutil, 'which', return_value='/official/client'), \
             mock.patch.object(security_gate.subprocess, 'run') as run:
            for code, receipt in [(0, '{"gate_passed":false}'), (10, '{"gate_passed":true}'),
                                  (0, '{}'), (0, '{"gate_passed":1}'), (0, '[]'),
                                  (0, 'null'), (0, 'not JSON')]:
                with self.subTest(code=code, receipt=receipt):
                    run.return_value = subprocess.CompletedProcess([], code, stdout=receipt)
                    with self.assertRaises(RuntimeError):
                        self.call()
            run.return_value = subprocess.CompletedProcess([], 0, stdout='{"gate_passed":true}')
            self.assertIs(self.call()['gate_passed'], True)
            command = run.call_args.args[0]
            self.assertIn('--fail-on-sast-scan', command)
            self.assertIn('--fail-on-secrets-scan', command)
            self.assertIn('--fail-on-iac-scan', command)
            self.assertNotIn('--no-fail-on-dependency-scan', command)
            self.assertEqual(command[command.index('--minimum-severity-level') + 1], 'HIGH')

    def test_a_refusal_says_what_was_found_and_still_blocks(self):
        receipt = ('{"gate_passed":false,"issue_breakdown":{"sast":{"critical":1,"high":0,"medium":1,"low":1},'
                   '"sca":{"critical":0,"high":0,"medium":1,"low":0},"iac":{"critical":0,"high":0,"medium":0,"low":0}}}')
        with mock.patch.object(security_gate.shutil, 'which', return_value='/official/client'), \
             mock.patch.object(security_gate.subprocess, 'run') as run:
            run.return_value = subprocess.CompletedProcess([], 10, stdout=receipt, stderr='')
            with self.assertRaises(RuntimeError) as refused:
                self.call()
            said = str(refused.exception)
            self.assertIn('did not pass', said)
            self.assertIn('sast: 1 critical, 1 medium, 1 low', said)
            self.assertIn('sca: 1 medium', said)
            self.assertNotIn('iac', said)
            self.assertIn('release gate on commit aaaaaaa', said)
            # An odd breakdown is never a pass and never a crash.
            for odd in ['"issue_breakdown":[]', '"issue_breakdown":{"sast":null}', '"issue_breakdown":{"sast":{"high":"2"}}']:
                with self.subTest(odd=odd):
                    run.return_value = subprocess.CompletedProcess([], 10, stdout='{"gate_passed":false,' + odd + '}')
                    with self.assertRaises(RuntimeError):
                        self.call()
            # The client's own error is shown when there is no receipt.
            run.return_value = subprocess.CompletedProcess([], 1, stdout='', stderr='error: 401 Unauthorized: key revoked')
            with self.assertRaises(RuntimeError) as refused:
                self.call()
            self.assertIn('401 Unauthorized', str(refused.exception))

    def test_a_refused_cut_exits_non_zero(self):
        script = ('import sys; sys.path.insert(0, "scripts"); from unittest import mock; import subprocess, security_gate\n'
                  'run = subprocess.CompletedProcess([], 10, stdout=\'{"gate_passed":false,"issue_breakdown":{"sast":{"critical":1}}}\')\n'
                  'with mock.patch.object(security_gate.shutil, "which", return_value="/c"), '
                  'mock.patch.object(security_gate.subprocess, "run", return_value=run):\n'
                  '    try:\n'
                  '        security_gate.require_release_scan("repo", "a" * 40)\n'
                  '    except RuntimeError as error:\n'
                  '        raise SystemExit(f"Not released: {error}")\n')
        root = security_gate.__file__.rsplit('/scripts/', 1)[0]
        done = subprocess.run([sys.executable, '-c', script], cwd=root, capture_output=True, text=True, timeout=60)
        self.assertNotEqual(done.returncode, 0)
        self.assertIn('Not released', done.stderr)
        self.assertIn('sast: 1 critical', done.stderr)

    def test_missing_client_never_starts_a_scan(self):
        with mock.patch.object(security_gate.shutil, 'which', return_value=None), \
             mock.patch.object(security_gate.subprocess, 'run') as run:
            with self.assertRaises(RuntimeError):
                self.call()
            run.assert_not_called()

    def test_timeout_and_execution_failure_block_shipping(self):
        with mock.patch.object(security_gate.shutil, 'which', return_value='/official/client'), \
             mock.patch.object(security_gate.subprocess, 'run') as run:
            for error in [subprocess.TimeoutExpired('scan', 1800), OSError('unavailable')]:
                with self.subTest(error=error):
                    run.side_effect = error
                    with self.assertRaises(RuntimeError):
                        self.call()


if __name__ == '__main__':
    unittest.main()
