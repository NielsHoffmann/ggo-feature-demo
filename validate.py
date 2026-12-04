from pathlib import Path
from copy import deepcopy
import json, sys, yaml
from jsonschema import Draft202012Validator, FormatChecker

root = Path(__file__).resolve().parent
prefix = 'geonovum-labs.ggo.features.'
CORE = 'http://www.opengis.net/spec/json-fg-1/1.0/conf/core'
TYPES = 'http://www.opengis.net/spec/json-fg-1/1.0/conf/types-schemas'
API = 'http://www.opengis.net/spec/json-fg-1/1.0/conf/api'
errors, schemas, blocks = [], {}, {}

# Parse every JSON/YAML source and inventory building blocks.
for p in list(root.rglob('*.json')) + list(root.rglob('*.jsonld')):
    try: json.loads(p.read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'{p}: ongeldige JSON: {e}')
for p in list(root.rglob('*.yaml')) + list(root.rglob('*.yml')):
    try: yaml.safe_load(p.read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'{p}: ongeldige YAML: {e}')

for b in root.glob('_sources/**/bblock.json'):
    meta = json.loads(b.read_text(encoding='utf-8'))
    missing = [k for k in ['name','abstract','status','dateTimeAddition','itemClass','version','dateOfLastChange','scope','tags'] if k not in meta]
    if missing: errors.append(f'{b}: ontbrekend {missing}')
    rel = b.parent.relative_to(root / '_sources')
    bid = prefix + '.'.join(rel.parts)
    if bid in blocks: errors.append(f'dubbel building-blockidentifier: {bid}')
    blocks[bid] = b.parent
