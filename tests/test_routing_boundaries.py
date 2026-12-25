"""Public regression boundaries for routing and filename-only discovery."""
import contextlib
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import guardian
from tools.guardian_platform import PlatformError, create_plan, validate_plan


def ids(result):
    return {agent['id'] for agent in result['agents']}


class RouteBoundaryTests(unittest.TestCase):
    def test_portuguese_deployment_reference_is_not_english_negation(self):
        for phrase in ('no deploy em produção', 'No deploy para a produção',
                       'Verifique os logs no deploy em produção',
                       'no deploy da API', 'no release de produção'):
            with self.subTest(phrase=phrase):
                result = guardian.route(phrase)
                self.assertIn('G02', ids(result))
                self.assertFalse(result['deployment_authorized'])
        for phrase in ('no deploy', 'no deployment to production', 'no release or production actions',
                       'sem deploy em produção', 'não faça deploy em produção'):
            with self.subTest(phrase=phrase):
                self.assertNotIn('G02', ids(guardian.route(phrase)))

    def test_exclusions_and_uncovered_obligations(self):
        for prompt in ('não avaliar prontidão para produção','do not assess production readiness'):
            self.assertNotIn('G02',ids(guardian.route(prompt)))
        result=guardian.route('CSS Playwright',mode='explore',stage='requirements')
        self.assertTrue(result['abstention_required'])

    def test_shared_obligation_scopes_check_ids(self):
        intent=dict(schema_version=1,goals=['Review'],risk='high',constraints=[],uncertainties=[],
                    obligations=[dict(id='shared',domain='security',acceptance=['Inspect'],
                                      evidence=['check:task-s13:0'])])
        plan=create_plan('security',intent_contract=intent)
        requirements={t['id']:t.get('obligation_evidence') for t in plan['tasks']}
        self.assertEqual(requirements['task-s13'],{'shared':['check:task-s13:0']})
        self.assertEqual(requirements['task-s14'],{'shared':[]})
        intent['obligations'][0]['evidence']=['check:task-s19:0']
        with self.assertRaisesRegex(PlatformError,'selected obligation owner'):
            create_plan('security',intent_contract=intent)

    def test_assessment_without_deployment_still_requires_review(self):
        for prompt in ('production readiness', 'prontidão para produção',
                       'avaliar prontidão sem deploy', 'review production-readiness, do not deploy'):
            with self.subTest(prompt=prompt):
                result = guardian.route(prompt)
                self.assertTrue(result['readiness_assessment'])
                self.assertEqual(result['mode'], 'AUDIT')
                self.assertIn('G02', ids(result))
                self.assertIn('production-readiness', result['suggested_skills'])
                self.assertFalse(result['deployment_authorized'])
                self.assertTrue(result['approval_boundaries'])

    def test_negation_is_local(self):
        for phrase in ('sem deploy', 'não faça deploy em produção', 'do not deploy to production',
                       'without deployment', "don't deploy", 'no release or production actions'):
            with self.subTest(phrase=phrase):
                visual = guardian.route('CSS layout, ' + phrase)
                self.assertNotIn('G02', ids(visual))
                self.assertNotIn('production-readiness', visual['suggested_skills'])
                sensitive = guardian.route('Pix payment, ' + phrase)
                self.assertIn('G01', ids(sensitive))
                self.assertNotIn('G02', ids(sensitive))
                self.assertIn('G02', ids(guardian.route(phrase + ', review the release')))

    def test_click_exclusion_does_not_remove_real_concurrency(self):
        for prompt in ('evento de clique em fila', 'click event with queue retries',
                       'evento de clique duplicado', 'click event, then process the same order twice'):
            with self.subTest(prompt=prompt):
                self.assertTrue({'S10', 'G01'} <= ids(guardian.route(prompt)))

    def test_all_public_cases_and_independent_error_counts(self):
        cases = guardian.load('eval-cases.json')['cases']
        self.assertEqual(len({case['id'] for case in cases}), len(cases))
        self.assertGreaterEqual(len(cases), 28 + 14)
        result = guardian.evals()
        self.assertEqual(result['failed'], [])
        self.assertEqual((result['omissions'], result['excesses']), (0, 0))
        bad = {'cases': [{'id': 'negative-control', 'prompt': 'synthetic',
                          'must_include': ['S08', 'S10'], 'must_exclude': ['G02']}]}
        with patch.object(guardian, 'load', return_value=bad), patch.object(
                guardian, 'route', return_value={'agents': [{'id': 'G02'}, {'id': 'S05'}], 'risk': 'low'}):
            result = guardian.evals()
        self.assertEqual((result['omissions'], result['excesses']), (2, 1))

    def test_exploration_produces_read_only_triage(self):
        for stage, owner in (('requirements', 'S02'), ('discovery', 'S01')):
            for prompt in ('Playwright', 'xunit', 'contrato da API', 'Cypress', 'investigate'):
                with self.subTest(stage=stage, prompt=prompt):
                    result = guardian.route(prompt, stage=stage, mode='explore')
                    self.assertEqual(result['operating_mode'], 'read_only_exploration')
                    self.assertEqual(result['phases'][0]['phase'], 'read_only_exploration')
                    if prompt == 'Playwright':
                        self.assertTrue(result['abstention_required'])
                        self.assertEqual(ids(result), {owner})
                        coverage = result['intent_analysis']['obligation_coverage'][0]
                        self.assertEqual(coverage['disposition'], 'requires_primary_resolution')
                    plan = create_plan(prompt, stage=stage, mode='explore')
                    self.assertTrue(plan['tasks'])
                    self.assertTrue(validate_plan(plan)['valid'])
                    self.assertEqual(plan['effect_assessment']['proposed_effect'], 'read_only')
                    self.assertTrue(all(t['write_ownership'] == 'unassigned' for t in plan['tasks']))
                    for task in plan['tasks']:
                        self.assertEqual(task['contract']['operation'], 'read')
                        self.assertEqual(task['contract']['allowed_paths'], [])
                        self.assertIsNone(task['contract']['authorization'])


