"""Check reader paths in the source tree, ZIP and locally copied runtime."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def documents():
    for path in sorted(ROOT.glob('*.md')):
        yield path
    for name in ('docs', 'global', 'skills', 'eval', 'project-template'):
        yield from sorted((ROOT / name).rglob('*.md'))


def anchors(text):
    names = set(re.findall(r'<a id="([^"]+)"', text))
    for title in re.findall(r'^#{1,6} +(.+)$', text, re.M):
        names.add(re.sub(r'[^\w -]', '', title.lower()).replace(' ', '-'))
    return names


class DocumentationTests(unittest.TestCase):
    def test_markdown_destinations(self):
        for src in documents():
            body = src.read_text(encoding='utf8')
            with self.subTest(document=src.relative_to(ROOT)):
                self.assertTrue(body.strip())
                self.assertEqual(len(re.findall(r'^```', body, re.M)) % 2, 0)
                for raw in re.findall(r'\]\(([^)\s]+)\)', body):
                    link = urlsplit(raw)
                    if link.scheme or link.netloc:
                        continue
                    target = (src.parent / unquote(link.path)).resolve() if link.path else src
                    self.assertTrue(target.is_relative_to(ROOT), raw)
                    self.assertTrue(target.exists(), raw)
                    if link.fragment:
                        self.assertIn(unquote(link.fragment),
                                      anchors(target.read_text(encoding='utf8')), raw)

    def test_profile_previews_match_instructions(self):
        guide = (ROOT / 'docs/VALIDATION.md').read_text(encoding='utf8')
        script = 'tools/test_native_agents.py'
        for extra, count in [([], 29), (['--include-packs'], 39)]:
            cmd = [script, '--all', *extra]
            self.assertIn('python ' + ' '.join(cmd) + '\n', guide)
            result = subprocess.run([sys.executable, '-B', *cmd], cwd=ROOT,
                                    text=True, capture_output=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertTrue(data['dry_run'])
            self.assertFalse(data['quota_consumed'])
            self.assertEqual(len(set(data['native_types'])), count)

    def test_skill_index(self):
        guide = (ROOT / 'docs/GUIA.md').read_text(encoding='utf8')
        skills = {p.parent.name for p in (ROOT / 'global/skills').glob('*/SKILL.md')}
        self.assertEqual(set(re.findall(r'^\| `([a-z-]+)` \|', guide, re.M)), skills)

    def test_atlas_citations(self):
        atlas = ROOT / 'docs/atlas'
        manifest = json.loads((atlas / 'sources.json').read_text(encoding='utf8'))
        for path, digest in manifest.items():
            data = (ROOT / path).read_bytes().replace(b'\r\n', b'\n')
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest,
                             f'Review the cited diagrams after changes to {path}')
        for name in ('instalacao', 'roteamento'):
            with self.subTest(diagram=name):
                self.assertIn(f'docs/atlas/{name}.html', manifest)
                self.assertIn(f'docs/atlas/{name}.json', manifest)
                diagram = json.loads((atlas / f'{name}.json').read_text(encoding='utf8'))
                self.check_graph(diagram, manifest)

    def check_graph(self, diagram, manifest):
        nodes = {item['id'] for item in diagram['components']}
        for arrow in diagram['connections']:
            self.assertIn(arrow['from'], nodes)
            self.assertIn(arrow['to'], nodes)
        for section, key in [('components', 'sources'), ('connections', 'citations')]:
            for item in diagram[section]:
                self.assertTrue(item[key])
                for ref in item[key]:
                    self.assertIn(ref['path'], manifest)
                    lines = (ROOT / ref['path']).read_text(encoding='utf8').splitlines()
                    self.assertGreaterEqual(ref['line'], 1)
                    end = ref.get('end_line', ref['line'])
                    self.assertLessEqual(ref['line'], end)
                    self.assertLessEqual(end, len(lines))

    def test_reversed_source_range_is_invalid(self):
        atlas = ROOT / 'docs/atlas'
        diagram = json.loads((atlas / 'instalacao.json').read_text(encoding='utf8'))
        manifest = json.loads((atlas / 'sources.json').read_text(encoding='utf8'))
        self.check_graph(diagram, manifest)
        ref = diagram['components'][0]['sources'][0]
        ref.update(line=2, end_line=1)
        with self.assertRaises(AssertionError):
            self.check_graph(diagram, manifest)
