from pathlib import Path
import sys

if len(sys.argv) != 2 or not sys.argv[1].startswith(('https://','http://')):
    raise SystemExit('Gebruik: python configure-import.py https://host/pad/build/register.json')
p = Path(__file__).with_name('bblocks-config.yaml')
text = p.read_text(encoding='utf-8')
old = 'https://example.org/ggo-ogc-building-block-register/build/register.json'
if old not in text:
    raise SystemExit('De voorbeeld-URL is niet meer aanwezig; pas bblocks-config.yaml handmatig aan.')
p.write_text(text.replace(old, sys.argv[1]), encoding='utf-8')
print(f'GGO-import ingesteld op {sys.argv[1]}')
