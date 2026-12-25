"""Sync active source headings only. Never rewrite historic release sections."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
HEADINGS = {
    'README.md': '# Full-Stack Engineering Guardian — {}',
    'docs/TESTING.md': '# Testes do Guardian {}',
    'docs/GLOBAL-NATIVE-VALIDATION.md': '# Existing global native profile validation — {}',
}


def check(root=ROOT, write=False):
    version = (root/'VERSION').read_text(encoding='utf8').strip()
    if not re.fullmatch(r'\d+\.\d+\.\d+(?:-(?:dev|rc)\.\d+)?', version):
        raise ValueError('Invalid version')
    mismatches = []
    for rel, template in HEADINGS.items():
        path = root/rel
        if path.is_symlink():
            raise ValueError('Refusing linked document')
        first, sep, rest = path.read_bytes().partition(b'\n')
        expected = template.format(version).encode()
        if first.rstrip(b'\r') != expected:
            if write and sep and first.startswith(b'# '):
                path.write_bytes(expected + (b'\r' if first.endswith(b'\r') else b'') + sep + rest)
            else:
                mismatches.append(rel)
    for rel in [root/'plugin.json',root/'.codex-plugin/plugin.json',*sorted((root/'packs').glob('*/manifest.json'))]:
        if json.loads(rel.read_text(encoding='utf8')).get('version')!=version:
            mismatches.append(str(rel.relative_to(root)))
    if not (root/'RELEASE_NOTES.md').read_text(encoding='utf8').startswith('# '+version+' '):
        mismatches.append('RELEASE_NOTES.md')
    if mismatches:
        raise ValueError('Source version mismatch: ' + ', '.join(mismatches))
    return version


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Update active headings from VERSION')
    print(check(write=parser.parse_args().write))