for y in root.glob('_sources/**/schema.yaml'):
    schema = yaml.safe_load(y.read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    rel = y.parent.relative_to(root / '_sources')
    schemas[prefix + '.'.join(rel.parts)] = schema

# Exact imported/local fixtures used by this demonstration.
for uri, path in {
    'https://schemas.opengis.net/json-fg/conformsto.json': root/'vendor/json-fg/conformsto.json',
    'https://schemas.opengis.net/json-fg/feature.json': root/'vendor/json-fg/feature.json',
    'https://schemas.opengis.net/json-fg/featurecollection.json': root/'vendor/json-fg/featurecollection.json',
    'geonovum-labs.ggo.core.score-result': root/'vendor/ggo-register/_sources/core/score-result/schema.yaml',
    'geonovum-labs.ggo.score.luchtkwaliteit-no2': root/'vendor/ggo-register/_sources/score/luchtkwaliteit-no2/schema.yaml',
    'geonovum-labs.ggo.score.luchtkwaliteit-pm10': root/'vendor/ggo-register/_sources/score/luchtkwaliteit-pm10/schema.yaml',
}.items():
    schemas[uri] = json.loads(path.read_text(encoding='utf-8')) if path.suffix == '.json' else yaml.safe_load(path.read_text(encoding='utf-8'))

def refs(node):
    if isinstance(node, dict):
        if isinstance(node.get('$ref'), str): yield node['$ref']
        for v in node.values(): yield from refs(v)
    elif isinstance(node, list):
        for v in node: yield from refs(v)

def ref_key(ref):
    return ref[10:] if ref.startswith('bblocks://') else ref

def resolve(node, stack=()):
    if isinstance(node, dict):
        ref = node.get('$ref')
        if isinstance(ref, str):
            key = ref_key(ref)
            if key in schemas:
                if key in stack: raise ValueError('circulaire ref: ' + ' -> '.join(stack + (key,)))
                resolved = resolve(deepcopy(schemas[key]), stack + (key,))
                siblings = {k:v for k,v in node.items() if k != '$ref'}
                return {'allOf':[resolved, resolve(siblings, stack)]} if siblings else resolved
        return {k:resolve(v, stack) for k,v in node.items()}
    if isinstance(node, list): return [resolve(v, stack) for v in node]
    return node

for bid, schema in schemas.items():
    Draft202012Validator.check_schema(schema)
for bid, schema in {k:v for k,v in schemas.items() if k.startswith(prefix)}.items():
    for ref in refs(schema):
        key = ref_key(ref)
        if (ref.startswith('bblocks://') or ref.startswith('https://schemas.opengis.net/json-fg/')) and key not in schemas:
            errors.append(f'{bid}: onoplosbare ref {ref}')

def jsonfg_checks(inst, path, root_document=True):
    if not isinstance(inst, dict): return
    if root_document:
        conf = inst.get('conformsTo')
        if not isinstance(conf, list) or CORE not in conf:
            errors.append(f'{path}: root mist JSON-FG core in conformsTo')
    if inst.get('type') == 'Feature':
        if inst.get('place') is None: errors.append(f'{path}: JSON-FG Feature mist place')
        if not inst.get('coordRefSys') and root_document: errors.append(f'{path}: zelfstandig Feature mist coordRefSys')
        if inst.get('place') == inst.get('geometry') and inst.get('place') is not None:
            errors.append(f'{path}: place en geometry mogen geen identieke representatie zijn')
        if inst.get('featureType') and root_document and TYPES not in inst.get('conformsTo', []):
            errors.append(f'{path}: featureType/featureSchema gebruikt zonder types-schemas-conformiteit')
    elif inst.get('type') == 'FeatureCollection':
        if API not in inst.get('conformsTo', []): errors.append(f'{path}: OGC API-respons mist JSON-FG api-conformiteit')
        if inst.get('numberReturned') != len(inst.get('features', [])):
            errors.append(f'{path}: numberReturned komt niet overeen met aantal features')
        for i, feat in enumerate(inst.get('features', [])):
            if 'conformsTo' in feat: errors.append(f'{path}: geneste feature {i} bevat conformsTo; alleen root toegestaan')
            if feat.get('place') is None: errors.append(f'{path}: geneste feature {i} mist place')
            if feat.get('place') == feat.get('geometry') and feat.get('place') is not None:
                errors.append(f'{path}: place en geometry van feature {i} zijn identiek')

valid_count = invalid_count = 0
for ex in root.glob('_sources/**/example.json'):
    if ex.parent.name == 'tests':
        continue
    rel = ex.parent.relative_to(root/'_sources')
    bid = prefix + '.'.join(rel.parts)
    inst = json.loads(ex.read_text(encoding='utf-8'))
    found = list(Draft202012Validator(resolve(deepcopy(schemas[bid])), format_checker=FormatChecker()).iter_errors(inst))
    if found: errors.extend(f'{ex}: {e.json_path}: {e.message}' for e in found)
    else:
        valid_count += 1
        jsonfg_checks(inst, ex)
for ex in root.glob('_sources/**/tests/*.json'):
    rel = ex.parent.parent.relative_to(root/'_sources')
    bid = prefix + '.'.join(rel.parts)
    inst = json.loads(ex.read_text(encoding='utf-8'))
    found = list(Draft202012Validator(resolve(deepcopy(schemas[bid])), format_checker=FormatChecker()).iter_errors(inst))
    expected_fail = ex.name.endswith('-fail.json')
    if expected_fail and not found: errors.append(f'{ex}: verwacht ongeldig maar valideerde')
    elif not expected_fail and found: errors.extend(f'{ex}: {e.json_path}: {e.message}' for e in found)
    elif expected_fail: invalid_count += 1
    else:
        valid_count += 1
        jsonfg_checks(inst, ex)
for ex in root.glob('_sources/**/examples.yaml'):
    data = yaml.safe_load(ex.read_text(encoding='utf-8'))
    if not data.get('examples'): errors.append(f'{ex}: geen examples')
for ctx in root.glob('_sources/**/context.jsonld'):
    data = json.loads(ctx.read_text(encoding='utf-8'))
    if '@context' not in data: errors.append(f'{ctx}: @context ontbreekt')

# Prefix migration must be complete. The GeoJSON vocabulary remains valid for the compatibility members.
for p in root.rglob('*'):
    if p.is_file() and p.name != 'validate.py' and p.suffix.lower() in {'.json','.jsonld','.yaml','.yml','.md','.py','.ttl'}:
        if 'nl.provincie-utrecht.ggo' in p.read_text(encoding='utf-8'):
            errors.append(f'{p}: oude prefix aangetroffen')

# Semantic uplift smoke test.
try:
    import rdflib
    g = rdflib.Graph()
    g.parse(root/'semantic/no2-feature-with-combined-context.jsonld', format='json-ld')
    if len(g) < 15: errors.append(f'semantische uplift leverde onverwacht weinig triples op: {len(g)}')
    (root/'semantic/no2-feature-preview.ttl').write_text(g.serialize(format='turtle'), encoding='utf-8')
except ImportError:
    print('WAARSCHUWING: rdflib niet aanwezig; JSON-LD uplift-smoketest overgeslagen.')
except Exception as e:
    errors.append(f'JSON-LD uplift mislukt: {e}')

if errors:
    print('\n'.join(errors)); sys.exit(1)
print(f'OK: {len(blocks)} building blocks; {valid_count} geldige voorbeelden/tests; {invalid_count} verwachte negatieve tests; prefix, JSON-FG, imports, schema-compositie en JSON-LD gecontroleerd.')
