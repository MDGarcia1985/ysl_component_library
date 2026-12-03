# SPDX-FileCopyrightText: 2026 Michael Garcia and contributors
# SPDX-License-Identifier: MPL-2.0
"""Regenerate catalog index and JSON mirrors from authoritative YAML."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]

def refresh(root, selected=(), check=False):
    """Refresh existing mirrors and explicitly selected component IDs."""
    loader = runpy.run_path(str(root / 'tests/schema_review_support.py'))['load_review_yaml']
    definitions, outputs, found = [], {}, set()
    for path in sorted((root / 'hardware').rglob('definition.yml')):
        data = path.read_bytes()
        board = loader(data.decode('utf-8'))
        definitions.append({'path': path.relative_to(root).as_posix(), 'sha256': hashlib.sha256(data).hexdigest()})
        mirror = path.with_suffix('.json')
        if mirror.exists() or board['id'] in selected:
            outputs[mirror] = json.dumps(board, ensure_ascii=False, indent=2) + '\n'
        found.add(board['id'])
    if set(selected) - found:
        raise ValueError('Unknown component IDs: ' + ', '.join(sorted(set(selected) - found)))
    outputs[root / 'catalog-index.json'] = json.dumps({'algorithm': 'sha256-definition-bytes-v1', 'definitions': definitions, 'schema_version': '1.0.0-draft.1'}, indent=2) + '\n'
    pages = runpy.run_path(str(root / 'src/ysl_components/reference_pages.py'))['build_pages'](root)
    outputs.update({root / path: content for path, content in pages.items()})
    stale = []
    for path, content in outputs.items():
        if check:
            if not path.is_file() or path.read_bytes() != content.encode('utf-8'):
                stale.append(str(path.relative_to(root)))
        else:
            path.write_bytes(content.encode('utf-8'))
    if stale:
        raise SystemExit('Stale derived files: ' + ', '.join(stale))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--component', action='append', default=[])
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    refresh(ROOT, args.component, args.check)
