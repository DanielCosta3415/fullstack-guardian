import copy
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile
from tools import guardian, guardian_audit as audit, guardian_native_preflight as pre
from tools import build_release, verify_distribution as dist, guardian_version_docs as docs

ROOT = Path(__file__).resolve().parents[1]


class AuditEnvelopes(unittest.TestCase):
    def setUp(self):
        self.finding = dict(id='F1',classification='fact',priority='P2',impact='Missing data',
                            preconditions='Old export',evidence=['report.json'],limitations=[])
        self.report = guardian.audit_template('.')
        for item in self.report['capabilities']:
            item.update(status='atendido',evidence=['local control'])

    def test_round_trip_separates_severity_and_priority(self):
        original = copy.deepcopy(self.finding)
        self.report['findings'] = [audit.audit_finding(self.finding,severity='high')]
        self.finding['evidence'].clear()
        envelope = json.loads(json.dumps(self.report))
        self.assertEqual(original,envelope['findings'][0]['finding'])
        result = guardian.gate(envelope)
        self.assertEqual(result['errors'],[])
        self.assertEqual(result['high_or_critical_failed'],['finding:F1'])
        self.assertEqual(result['decision'],'BLOCKED')
        envelope['findings'][0]['severity']='medium'
        self.assertEqual(guardian.gate(envelope)['decision'],'READY_FOR_HUMAN_REVIEW')

    def test_incomplete_unknown_and_duplicate_block(self):
        valid=audit.audit_finding(self.finding,severity='low')
        for rows in [[{'severity':'medium'}],[valid,valid],[dict(valid, extra=1)],
                     [dict(valid,finding=dict(self.finding,evidence=[]))],
                     [dict(valid,finding=dict(self.finding,classification='hypothesis',priority='P0'))]]:
            self.assertTrue(guardian.gate(dict(self.report,findings=rows))['errors'])
        self.assertTrue(guardian.gate(dict(self.report,schema='future'))['errors'])

    def test_legacy_diagnostic_and_preservation(self):
        old = dict(self.report,schema='guardian-audit-1',findings=[dict(self.finding,severity='low')])
        result = guardian.gate(old)
        self.assertTrue(result['warnings'])
        self.assertFalse(result['errors'])
        old['findings']=[{'severity':'low'}]
        self.assertEqual(guardian.gate(old)['decision'],'BLOCKED')


class NativePilot(unittest.TestCase):
    def test_one_real_command_record(self):
        cmd=dict(type='command_execution',command="pwsh -Command 'python -B check.py'",
                 status='completed',exit_code=0,aggregated_output='probe\r\n')
        encode=lambda x:json.dumps(dict(type='item.completed',item=x))
        self.assertTrue(pre.pilot_passed(encode(cmd),'probe'))
        for change in [dict(exit_code=1),dict(command='echo probe'),dict(status='failed'),
                       dict(aggregated_output='other'),dict(type='agent_message')]:
            self.assertFalse(pre.pilot_passed(encode(dict(cmd,**change)),'probe'))
        self.assertFalse(pre.pilot_passed(encode(cmd)+'\n'+encode(cmd),'probe'))

    def test_local_environment_without_policy_edits(self):
        before=dict(os.environ)
        with patch.object(pre,'_probe',return_value='cli --approvals-reviewer'),patch.object(pre.shutil,'which',return_value='cli'):
            self.assertEqual(pre.diagnose()['approvals_reviewer'],'inherited')
        self.assertEqual(before,dict(os.environ))
        command=['codex','exec','--sandbox','workspace-write','-']
        self.assertEqual(command,pre.reviewed_command(command,None))
        self.assertIn('auto-review',pre.reviewed_command(command,'auto-review'))
        with self.assertRaises(ValueError):pre.reviewed_command(command,'unknown')

    def test_pilot_cannot_change_baseline(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(pre.subprocess,'run') as run:
            def alter(*args, **kwargs):
                (Path(folder)/'fixture').write_text('changed')
                return pre.subprocess.CompletedProcess([],0,'')
            run.side_effect=alter
            with patch.object(pre,'pilot_passed',return_value=True), self.assertRaisesRegex(ValueError,'project changed'):
                pre.pilot(['codex'],Path(folder),{})

    def test_denied_pilot_stops(self):
        with tempfile.TemporaryDirectory() as folder,patch.object(pre.subprocess,'run') as run:
            run.return_value.returncode=1
            with self.assertRaisesRegex(ValueError,'ENVIRONMENT_BLOCKED'):
                pre.pilot(['codex'],Path(folder),{})
            self.assertEqual(list(Path(folder).iterdir()),[])


@unittest.skipUnless((ROOT/'plugin.json').exists(),'Source checkout or ZIP required')
class DistributionIdentity(unittest.TestCase):
    def test_single_artifact_and_drift(self):
        with tempfile.TemporaryDirectory() as folder:
            result=build_release.build(Path(folder))
            archive=Path(result['archive'])
            _, verified=dist.checked_archive(archive,ROOT)
            self.assertEqual(result['sha256'],verified['sha256'])
            dist.assert_identity(archive,verified['sha256'])
            dist.assert_sidecars(archive,verified['sha256'])
            for name in ('MANIFEST.sha256.json','SHA256SUMS.txt'):
                path=archive.with_name(name)
                original=path.read_bytes()
                path.write_bytes(b'changed')
                with self.assertRaisesRegex(ValueError,'sidecar'):dist.assert_sidecars(archive,verified['sha256'])
                path.write_bytes(original)
            with zipfile.ZipFile(archive,'a') as z:z.writestr('extra','unexpected')
            with self.assertRaises(ValueError):dist.assert_identity(archive,verified['sha256'])
            with self.assertRaises(ValueError):dist.checked_archive(archive,ROOT)

    def test_zip_with_changed_content_is_not_executed(self):
        with tempfile.TemporaryDirectory() as folder:
            result=build_release.build(Path(folder))
            other=Path(folder)/'other.zip'
            with zipfile.ZipFile(result['archive']) as src,zipfile.ZipFile(other,'w') as z:
                for name in src.namelist():
                    z.writestr(name,b'changed' if name.endswith('/install.py') else src.read(name))
            with self.assertRaisesRegex(ValueError,'content differs'):dist.checked_archive(other,ROOT)

    def test_headings_and_release_workflow(self):
        self.assertEqual(docs.check(ROOT),(ROOT/'VERSION').read_text().strip())
        steps=(ROOT/'.github/workflows/release.yml').read_text(encoding='utf8')
        self.assertEqual(steps.count('python tools/build_release.py'),1)
        self.assertLess(steps.index('verify_distribution.py --archive'),steps.index('attest-build-provenance@'))
        self.assertEqual(steps.count('--require-sha256'),2)
        self.assertLess(steps.rindex('--require-sha256'),steps.index('upload-artifact@'))

    def test_version_drift_and_history(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            for rel in [*docs.HEADINGS,'plugin.json','.codex-plugin/plugin.json','VERSION','RELEASE_NOTES.md']:
                (root/rel).parent.mkdir(parents=True,exist_ok=True)
                (root/rel).write_bytes((ROOT/rel).read_bytes())
            (root/'README.md').write_bytes(b'# old\nHistorical 1.0.0\n')
            with self.assertRaisesRegex(ValueError,'README'):docs.check(root)
            docs.check(root,write=True)
            self.assertTrue((root/'README.md').read_bytes().endswith(b'Historical 1.0.0\n'))
