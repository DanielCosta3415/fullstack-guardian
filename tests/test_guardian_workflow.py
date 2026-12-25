"""Real local supervisor checks/integration; mock only model CLI, no quota/network."""
import json
import hashlib
import os
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from tools.guardian_executor import initialize, execute, status, _read_retry_delay
from tools.guardian_platform import create_plan
from tools.guardian_policy import Grant, authorize_action
from tools.guardian_trace import init, append, verify as trace_verify, expire, privacy_acl, TraceError
from tools.guardian_workflow import check, review, verify, inspect, WorkflowError, _run
from tools.guardian_integrate import integrate, IntegrationError
from tools.guardian_professional import result_template


def git(root,*args):
    subprocess.run(['git','-C',str(root),*args],capture_output=True,check=True,timeout=20)


class SupervisorFixture(unittest.TestCase):
    intent = None

    def prepare(self, *, omit_artifact=False, partial_handoff=False, fail_check=False):
        tmp=tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve(); self.repo=self.root/'repo'; self.home=self.root/'state'
        self.repo.mkdir(); git(self.repo,'init','-q')
        (self.repo/'value.txt').write_text('before\n'); git(self.repo,'add','.')
        git(self.repo,'-c','user.name=Test','-c','user.email=test@example.invalid','commit','-q','-m','base')
        self.plan=create_plan('Corrigir service ASP.NET Core do backend', intent_contract=self.intent)
        for task in self.plan['tasks']:
            task['contract'].update(operation='write',allowed_paths=['value.txt'],checks=[[sys.executable,'-B','-c',"from pathlib import Path; assert Path('value.txt').read_text() == 'after\\n'"]],idempotent=False)
            if task.get('obligation_evidence'):
                task['contract']['allowed_paths'].append('medicao-p95.json')
                task['contract']['checks'][0][-1] += "; import json; assert json.loads(Path('medicao-p95.json').read_text()) == {'fixture': True}"
            if fail_check:
                task['contract']['checks'][0][-1] += "; print('fixture failure'); raise SystemExit(1)"
        initialize(self.plan,self.repo,self.home,briefs={t['id']:'Perform only the bounded explicit local fixture change and retain evidence.' for t in self.plan['tasks']})
        def fake(codex,slot,prompt,timeout,logs,mode):
            (slot/'value.txt').write_text('after\n')
            task=next(t for t in self.plan['tasks'] if 'Task ID: '+t['id']+'.' in prompt)
            result=result_template(task['agent_id'],task_id=task['id'],obligation_ids=task['obligations'])
            result['artifacts']=[{'path':'value.txt','sha256':hashlib.sha256((slot/'value.txt').read_bytes()).hexdigest()}]
            result['checks']=[{'id':task['id']+':'+str(i),'argv':argv,'cwd':getattr(self,'model_cwd','.'),'exit_code':0,
                              'status':'passed','evidence':['artifact:value.txt']} for i,argv in enumerate(task['contract']['checks'])]
            for item in result['obligations']:item.update(status='produced',evidence=['artifact:value.txt'])
            result['not_verified']=[]
            result['handoff'].update(status='pending_consumer_acceptance',artifacts=['value.txt'])
            if task.get('obligation_evidence'):
                self.assertIn('medicao-p95.json', prompt)
                path = slot/'medicao-p95.json'
                path.write_text('{"fixture": true}')
                result['handoff']['to'] = 'A00'
                if not omit_artifact:
                    result['artifacts'].append({'path':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
                    result['checks'][0]['evidence'].append('artifact:' + path.name)
                    result['handoff']['artifacts'].append(path.name)
                    next(o for o in result['obligations'] if o['id']=='latencia')['evidence'] = ['artifact:' + path.name]
                if partial_handoff:
                    result['handoff']['obligations'] = ['REQUEST-1']
            logs.parent.mkdir(parents=True,exist_ok=True)
            events=[{'type':'item.completed','item':{'type':'agent_message','text':json.dumps(result)}},{'type':'turn.completed'}]
            logs.write_text(''.join(json.dumps(e)+'\n' for e in events));return 0,True,None
        self.fake_model=fake
        with patch('tools.guardian_executor._process',side_effect=fake):
            execute(self.home,apply=True,codex_binary=sys.executable,authorize_writes=True)
        self.grant=Grant(str(self.repo),frozenset({'local_check','review'}),(str(self.home),),time.time()+120,'human_session')
        self.checks={t['id']:t['contract']['checks'] for t in self.plan['tasks']}

    def checked(self):
        return check(self.home,approved_checks=self.checks,grant=self.grant)

    def reviewed(self):
        self.checked(); evidence=self.home/'independent-review.txt'; evidence.write_text('Reviewer inspected fixture diff and trusted check output; accepts this bounded change.')
        return review(self.home,reviewer='reviewer',producer='implementer',evidence=evidence,grant=self.grant)


class BlockedWorkflowTests(SupervisorFixture):
    def test_failed_command_is_inspectable_without_promoting_or_ignoring_drift(self):
        self.prepare(fail_check=True)
        with self.assertRaisesRegex(WorkflowError, 'exit code 1') as failure:
            self.checked()
        blocked = inspect(self.home)
        self.assertEqual(blocked['state'], 'blocked')
        self.assertEqual(blocked['blocked_reason'], str(failure.exception))
        self.assertEqual([c['exit_code'] for c in blocked['checks']], [1])
        self.assertEqual(status(self.home)['supervisor_acceptance'], 'blocked')
        log = self.home / blocked['checks'][0]['log']
        self.assertEqual(log.read_text().strip(), 'fixture failure')
        with self.assertRaises(WorkflowError):
            review(self.home, reviewer='other', producer='author', evidence=log, grant=self.grant)
        with self.assertRaises(WorkflowError):
            verify(self.home)
        with self.assertRaises(IntegrationError):
            integrate(self.home)
        log.write_text('changed')
        with self.assertRaisesRegex(WorkflowError, 'changed/missing'):
            inspect(self.home)


class ScopedWorkflowTests(SupervisorFixture):
    intent = {'schema_version': 1, 'goals': ['Check latency fixture'], 'risk': 'low',
              'constraints': [], 'uncertainties': [], 'obligations': [
                  {'id': 'latencia', 'domain': 'performance', 'acceptance': ['Inspect the fixture'],
                   'evidence': ['medicao-p95.json']}]}

    def accept(self, *, partial=False, **fixture):
        self.prepare(**fixture)
        record = self.checked()
        task = next(t for t in self.plan['tasks'] if t.get('obligation_evidence'))
        ident = task['id']
        observation = next(c for c in record['checks'] if c['task_id'] == ident)
        digest = hashlib.sha256((self.home/'worktree'/'medicao-p95.json').read_bytes()).hexdigest()
        self.assertEqual(observation['artifact_sha256'], {'medicao-p95.json': digest})
        entries = [{'task_id': ident, 'obligations': [oid], 'checks': [ident + ':0']}
                   for oid in task['obligations'] if not partial or oid == 'REQUEST-1']
        path = self.home/'acceptance.json'
        def submit():
            return review(self.home, reviewer='A00', producer='author', evidence=path, grant=self.grant)
        path.write_text('looks good')
        with self.assertRaisesRegex(WorkflowError, 'JSON acceptance'):
            submit()
        path.write_text(json.dumps({'binding': '0' * 64, 'acceptances': entries}))
        with self.assertRaisesRegex(WorkflowError, 'revision'):
            submit()
        path.write_text(json.dumps({'binding': record['acceptance_binding'], 'acceptances': entries}))
        if partial:
            with self.assertRaisesRegex(WorkflowError, 'Incomplete'):
                submit()
            self.assertEqual(inspect(self.home)['state'], 'checked')
            entries.append({'task_id': ident, 'obligations': ['latencia'], 'checks': [ident + ':0']})
            path.write_text(json.dumps({'binding': record['acceptance_binding'], 'acceptances': entries}))
        if partial:
            invalid = [dict(e, checks=[ident + ':9']) for e in entries]
            path.write_text(json.dumps({'binding': record['acceptance_binding'], 'acceptances': invalid}))
            with self.assertRaisesRegex(WorkflowError, 'handoff coverage'):
                submit()
            self.assertEqual(inspect(self.home)['state'], 'checked')
            path.write_text(json.dumps({'binding': record['acceptance_binding'], 'acceptances': entries}))
        self.assertEqual(submit()['state'], 'reviewed')

    def test_complete_union_bound_to_actual_artifact_and_run(self):
        self.accept()
        self.assertEqual(verify(self.home)['state'], 'verified')
        self.assertEqual(inspect(self.home)['state'], 'verified')
        (self.home/'worktree'/'medicao-p95.json').write_text('{}')
        with self.assertRaisesRegex(WorkflowError, 'Artifact changed'):
            inspect(self.home)

    def test_partial_consumer_acceptance_is_insufficient(self):
        self.accept(partial=True)
        self.assertEqual(verify(self.home)['state'], 'verified')

    def test_partial_producer_handoff_is_insufficient(self):
        with self.assertRaisesRegex(WorkflowError, 'handoff coverage'):
            self.accept(partial_handoff=True)
        self.assertEqual(inspect(self.home)['state'], 'checked')
        with self.assertRaises(WorkflowError):
            verify(self.home)

    def test_value_txt_cannot_cover_latency_even_if_required_file_exists(self):
        with self.assertRaisesRegex(WorkflowError, 'Missing valid professional result'):
            self.accept(omit_artifact=True)
        self.assertEqual(inspect(self.home)['state'], 'checked')
        with self.assertRaises(WorkflowError):
            verify(self.home)


class WorkflowTests(SupervisorFixture):
    def setUp(self):
        self.prepare()

    def test_real_checks_review_verify_and_exact_patch_integration(self):
        self.assertEqual(self.reviewed()['state'],'reviewed')
        self.assertEqual(verify(self.home)['state'],'verified')
        self.assertEqual(status(self.home)['supervisor_acceptance'],'verified')
        report=integrate(self.home)
        result=integrate(self.home,apply=True,confirm_sha256=report['patch_sha256'])
        self.assertTrue(result['applied']); self.assertEqual(inspect(self.home)['state'],'integrated')
        self.assertEqual((self.repo/'value.txt').read_text(),'after\n')
        self.assertFalse(inspect(self.home)['review']['identity_authenticated'])

    def test_missing_professional_output_cannot_be_verified(self):
        self.reviewed()
        ident=self.plan['tasks'][0]['id']
        (self.home/'results'/(ident+'.professional.json')).unlink()
        with self.assertRaisesRegex(WorkflowError,'Missing valid professional'):
            verify(self.home)

    def test_mode_drift_after_verify_invalidates_workflow_and_integration(self):
        from tools.guardian_runtime import inventory
        self.reviewed(); verify(self.home)
        original_report=integrate(self.home)
        slot=self.home/'worktree'; original_content=inventory(slot)
        git(slot,'config','core.filemode','false')
        git(slot,'update-index','--chmod=+x','value.txt')
        self.assertEqual(original_content,inventory(slot))
        with self.assertRaisesRegex(WorkflowError,'Artifact changed'):
            inspect(self.home)
        with self.assertRaisesRegex(WorkflowError,'Artifact changed'):
            integrate(self.home)
        with self.assertRaises(WorkflowError):
            integrate(self.home,apply=True,confirm_sha256=original_report['patch_sha256'])
        self.assertEqual((self.repo/'value.txt').read_text(),'before\n')

    def test_wrong_patch_confirmation_rejected_for_untouched_verified_artifact(self):
        self.reviewed(); verify(self.home)
        with self.assertRaisesRegex(IntegrationError,'confirmation'):
            integrate(self.home,apply=True,confirm_sha256='0'*64)
        self.assertEqual(inspect(self.home)['state'],'verified')

    def test_legacy_content_only_artifact_seal_cannot_be_upgraded_silently(self):
        from tools.guardian_runtime import inventory
        from tools.guardian_executor import _plan_hash, atomic_json
        path=self.home/'state.json'; state=json.loads(path.read_text())
        last=max(state['tasks'].values(),key=lambda item:item['started_at_ns'])
        last['artifact_sha256']=_plan_hash(inventory(self.home/'worktree'))
        last.pop('artifact_schema_version',None)
        atomic_json(path,state)
        with self.assertRaisesRegex(WorkflowError,'Artifact changed after production'):
            self.checked()
        with self.assertRaisesRegex(IntegrationError,'Worktree changed after'):
            integrate(self.home,mode='manual')
        self.assertFalse((self.home/'workflow.json').exists())

    @unittest.skipIf(os.name == 'nt', 'POSIX executable filesystem mode required')
    def test_posix_filesystem_mode_drift_invalidates_verified_workflow(self):
        self.reviewed(); verify(self.home)
        slot=self.home/'worktree'
        git(slot,'config','core.filemode','false')
        (slot/'value.txt').chmod(0o755)
        with self.assertRaisesRegex(WorkflowError,'Artifact changed'):
            inspect(self.home)
        with self.assertRaises(WorkflowError):
            integrate(self.home)

    def test_mode_drift_during_supervisor_check_blocks_workflow(self):
        def mutate(argv,cwd,log,timeout,max_bytes):
            log.parent.mkdir(parents=True,exist_ok=True); log.write_text('mock check')
            git(cwd,'config','core.filemode','false')
            git(cwd,'update-index','--chmod=+x','value.txt')
            return 0
        with patch('tools.guardian_workflow._run',side_effect=mutate),self.assertRaisesRegex(WorkflowError,'changed checkout'):
            self.checked()
        self.assertEqual(json.loads((self.home/'workflow.json').read_text())['state'],'blocked')

    def test_tampered_professional_artifact_hash_cannot_be_verified(self):
        self.reviewed();ident=self.plan['tasks'][0]['id'];path=self.home/'results'/(ident+'.professional.json')
        output=json.loads(path.read_text());output['artifacts'][0]['sha256']='0'*64;path.write_text(json.dumps(output))
        with self.assertRaisesRegex(WorkflowError,'differs'):
            verify(self.home)

    def test_relative_check_in_another_directory_is_not_corroborated(self):
        self.home=self.root/'second-run';self.model_cwd='another-directory'
        initialize(self.plan,self.repo,self.home,briefs={t['id']:'Perform only the bounded explicit local fixture change and retain evidence.' for t in self.plan['tasks']})
        with patch('tools.guardian_executor._process',side_effect=self.fake_model):
            execute(self.home,apply=True,codex_binary=sys.executable,authorize_writes=True)
        self.grant=Grant(str(self.repo),frozenset({'local_check','review'}),(str(self.home),),time.time()+120,'human_session')
        self.reviewed()
        with self.assertRaisesRegex(WorkflowError,'matching supervisor'):
            verify(self.home)

    def test_contract_commands_never_authorize_execution(self):
        with self.assertRaisesRegex(WorkflowError,'trusted scoped'):
            check(self.home,approved_checks=self.checks,grant={'actions':['local_check']})
        self.assertFalse((self.home/'workflow.json').exists())

    def test_missing_or_changed_operator_approved_checks_rejected(self):
        with self.assertRaises(WorkflowError): check(self.home,approved_checks={},grant=self.grant)
        checks={k:[[sys.executable,'-V']] for k in self.checks}
        with self.assertRaises(WorkflowError): check(self.home,approved_checks=checks,grant=self.grant)

    def test_verified_cannot_be_claimed_without_review(self):
        self.checked()
        with self.assertRaises(WorkflowError): verify(self.home)
        with self.assertRaises(IntegrationError): integrate(self.home)

    def test_changed_check_output_and_forged_workflow_rejected(self):
        self.checked(); record=inspect(self.home)
        (self.home/record['checks'][0]['log']).write_text('tampered')
        with self.assertRaises(WorkflowError): inspect(self.home)
        path=self.home/'workflow.json'; content=json.loads(path.read_text()); content['state']='verified'; path.write_text(json.dumps(content))
        with self.assertRaisesRegex(WorkflowError,'checkpoint'): inspect(self.home)

    def test_same_reviewer_and_modified_review_rejected(self):
        self.checked(); evidence=self.home/'review.txt'; evidence.write_text('review')
        with self.assertRaises(WorkflowError): review(self.home,reviewer='same',producer='same',evidence=evidence,grant=self.grant)
        review(self.home,reviewer='other',producer='same',evidence=evidence,grant=self.grant)
        evidence.write_text('changed')
        with self.assertRaises(WorkflowError): verify(self.home)

    def test_expired_cross_action_grants_fail(self):
        grant=Grant(str(self.repo),frozenset({'local_write'}),(str(self.home),),time.time()+60,'human_session')
        self.assertFalse(authorize_action('local_check',self.repo,self.home,grant)['allowed'])
        expired=Grant(str(self.repo),frozenset({'local_check'}),(str(self.home),),1,'human_session')
        with self.assertRaises(WorkflowError): check(self.home,approved_checks=self.checks,grant=expired)

    def test_check_mutation_blocks_without_automatic_replay(self):
        def mutate(argv,cwd,log,timeout,max_bytes):
            log.parent.mkdir(parents=True,exist_ok=True); log.write_text('mock check')
            (cwd/'value.txt').write_text('unapproved mutation'); return 0
        with patch('tools.guardian_workflow._run',side_effect=mutate),self.assertRaises(WorkflowError): self.checked()
        self.assertEqual(json.loads((self.home/'workflow.json').read_text())['state'],'blocked')

    def test_checkpoint_journal_has_no_prompts_paths_or_thread_identifiers(self):
        lines=(self.home/'journal.jsonl').read_text(); self.assertNotIn(str(self.repo),lines)
        self.assertNotIn('task brief',lines); self.assertNotIn('thread_id',lines)
        self.assertGreater(trace_verify(self.home/'journal.jsonl')['events'],2)

    def test_malformed_workflow_load_releases_execution_lock(self):
        (self.home/'workflow.json').write_text('{')
        with self.assertRaises(ValueError): self.checked()
        self.assertFalse((self.home/'.lock').exists())
        (self.home/'workflow.json').unlink()
        self.assertEqual(self.checked()['state'],'checked')


class RetentionAndRetryTests(unittest.TestCase):
    def test_supervisor_check_real_output_and_timeout_limits(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            with self.assertRaisesRegex(WorkflowError,'budget'):
                _run([sys.executable,'-B','-c',"print('x'*100000)"],root,root/'output.log',5,1024)
            self.assertLessEqual((root/'output.log').stat().st_size,1024)
            with self.assertRaisesRegex(WorkflowError,'timeout'):
                _run([sys.executable,'-B','-c','import time; time.sleep(30)'],root,root/'timeout.log',1,1024)

    def test_read_retry_is_bounded_backoff_and_uncertain_failures_never_replay(self):
        contract={'operation':'read','idempotent':True,'retry':2}
        self.assertEqual(_read_retry_delay(contract,1,False,0),.25)
        self.assertEqual(_read_retry_delay(contract,1,False,1),.5)
        for code in ['timeout','output_budget_exceeded',0]:
            self.assertIsNone(_read_retry_delay(contract,code,False,0))
        self.assertIsNone(_read_retry_delay(contract,1,False,2))
        self.assertIsNone(_read_retry_delay(contract|{'operation':'write'},1,False,0))

    def test_retention_requires_finished_expired_exact_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp).resolve()/'journal.jsonl'; init(path)
            later=datetime.now(timezone.utc)+timedelta(days=40)
            self.assertFalse(expire(path,retention_days=30,now=later)['eligible'])
            valid=append(path,'finish',{'status':'closed'})
            self.assertTrue(expire(path,retention_days=30,now=later)['eligible'])
            (path.parent/'.lock').write_text('running or uncertain')
            with self.assertRaisesRegex(TraceError,'Execution lock'): expire(path,retention_days=30,now=later)
            (path.parent/'.lock').unlink()
            with self.assertRaises(TraceError): expire(path,retention_days=30,now=later,apply=True,confirm_checksum='0'*64)
            self.assertTrue(path.exists())
            result=expire(path,retention_days=30,now=later,apply=True,confirm_checksum=valid['last_checksum'])
            self.assertTrue(result['deleted']); self.assertFalse(path.exists())

    def test_acl_probe_never_claims_authentication_or_changes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp).resolve()/'journal.jsonl'; init(path); before=path.read_bytes()
            result=privacy_acl(path)
            self.assertIs(type(result['verified']),bool); self.assertEqual(before,path.read_bytes())


if __name__=='__main__': unittest.main()
