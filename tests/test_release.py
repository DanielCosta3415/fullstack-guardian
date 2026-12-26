import hashlib, importlib.util, json, tempfile, unittest, zipfile
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('guardian_release_builder',BASE/'tools/build_release.py')
builder=importlib.util.module_from_spec(spec);spec.loader.exec_module(builder)

class ReleaseTests(unittest.TestCase):
    def test_portable_archive_metadata(self):
        if not (BASE/'plugin.json').exists():self.skipTest('Source-package metadata only')
        with tempfile.TemporaryDirectory() as temp:
            archive = builder.build(temp)['archive']
            with zipfile.ZipFile(archive) as z:
                self.assertTrue(any(n.endswith('/scripts/Guardian.cmd') for n in z.namelist()))
                for entry in z.infolist():
                    self.assertEqual(entry.create_system, 3)
                    self.assertEqual(entry.compress_type, zipfile.ZIP_STORED)

    def test_generated_catalog_matches_current_metadata(self):
        if not (BASE/'plugin.json').exists():self.skipTest('Source-package metadata only')
        from tools.generate_catalog_docs import render
        self.assertEqual((BASE/'docs/CATALOG.md').read_text(encoding='utf8'),render(BASE))

    def test_plugin_onboarding_and_marketplace(self):
        if not (BASE/'plugin.json').exists():self.skipTest('Source-package metadata only')
        m=json.loads((BASE/'plugin.json').read_text(encoding='utf8'))
        self.assertEqual(m['version'],(BASE/'VERSION').read_text().strip())
        fallback=json.loads((BASE/'.codex-plugin/plugin.json').read_text(encoding='utf8'))
        self.assertEqual(fallback['version'],m['version'])
        setup=m['extensions']['com.openai']['onboardingSkill']
        self.assertTrue((BASE/setup.removeprefix('./')).is_file())
        market=json.loads((BASE/'.agents/plugins/marketplace.json').read_text())
        self.assertEqual(market['plugins'][0]['source']['path'],'./')
        self.assertEqual(len(list((BASE/'skills').glob('*/SKILL.md'))),1)
    def test_archive_integrity_and_reproducibility(self):
        if not (BASE/'plugin.json').exists():self.skipTest('Source-package metadata only')
        with tempfile.TemporaryDirectory() as t:
            first=builder.build(Path(t)/'a');second=builder.build(Path(t)/'b')
            self.assertEqual(first['sha256'],second['sha256'])
            with zipfile.ZipFile(first['archive']) as z:
                manifest=json.loads(z.read('fullstack-guardian-'+first['version']+'/MANIFEST.sha256.json'))
                for entry in manifest['files']:
                    data=z.read('fullstack-guardian-'+first['version']+'/'+entry['path'])
                    self.assertEqual(hashlib.sha256(data).hexdigest(),entry['sha256'])
                self.assertFalse(any('__pycache__' in x or '/.git/' in x for x in z.namelist()))
    def test_release_identity_is_consistent_without_reusing_baseline(self):
        if not (BASE/'plugin.json').exists():self.skipTest('Source-package metadata only')
        version=(BASE/'VERSION').read_text(encoding='utf8').strip()
        self.assertNotEqual(version,'2.1.0','The new release must not reuse the previous stable identity')
        self.assertRegex(version,r'^\d+\.\d+\.\d+(?:-(?:dev|rc)\.\d+)?$')
        manifest=json.loads((BASE/'plugin.json').read_text(encoding='utf8'))
        self.assertEqual(manifest['version'],version)

    def test_version_labels_never_authorize_stable_promotion(self):
        from tools.guardian_release_gate import inspect
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder).resolve();(root/'.codex-plugin').mkdir()
            for version in ('2.2.0-dev.4','2.2.0-rc.1','2.2.0'):
                (root/'VERSION').write_text(version)
                for name in ('plugin.json','.codex-plugin/plugin.json'):
                    (root/name).write_text(json.dumps({'version':version}))
                report=inspect(root)
                self.assertEqual(report['preview'],'-' in version)
                self.assertFalse(report['stable_promotion_allowed'])
                self.assertFalse(report['publication_authorized'])

    def test_release_attestation_is_pinned_and_fail_closed(self):
        if not (BASE/'.github/workflows/release.yml').exists():self.skipTest('Source-package metadata only')
        workflow=(BASE/'.github/workflows/release.yml').read_text(encoding='utf8')
        self.assertIn('id-token: write',workflow)
        self.assertIn('attestations: write',workflow)
        self.assertRegex(workflow,r'actions/attest-build-provenance@[0-9a-f]{40}')
        self.assertIn('gh attestation verify',workflow)
        self.assertLess(workflow.index('gh attestation verify'),
                        workflow.index('actions/upload-artifact'))

    def test_portability_no_personal_home_in_distribution(self):
        for p in builder.source_files():
            if p.suffix in ('.md','.py','.json','.toml','.ps1','.sh','.yml'):
                text=p.read_text(encoding='utf8')
                self.assertNotRegex(text,r'(?i)[A-Z]:[/\\]+Users[/\\]+[a-z0-9_-]+')
