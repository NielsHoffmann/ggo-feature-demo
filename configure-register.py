#!/usr/bin/env python3
import argparse
from pathlib import Path

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description='Configure the GGO indicator import and publication base URL.')
parser.add_argument('--indicator-register', required=True, help='Published indicator register.json URL')
parser.add_argument('--base-url', required=True, help='Public base URL for this feature-demo register')
args = parser.parse_args()

replacements = {
    'https://nielshoffmann.github.io/ggo-feature-demo': args.indicator_register.rstrip('/'),
    'https://nielshoffmann.github.io/ggo-feature-demo': args.base_url.rstrip('/'),
}
changed = 0
for path in root.rglob('*'):
    if not path.is_file() or path.suffix.lower() not in {'.yaml','.yml','.json','.jsonld','.md','.py'}:
        continue
    text = path.read_text(encoding='utf-8')
    new = text
    for old, value in replacements.items():
        new = new.replace(old, value)
    if new != text:
        path.write_text(new, encoding='utf-8')
        changed += 1
print(f'Configured {changed} files.')
