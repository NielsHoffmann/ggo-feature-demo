#!/usr/bin/env python3
from pathlib import Path
import json, math, re, sys
import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent
errors = []

def fail(msg): errors.append(msg)

def close(a,b,tol=1e-9): return math.isclose(a,b,rel_tol=tol,abs_tol=tol)

# Parse all JSON/YAML and check schemas themselves.
for p in ROOT.rglob('*'):
    if not p.is_file(): continue
    try:
        if p.suffix.lower() in ('.json','.jsonld'):
            json.loads(p.read_text(encoding='utf-8'))
        elif p.suffix.lower() in ('.yaml','.yml'):
            obj = yaml.safe_load(p.read_text(encoding='utf-8'))
            if p.name == 'schema.yaml':
                Draft202012Validator.check_schema(obj)
    except Exception as e:
        fail(f'Parse/schema error in {p.relative_to(ROOT)}: {e}')

# Metadata fields required by the current postprocessor.
required = {'name','status','dateTimeAddition','itemClass','version'}
allowed_status = {'retired','superseded','experimental','stable','under-development','invalid','reserved','submitted'}
allowed_classes = {'schema','datatype','path','parameter','header','cookie','response','api','model','requirements-class','clause','terms','references'}
seen_ids = set()
for p in ROOT.glob('_sources/**/bblock.json'):
    d = json.loads(p.read_text(encoding='utf-8'))
    missing = required - d.keys()
    if missing: fail(f'{p.relative_to(ROOT)} missing {sorted(missing)}')
    legacy = {'title','description','date','scope'} & d.keys()
    if legacy: fail(f'{p.relative_to(ROOT)} has unsupported legacy metadata {sorted(legacy)}')
    if d.get('status') not in allowed_status: fail(f'Invalid status in {p}')
    if d.get('itemClass') not in allowed_classes: fail(f'Invalid itemClass in {p}')
    if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})?$', d.get('dateTimeAddition','')):
        fail(f'Invalid dateTimeAddition in {p}')
    rel = p.parent.relative_to(ROOT / '_sources')
    ident = 'geonovum-labs.ggo.features.' + '.'.join(rel.parts)
    if ident in seen_ids: fail(f'Duplicate identifier {ident}')
    seen_ids.add(ident)
if len(seen_ids) != 4: fail(f'Expected 4 Building Blocks, found {len(seen_ids)}')

# bblocks:// reference integrity: local or known imported indicator identifiers.
known_imports = {
 'geonovum-labs.ggo.core.dwelling-weighted-score-result',
 'geonovum-labs.ggo.score.luchtkwaliteit-no2',
 'geonovum-labs.ggo.score.luchtkwaliteit-pm10'
}
for p in ROOT.glob('_sources/**/schema.yaml'):
    text = p.read_text(encoding='utf-8')
    for ref in re.findall(r'bblocks://([A-Za-z0-9._-]+)', text):
        if ref not in seen_ids and ref not in known_imports:
            fail(f'Unresolved bblocks reference {ref} in {p.relative_to(ROOT)}')

fmt = FormatChecker()
feature_schema = json.loads((ROOT/'validation/jsonfg-feature-local.schema.json').read_text())
collection_schema = json.loads((ROOT/'validation/jsonfg-featurecollection-local.schema.json').read_text())
feature_validator = Draft202012Validator(feature_schema, format_checker=fmt)
collection_validator = Draft202012Validator(collection_schema, format_checker=fmt)
no2 = json.loads((ROOT/'demo/no2/04-jsonfg-feature.json').read_text())
collection = json.loads((ROOT/'demo/no2/05-jsonfg-feature-collection.json').read_text())
for e in feature_validator.iter_errors(no2): fail('NO2 JSON-FG example: ' + e.message)
for e in collection_validator.iter_errors(collection): fail('FeatureCollection example: ' + e.message)
if no2['properties']['indicatorId'] != 'geonovum-labs.ggo.score.luchtkwaliteit-no2': fail('NO2 indicatorId mismatch')
if collection['numberReturned'] != len(collection['features']): fail('numberReturned does not match features length')
if collection['numberMatched'] < collection['numberReturned']: fail('numberMatched smaller than numberReturned')

# Arithmetic and count reconciliation.
p = no2['properties']; dist = p['dwellingDistribution']; calc = p['calculation']; classes = dist['classes']
counted = sum(c['dwellingCount'] for c in classes)
weighted = sum(c['dwellingCount'] * c['categoryWeight'] for c in classes)
if counted != dist['classifiedDwellingCount']: fail('Class counts do not reconcile with classifiedDwellingCount')
if dist['classifiedDwellingCount'] + dist['unclassifiedDwellingCount'] != dist['totalDwellingCount']: fail('Total dwelling count does not reconcile')
if not close(sum(c['share'] for c in classes), 1.0): fail('Class shares do not total 1')
if not close(weighted, calc['weightedSum']): fail('weightedSum mismatch')
exposure = weighted / dist['totalDwellingCount']
partial = 1 / exposure
score_before = partial / calc['profileReferenceFactor'] * calc['normalizationFactor']
score = min(calc['clampMaximum'], max(calc['clampMinimum'], score_before))
for name, got, expected in [
 ('weightedExposureFactor', calc['weightedExposureFactor'], exposure),
 ('inversePartialScore', calc['inversePartialScore'], partial),
 ('scoreBeforeClamp', calc['scoreBeforeClamp'], score_before),
 ('score', p['score'], score)]:
    if not close(got, expected, 1e-8): fail(f'{name} mismatch: {got} != {expected}')

# Chain object identity.
score_file = json.loads((ROOT/'demo/no2/03-dwelling-weighted-score-result.json').read_text())
if score_file != no2['properties']: fail('Score result differs from JSON-FG Feature.properties')
if collection['features'][0]['properties'] != score_file: fail('FeatureCollection properties differ from score result')

# Negative fixtures.
negative_expected = {
 'no2-missing-place.json': 'schema',
 'no2-wrong-indicator.json': 'indicator',
 'no2-count-mismatch.json': 'counts',
 'no2-direct-concentration-only.json': 'schema',
}
for name, kind in negative_expected.items():
    obj = json.loads((ROOT/'negative-tests'/name).read_text())
    rejected = bool(list(feature_validator.iter_errors(obj)))
    if kind == 'indicator': rejected = rejected or obj.get('properties',{}).get('indicatorId') != 'geonovum-labs.ggo.score.luchtkwaliteit-no2'
    if kind == 'counts':
        d = obj['properties']['dwellingDistribution']
        rejected = rejected or sum(c['dwellingCount'] for c in d['classes']) != d['classifiedDwellingCount']
    if not rejected: fail(f'Negative fixture was accepted: {name}')

# Prefix and placeholder consistency.
for p in ROOT.rglob('*'):
    if p.is_file() and p.name != 'validate.py' and p.suffix.lower() in ('.json','.jsonld','.yaml','.yml','.md','.py'):
        text = p.read_text(encoding='utf-8')
        if 'nl.provincie-utrecht.ggo' in text: fail(f'Old prefix remains in {p.relative_to(ROOT)}')

if errors:
    print('VALIDATION FAILED')
    for e in errors: print('-', e)
    sys.exit(1)
print('VALIDATION PASSED')
print(f'- {len(seen_ids)} Building Blocks')
print('- metadata uses current OGC field names')
print('- JSON-FG NO2 feature and FeatureCollection validated')
print('- dwelling counts and score arithmetic reconciled')
print('- 4 negative fixtures rejected as expected')