class InventoryBoundaryTests(unittest.TestCase):
    def test_filename_evidence_and_mixed_repository(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)

            def add(relative):
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()

            for path in ('profiles/guardian_data_migration_specialist.toml', 'old.csproj.bak',
                         'terraform/notes.tf.txt', 'examples/Example.csproj', 'samples/main.tf',
                         'App.tsx.old', 'tools/Dockerfile.txt', 'docs/Service.py', 'package.json.bak',
                         'profiles/guardian_api_openapi_specialist.toml'):
                add(path)
            before = guardian.inspect_project(root)
            self.assertEqual(before['technologies'], [])
            self.assertEqual(before['architecture_as_is_heuristic']['inventory_responsibilities']['examples'], 2)
            for path in ('Serviço/App.csproj', 'infra/MAIN.tf', 'web/package.json', 'server/ContextDbContext.cs'):
                add(path)
            after = guardian.inspect_project(root)
            self.assertEqual(after['architecture_as_is_heuristic']['technology_evidence'], {
                '.NET / C#': ['Serviço/App.csproj'], 'Terraform': ['infra/MAIN.tf'],
                'Node.js ecosystem': ['web/package.json'], 'Data markers': ['server/ContextDbContext.cs']})
            self.assertEqual(set(after['tags']), {'backend', 'frontend', 'cloud', 'data'})

    def test_limit_is_inclusive_and_truncation_explicit(self):
        root = Path.cwd()
        files = [f'{n:05}.txt' for n in range(7999)] + ['end.csproj']
        for extra in ([], ['last.tf']):
            with self.subTest(extra=extra), patch.object(guardian.os, 'walk', return_value=[(root, [], files + extra)]), \
                    patch.object(guardian, 'is_link_or_reparse', return_value=False):
                result = guardian.inspect_project(root)
                self.assertEqual(result['files_scanned'], 8000)
                self.assertEqual(result['architecture_as_is_heuristic']['scan_limit'], 8000)
                self.assertEqual(result['truncated'], bool(extra))
                self.assertEqual(result['technologies'], ['.NET / C#'])


class CatalogRoutingTests(unittest.TestCase):
    def test_no_observations(self):
        result = guardian.route('Inspect .NET')
        self.assertEqual(result['availability']['mode'], 'catalog_only')
        self.assertFalse(result['availability']['native_verified'])
        self.assertIn('--roles-file', result['availability']['plan_command'])
        self.assertFalse(any(a.startswith('pack:') for a in ids(result)))

    @patch('platform.system', return_value='fixture-os')
    @patch('tools.guardian_capabilities.probe_version', return_value='fixture-version')
    def test_cli_reuses_managed_pack_checks(self, probe, system):
        def digest(path):
            return hashlib.sha256(path.read_bytes()).hexdigest()

        def write_json(path, value):
            path.write_text(json.dumps(value), encoding='utf8')
            return str(path)

        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder).resolve()
            pack = guardian.ROOT / 'packs/dotnet'
            role = 'guardian_dotnet_runtime_specialist'
            target = home / 'agents' / (role + '.toml')
            target.parent.mkdir()
            target.write_bytes((pack / 'agents' / target.name).read_bytes())
            write_json(home / 'guardian-packs.json', {'schema_version': 1, 'packs': {
                'dotnet': {'manifest_sha256': digest(pack / 'manifest.json'), 'files': {target.name: digest(target)}}}})
            config = home / 'config.toml'
            config.write_text('[agents]\nenabled=true\n', encoding='utf8')
            context = {'schema_version': 1, 'client': 'cli', 'version': 'fixture-version', 'os': 'fixture-os'}
            proof = home / 'proof.json'
            write_json(proof, dict(context, observed_capability='spawn', available_roles=[role]))
            spawn = {'status': 'verified', 'evidence': f'file:{proof}#sha256={digest(proof)}'}
            args = ['guardian.py', 'route', '--codex-home', str(home),
                    '--roles-file', write_json(home / 'roles.json', [role]),
                    '--capabilities', write_json(home / 'caps.json', dict(context, capabilities={'spawn': spawn}))]

            def check(expected, prompt='Inspect .NET'):
                output = io.StringIO()
                with patch('sys.argv', args + ['--prompt', prompt]), contextlib.redirect_stdout(output):
                    self.assertEqual(guardian.main(), 0)
                result = json.loads(output.getvalue())
                self.assertEqual(role in {agent['name'] for agent in result['agents']}, expected)
                self.assertFalse(result['availability']['native_verified'])

            check(True)
            check(True, 'Inspect C#')
            check(False, 'Adjust CSS')
            probe.return_value = 'different'
            check(False)
            probe.return_value = 'fixture-version'
            config.write_text('[agents]\nenabled=false\n', encoding='utf8')
            check(False)
            config.write_text('[agents]\nenabled=true\n', encoding='utf8')
            check(True)
            proof.write_text('{}', encoding='utf8')
            check(False)
            write_json(proof, dict(context, observed_capability='spawn', available_roles=[role]))
            check(True)
            target.write_text('drifted profile', encoding='utf8')
            check(False)


if __name__ == '__main__':
    unittest.main()
