"""Pure supervisor decisions and migration boundaries, with no command execution."""
import copy
import hashlib
import itertools
import unittest

from tools.guardian_platform import PlatformError, create_plan, validate_plan
from tools.guardian_professional import required_references, result_template, validate_result
from tools.guardian_workflow import WorkflowError, _acceptance_binding, promotion_coverage


class EvidencePlanTests(unittest.TestCase):
    def test_legacy_plan_needs_revalidation_only_when_evidence_is_missing(self):
        prompt = 'Check the fixture'
        legacy = create_plan(prompt)
        self.assertFalse(any('obligation_evidence' in t for t in legacy['tasks']))
        validate_plan(legacy)
        intent = {'schema_version': 1, 'goals': ['Inspect fixture'], 'constraints': [],
                  'uncertainties': [], 'risk': 'low', 'obligations': [
                      {'id': 'latencia', 'domain': 'performance',
                       'acceptance': ['Read measurement'], 'evidence': ['medicao-p95.json']}]}
        plan = create_plan(prompt, intent_contract=intent)
        task = next(t for t in plan['tasks'] if t['agent_id'] == 'S19')
        self.assertEqual(task['obligation_evidence'], {'latencia': ['medicao-p95.json']})
        task['obligation_evidence']['latencia'][0] = 'value.txt'
        with self.assertRaisesRegex(PlatformError, 'revalidate'):
            validate_plan(plan)
        del task['obligation_evidence']
        with self.assertRaisesRegex(PlatformError, 'revalidate'):
            validate_plan(plan)
        validate_plan(create_plan(prompt, intent_contract=intent))

    def test_ambiguous_requirements_never_become_generic_proof(self):
        for label in ('A negative regression', 'check:', 'artifact:../proof', 'label:value.txt'):
            with self.subTest(label=label), self.assertRaises(ValueError):
                required_references([label])

    def test_replay_binding_depends_on_revision_stream_and_observed_check(self):
        state = {'base_commit': 'base'}
        workflow = {'seal': 'first', 'checks': [{'artifact_sha256': {'a': 'first'}}]}
        original = _acceptance_binding(state, workflow)
        self.assertNotEqual(original, _acceptance_binding({'base_commit': 'other'}, workflow))
        self.assertNotEqual(original, _acceptance_binding(state, dict(workflow, seal='other')))
        workflow['checks'][0]['artifact_sha256']['a'] = 'other'
        self.assertNotEqual(original, _acceptance_binding(state, workflow))


class CoverageTests(unittest.TestCase):
    def setUp(self):
        path = 'medicao-p95.json'
        cid = 'task-s19:0'
        digest = hashlib.sha256(b'fixture').hexdigest()
        ids = ['REQUEST-1', 'latencia']
        self.task = {'id': 'task-s19', 'agent_id': 'S19', 'agent_type': 'guardian_performance_capacity',
                     'obligations': ids, 'obligation_evidence': {'latencia': [path, 'check:' + cid]}}
        self.result = result_template('S19', task_id='task-s19', obligation_ids=ids)
        self.result['artifacts'] = [{'path': path, 'sha256': digest}]
        self.result['not_verified'] = []
        self.result['checks'] = [{'id': cid, 'status': 'passed', 'argv': ['fixture'], 'cwd': '.',
                                  'exit_code': 0, 'evidence': ['artifact:' + path]}]
        for row in self.result['obligations']:
            row.update(status='produced', evidence=['artifact:' + path, 'check:' + cid])
        self.result['handoff'].update(to='A00', artifacts=[path], status='pending_consumer_acceptance')
        self.observed = {cid: {'exit_code': 0, 'artifact_sha256': {path: digest}}}
        self.entries = [{'task_id': 'task-s19', 'obligations': [oid], 'checks': [cid]} for oid in ids]

    def missing(self, reviewer='A00'):
        return promotion_coverage(self.task, self.result, self.observed, self.entries, reviewer)

    def test_supporting_owner_must_still_supply_local_evidence(self):
        def validate():
            validate_result(self.result, 'S19', task_id='task-s19',
                            obligation_ids=self.task['obligations'], obligation_evidence={'latencia': []})
        validate()
        self.result['obligations'][1]['evidence'] = []
        with self.assertRaisesRegex(ValueError, 'consistent evidence'):
            validate()

    def test_explicit_partial_production_is_valid_but_not_promotable(self):
        self.result['obligations'][1].update(status='not_verified', evidence=[])
        self.result['not_verified'] = [{'scope': 'latencia', 'reason': 'No measurement'}]
        self.result['handoff']['obligations'] = ['REQUEST-1']
        self.entries.pop()
        validate_result(self.result, 'S19', task_id='task-s19', obligation_ids=self.task['obligations'],
                        obligation_evidence=self.task['obligation_evidence'])
        self.assertEqual(self.missing(), ['latencia'])

    def test_full_and_split_acceptances_are_equivalent_and_inputs_unchanged(self):
        before = {key: copy.deepcopy(getattr(self, key)) for key in ('task', 'result', 'observed', 'entries')}
        self.assertEqual(self.missing(), [])
        for key in before:
            self.assertEqual(getattr(self, key), before[key])
        self.entries = [dict(self.entries[0], obligations=self.task['obligations'])]
        self.assertEqual(self.missing(), [])

    def test_legacy_complete_handoffs_retain_original_decisions(self):
        del self.task['obligation_evidence']
        for first, second, pending in itertools.product((False, True), repeat=3):
            self.result['obligations'][0]['status'] = 'produced' if first else 'blocked'
            self.result['obligations'][1]['status'] = 'produced' if second else 'not_verified'
            self.result['handoff']['status'] = 'pending_consumer_acceptance' if pending else 'blocked'
            self.assertEqual(not self.missing(), first and second and pending)

    def test_mismatched_or_missing_observations_rejected(self):
        receipt = self.observed['task-s19:0']
        for mutation in ({'artifact_sha256': {}}, {'artifact_sha256': {'medicao-p95.json': 'other'}},
                         {'exit_code': 1}):
            with self.subTest(mutation=mutation), self.assertRaises(WorkflowError):
                self.observed['task-s19:0'] = dict(receipt, **mutation)
                self.missing()
        self.observed.clear()
        with self.assertRaises(WorkflowError):
            self.missing()

    def test_unrelated_check_cannot_supply_observation(self):
        self.result['checks'][0]['evidence'] = ['artifact:value.txt']
        with self.assertRaisesRegex(WorkflowError, 'latencia'):
            self.missing()

    def test_missing_required_check_reference_rejected(self):
        self.result['obligations'][1]['evidence'].remove('check:task-s19:0')
        with self.assertRaisesRegex(WorkflowError, 'latencia'):
            self.missing()

    def test_missing_artifact_in_handoff_rejected(self):
        self.result['handoff']['artifacts'] = []
        with self.assertRaisesRegex(WorkflowError, 'latencia'):
            self.missing()

    def test_wrong_consumer_wrong_task_and_duplicate_acceptance_rejected(self):
        for reviewer in ('other', 'S19'):
            with self.assertRaises(WorkflowError):
                self.missing(reviewer)
        self.entries.append(self.entries[0])
        with self.assertRaises(WorkflowError):
            self.missing()
        self.entries.pop()
        self.entries[0]['task_id'] = 'task-s08'
        with self.assertRaises(WorkflowError):
            self.missing()
