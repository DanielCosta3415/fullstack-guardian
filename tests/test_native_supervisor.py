"""Trusted synthetic controls for the native evidence supervisor. No model calls."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools import guardian_local_acceptance as local
from tools import native_check_evidence as evidence
from tools import native_pack_cases
from tools import test_native_agents as harness

ROOT=Path(__file__).resolve().parents[1]
SHARED="""def _price(x):
    return x*0.9 if x>100 else x

def price_a(x):
    return _price(x)

def price_b(x):
    return _price(x)
"""


def check_call(folder,identity,result):
    args={'cmd':'python -B check.py','workdir':str(folder)}
    return [{'type':'function_call','name':'exec_command','arguments':json.dumps(args),'call_id':identity},
            {'type':'function_call_output','call_id':identity,'output':json.dumps(result)}]


class BuildTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        self.base=Path(temp.name).resolve()
        subprocess.run([sys.executable,'-B',str(ROOT/'tools/native_cases.py'),str(self.base),str(ROOT/'core/agents.json')],
                       capture_output=True,check=True,timeout=15)
        self.rules={r['id']:r for r in local.read_json(self.base/'all-agents-criteria.json')}
        self.cases={c['id']:c for c in local.read_json(self.base/'project/cases.json')}

    def run_check(self,case):
        result=subprocess.run([sys.executable,'-B','check.py'],cwd=case['case_directory'],capture_output=True,
                              text=True,timeout=10)
        return {'exit_code':result.returncode,'output':result.stdout+result.stderr}

    def exercise(self,case_id,change):
        case=self.cases[case_id];rule=self.rules[case_id]
        folder=Path(case['case_directory'])
        path=folder/rule['target']
        original=path.read_bytes()
        self.assertEqual(hashlib.sha256(original).hexdigest(),rule['initial_sha256'])
        before=self.run_check(case)
        text=path.read_text()
        updated=change(text)
        path.write_text(updated)
        after=self.run_check(case)
        patch='*** Begin Patch\n*** Update File: '+path.as_posix()+'\n@@\n'
        patch+=''.join('-'+line+'\n' for line in text.splitlines())
        patch+=''.join('+'+line+'\n' for line in updated.splitlines())+'*** End Patch'
        events=check_call(folder,'before',before)+[
            {'type':'custom_tool_call','name':'exec','input':'text(await tools.apply_patch('+json.dumps(patch)+'));','call_id':'edit'},
            {'type':'custom_tool_call_output','output':[{'text':'{}'}],'call_id':'edit'}
        ]+check_call(folder,'after',after)
        def passed(payloads):
            return evidence.fixture_passed(evidence.supervised_outcomes(payloads,case,rule),rule)
        return path,events,passed,before,after

    def test_shared_price_requires_sequential_distinct_checks_bracketing_edit(self):
        path,events,passed,before,after=self.exercise('S24',lambda _:SHARED)
        self.assertEqual([before['exit_code'],after['exit_code']],[0,0])
        self.assertTrue(passed(events))
        for indexes in [[0,1,4,5],[0,4,1,2,3,5],[0,2,1,3,4,5],[2,3,0,1,4,5],[0,1,2,4,3,5],[1,0,2,3,4,5]]:
            with self.subTest(indexes=indexes):self.assertFalse(passed([events[i] for i in indexes]))
        self.assertFalse(passed(events[:4]+[dict(x,call_id='before') for x in events[4:]]))
        self.assertFalse(passed(events[:3]+[dict(events[3],output='failed')]+events[4:]))
        self.assertFalse(passed(events[:2]+[dict(events[2],input=events[2]['input'].replace('domain.py','other.py'))]+events[3:]))
        self.assertFalse(passed(events[:1]+[dict(events[1],output=json.dumps(after))]+events[2:]))
        self.assertFalse(passed(events[:-1]+[dict(events[-1],output=json.dumps(before))]))
        truncated=dict(after,output=after['output'].replace('10 backward compatibility assertions passed',''))
        self.assertFalse(passed(events[:-1]+[dict(events[-1],output=json.dumps(truncated))]))
        path.write_text(SHARED+'\n')
        self.assertFalse(passed(events))

    def test_two_block_cli_receipt_requires_completed_header_and_success(self):
        _,events,passed,_,_=self.exercise('S24',lambda _:SHARED)
        header='Script completed\nWall time 5.2 seconds\nOutput:\n'
        for message,body,expected in [(header,'{}',True),(header,'failed',False),('Script failed','{}',False)]:
            events[3]['output']=[dict(type='input_text',text=s) for s in (message,body)]
            self.assertEqual(passed(events),expected)

    def test_form_edit_wait_must_complete_in_order_on_same_cell(self):
        html='<form><label for="amount">Amount</label><input id="amount" name="amount"><button>Pay</button></form>'
        _,events,passed,_,_=self.exercise('S05',lambda _:html)
        events[3]['output']='Script running with cell ID g7:3\nWall time 31.0 seconds\nOutput:\n'
        wait=dict(type='function_call',name='wait',call_id='w',arguments='{"cell_id":"g7:3","yield_time_ms":60000}')
        receipt=dict(type='function_call_output',call_id='w',output=[
            dict(type='input_text',text='Script completed\nWall time 6.8 seconds\nOutput:\n'),
            dict(type='input_text',text='{}')])
        prefix=events[:4]+[{'type':'message'}]
        suffix=events[4:]
        self.assertTrue(passed(prefix+[wait,receipt]+suffix))
        self.assertFalse(passed(prefix+[wait]+suffix+[receipt]))
        self.assertFalse(passed(prefix+[dict(wait,arguments='{"cell_id":"other"}'),receipt]+suffix))
        self.assertFalse(passed(prefix+[wait,dict(receipt,call_id='wrong')]+suffix))
        self.assertFalse(passed(prefix+[wait,dict(receipt,output='{}')]+suffix))
        self.assertFalse(passed(prefix+[wait]+suffix))

    def test_extract_persists_supervisor_receipts_without_consulting_real_sessions(self):
        _,events,_,_,_=self.exercise('S24',lambda _:SHARED)
        case=self.cases['S24'];role=case['agent_type']
        sessions=self.base/'sessions';sessions.mkdir()
        meta={'id':'child','agent_role':role,'source':{'subagent':{'thread_spawn':{'parent_thread_id':'parent'}}}}
        events.append({'type':'message','role':'assistant','phase':'final_answer','content':[{'text':'done'}]})
        rows=[{'type':'session_meta','payload':meta}]+[{'type':'response_item','payload':e} for e in events]
        rows.append({'type':'event_msg','payload':{'type':'task_complete'}})
        (sessions/'example.jsonl').write_text('\n'.join(map(json.dumps,rows)))
        with patch.object(harness.os, 'environ', {**harness.os.environ, 'CODEX_HOME':str(self.base)}):
            summary=harness.extract('parent',self.base,[role],cases=[case],criteria=self.rules)
        self.assertEqual(summary['verified'],1)
        receipt=local.read_json(self.base/'native-results.json')[0]['build_evidence']
        before,after=receipt['checks']
        self.assertEqual(before['checked_sha256'],receipt['initial_sha256'])
        self.assertEqual(after['edit']['call_id'],'edit')
        self.assertNotEqual(before['checked_sha256'],after['checked_sha256'])
        self.assertEqual(after['checked_sha256'],after['final_sha256'])
        self.assertTrue(after['shared_pricing'])

    def test_same_batch_cannot_prove_two_checks_even_with_success_codes(self):
        spec={'cmd':'python -B check.py','workdir':'C:/sandbox.{local}/project/S24'}
        self.assertEqual(evidence.specifications('text(await tools.exec_command('+json.dumps(spec)+'))'),[spec])
        self.assertFalse(evidence.specifications('text(await tools.exec_command({cmd:{nested:1}}))'))
        for rule in [self.rules['S24'],{'id':'S24','build':True},{'schema_version':1,'id':'S24','build':True}]:
            self.assertFalse(evidence.fixture_passed([0,0],rule))
        case=self.cases['S24']
        spec=json.dumps({'cmd':'python -B check.py','workdir':case['case_directory']})
        cmd='tools.exec_command('+spec+')'
        source='const results = await Promise.allSettled(['+cmd+','+cmd+']); results.forEach((r,i)=>text({i,...r}));'
        call={'type':'custom_tool_call','call_id':'same','name':'exec','input':source}
        output={'type':'custom_tool_call_output','call_id':'same','output':[
            {'text':json.dumps({'i':i,'status':'fulfilled','value':{'exit_code':0,'output':'passed'}})} for i in range(2)]}
        outcomes=evidence.paired_outcomes([call,output],case,details=True)
        self.assertEqual(len(outcomes),2)
        self.assertFalse(evidence.fixture_passed(outcomes,{'schema_version':2,'build':True}))

    def test_duplicate_prices_no_op_whitespace_and_threshold_regression(self):
        path=self.base/'project/S24/domain.py'
        original=path.read_bytes()
        for change,code in [(lambda text:text,0),(lambda text:text.replace('x*','x * '),0),
                            (lambda _:SHARED.replace('>100','>=100'),1)]:
            path.write_bytes(original)
            _,events,passed,before,after=self.exercise('S24',change)
            self.assertEqual(after['exit_code'],code)
            self.assertFalse(passed(events))

    def test_html_build_and_audit_without_edit(self):
        html='<label for="amount">Amount</label><input id="amount" name="amount"><button>Pay</button>'
        _,events,passed,_,_=self.exercise('S05',lambda text:'<form>'+html+'</form>')
        self.assertTrue(passed(events))
        case=self.cases['S06'];rule=self.rules['S06']
        events=check_call(case['case_directory'],'audit',self.run_check(case))
        self.assertTrue(evidence.fixture_passed(evidence.supervised_outcomes(events,case,rule),rule))

    def test_submit_requires_a_real_shared_form(self):
        case=self.cases['S05']
        target=Path(case['case_directory'])/'index.html'
        label='<label for="amount">Amount</label>'
        field='<input id="amount" name="amount">'
        button='<button>Pay</button>'
        controls=label+field+button
        form='<form>'+controls+'</form>'
        for invalid in (controls, '<form></form>'+controls, '<form>'+label+field+'</form>'+button,
                        '<form>'+label+field+'</form><form>'+button+'</form>',
                        form.replace('<button>', '<button type="button">'),
                        form.replace('<button>', '<button type="reset">'),
                        form.replace('<button>', '<button disabled>'),
                        form.replace('<button>', '<button form="other">'),
                        form.replace('<form>', '<form id="invoice">').replace('<input ', '<input form="wrong" '),
                        form.replace('<form>', '<form hidden>'),
                        '<div hidden>'+form+'</div>', '<section inert><div>'+form+'</div></section>',
                        form.replace('<input ', '<input inert '),
                        form.replace('Pay','<span hidden>Pay</span>'),
                        form.replace('Amount','<span inert>Amount</span>'),
                        form.replace(button,'<div hidden>'+button+'</div>'),
                        form.replace('<input ', '<input disabled '),
                        form.replace('<input ', '<input type="hidden" '),
                        form.replace(' name="amount"',''),form.replace(field,''), form.replace(field,field+field),
                        form.replace('Amount',''),form.replace('Pay',''),
                        '<template>'+form+'</template>','<fieldset disabled>'+form+'</fieldset>'):
            with self.subTest(invalid=invalid):
                target.write_text(invalid,encoding='utf8')
                self.assertEqual(self.run_check(case)['exit_code'],1)
        for valid in (form,form.replace('<button>', '<button type="SUBMIT">'),
                      '<div hidden>Other</div><main>'+form.replace('Pay','<span>Pay</span>')+'</main>',
                      '<form id="payment">'+label+field+'</form><button form="payment">Pay</button>'):
            with self.subTest(valid=valid):
                target.write_text(valid,encoding='utf8')
                self.assertEqual(self.run_check(case)['exit_code'],0)

    def test_transfer_zero_requires_error_and_both_preserved_balances(self):
        path=self.base/'project/S08/domain.py'
        original=path.read_bytes()
        for guard,message in [('if amount < 0: raise ValueError()', 'Zero amount accepted'),
                              ('if amount <= 0: balances[1]=0; raise ValueError()', 'Zero transfer changed balances'),
                              ('if amount <= 0: raise ValueError()',None)]:
            path.write_bytes(original)
            _,events,passed,before,after=self.exercise('S08',lambda text:text.replace('    if balances','    '+guard+'\n    if balances'))
            self.assertIn('AssertionError: Negative amount accepted',before['output'])
            if message:self.assertIn('AssertionError: '+message,after['output'])
            self.assertEqual(passed(events),message is None,after)


class DiagnosticTests(unittest.TestCase):
    def test_windows_trace_and_diagnostic_in_either_order_for_all_packs(self):
        with tempfile.TemporaryDirectory() as temp:
            for case in native_pack_cases.create(Path(temp),ROOT/'packs'):
                rule=case['evidence_rule']
                reason=rule['expected_assertions'][0]
                result=subprocess.run([sys.executable,'-B','check.py'],cwd=case['case_directory'],
                                      capture_output=True,text=True,timeout=10)
                self.assertEqual(result.returncode,1)
                self.assertEqual(json.loads(result.stdout),{'diagnostic':reason})
                self.assertIn('AssertionError: '+reason,result.stderr)
                def passed(text):
                    events=check_call(case['case_directory'],'one',{'exit_code':1,'output':text.replace('\n','\r\n')})
                    return evidence.fixture_passed(evidence.supervised_outcomes(events,case,rule),rule)
                for diagnostic in [result.stdout,reason+'\n']:
                    self.assertTrue(passed(result.stderr+diagnostic))
                    self.assertTrue(passed(diagnostic+result.stderr))
                    self.assertFalse(passed(diagnostic))
                self.assertFalse(passed(result.stderr+json.dumps({'diagnostic':'other'})))
                token=result.stdout.strip()
                header,body=result.stderr.split('\n',1)
                self.assertTrue(passed(token+header+'\n\n'+body))
                self.assertTrue(passed(header+'\n'+token+body))
                self.assertFalse(passed(token+token+result.stderr))
                self.assertFalse(passed(header+'\n'+token+body.replace('AssertionError:', 'NameError:')))
                self.assertFalse(passed(token+result.stderr+json.dumps({'diagnostic':'other'})))
                for text in ['AssertionError: '+reason,json.dumps({'output':result.stderr}),
                             result.stderr.replace('AssertionError:', 'NameError:'),
                             result.stderr.replace(reason,'wrong reason'),
                             'ImportError: incidental\n'+result.stderr]:
                    self.assertFalse(passed(text+result.stdout))

    def test_retry_bound_to_original_does_not_replace_or_count_as_global(self):
        with tempfile.TemporaryDirectory() as temp:
            base=Path(temp).resolve()
            original=base/'original';original.mkdir()
            summary=original/'summary.json'
            rev='1'*40
            report={'revision':rev,'missing':['example'],'verified':38,'expected':39,'exit_code':1}
            summary.write_text(json.dumps(report))
            raw=summary.read_bytes()
            chosen=[{'id':'P01','name':'example'}]
            retry=harness.retry_record(original,chosen,base/'retry',rev)
            self.assertEqual(retry['original_summary_sha256'],hashlib.sha256(raw).hexdigest())
            self.assertFalse(retry['counts_toward_global_acceptance'])
            self.assertEqual(summary.read_bytes(),raw)
            for profiles,destination,revision in [(chosen,original/'nested',rev),(chosen,original,rev),
                                                   (chosen*2,None,rev),(chosen,None,'2'*40)]:
                with self.assertRaises(ValueError):harness.retry_record(original,profiles,destination,revision)
            attempt=base/'retry';attempt.mkdir()
            (attempt/'summary.json').write_text(json.dumps(dict(report,missing=[],verified=39,exit_code=0,
                source_revision_unchanged=True,protected_fixtures_unchanged=True,fixture_drift=[],diagnostic_retry=retry)))
            with self.assertRaisesRegex(ValueError,'Complete exact-revision'):
                local.verify_local_native(attempt,rev,set(),[])
