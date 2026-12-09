# GGO JSON-FG Feature Demo Register v0.4.0

This register is the JSON-FG companion to the dwelling-weighted GGO indicator
register. It addresses the gap where the indicator register contained the
calculation chain but no concrete JSON-FG delivery example.

## Included Building Blocks

| Identifier | Purpose |
|---|---|
| `geonovum-labs.ggo.features.core.dwelling-weighted-score-feature` | Generic JSON-FG Feature whose `properties` are a `geonovum-labs.ggo.core.dwelling-weighted-score-result`. |
| `geonovum-labs.ggo.features.score.luchtkwaliteit-no2` | NO2 JSON-FG profile using the imported dwelling-weighted NO2 score. |
| `geonovum-labs.ggo.features.score.luchtkwaliteit-pm10` | PM10 JSON-FG profile; its included values remain explicitly illustrative until the PM10 weights are fixed. |
| `geonovum-labs.ggo.features.api.dwelling-weighted-score-feature-collection` | OGC API Features / JSON-FG FeatureCollection for the score features. |

## Reproducible NO2 example

The example uses 100 synthetic dwellings distributed over four concentration
classes. It carries the exact intermediate values from the indicator result into
`Feature.properties`:

```text
weightedSum = 25×3 + 25×3.16 + 25×3.75 + 25×5 = 372.75
weightedExposureFactor = 372.75 / 100 = 3.7275
inversePartialScore = 1 / 3.7275 = 0.2682763246
score = min(10, inversePartialScore / 0.2 × 6) = 8.0482897384
```

The profile reference factor `0.2` is marked `illustrative`; it is not presented
as a formally adopted GGO parameter.

## Configure the indicator-register import

The default import is a placeholder. Point it to the published `register.json`
of the indicator register and set the public base URL for this feature register:

```bash
python configure-register.py \
  --indicator-register https://your.example/ggo/build/register.json \
  --base-url https://your.example/ggo-feature-demo
```

## Validate locally

```bash
python -m pip install -r requirements-validation.txt
python validate.py
```

The validator checks metadata field names required by the current OGC Building
Blocks postprocessor, JSON/YAML syntax, schema structure, local example schemas,
the NO2 arithmetic, reference integrity, negative fixtures, and ZIP-ready file
layout. The final publication check remains a build with the official OGC
Building Blocks postprocessor after the real import URL is configured.

## JSON-FG representation

Each score feature contains:

- `type: Feature` and a stable `id`;
- JSON-FG conformance declarations;
- `place` in EPSG:28992 and a WGS 84 `geometry` fallback;
- `coordRefSys`, `time`, `featureType`, and `featureSchema`;
- the complete imported dwelling-weighted score result directly in `properties`;
- provenance links to the SensorThings contour observations and the dwelling dataset.

All geometries, dwelling counts, observations, and score values in this package
are synthetic demonstration data.
