"""Sequential scheduler invariants. No CLI calls or filesystem state required."""
import copy
import unittest
from tools.guardian_executor import ExecutionError, next_action


class ExecutionDecisions(unittest.TestCase):
    def test_recovery_precedes_budget_and_dependency_checks(self):
        cases = [
            ('completed', True, 0, 'failed', 'skip'),
            ('produced', True, 1, 'produced', 'skip'),
            ('verified', True, 1, 'produced', 'skip'),
            ('running', False, 0, 'failed', 'interrupt'),
            ('failed', False, 0, 'completed', 'stop'),
            ('interrupted', False, 1, 'completed', 'stop'),
            ('pending', False, 0, 'completed', 'pause'),
            ('pending', False, 1, 'pending', 'wait'),
            ('blocked', False, 1, 'produced', 'run'),
            ('pending', False, 1, 'verified', 'run'),
        ]
        for state, checked, remaining, upstream, expected in cases:
            with self.subTest(state=state,remaining=remaining):
                task=dict(state=state,scope_checked=checked,depends_on=['dependency'])
                tasks={'dependency':{'state':upstream}}
                before=copy.deepcopy((task,tasks))
                self.assertEqual(next_action(task,tasks,remaining),expected)
                self.assertEqual((task,tasks),before)

    def test_legacy_completion_cannot_skip_scope_evidence(self):
        with self.assertRaises(ExecutionError):
            next_action({'state':'completed'}, {}, 0)
