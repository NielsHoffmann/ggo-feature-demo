# GGO-scorefeatures in JSON-FG — tweede OGC Building Blocks-register

Release 0.3 importeert de SensorThings-herleidbare scoreblokken uit GGO-register 0.4 en combineert ze met **JSON-FG 1.0**, OGC API Features en semantische annotatie.

## Building blocks

| Identifier | Doel |
|---|---|
| `geonovum-labs.ggo.features.core.score-feature` | Generieke JSON-FG Feature met een GGO-score-resultaat |
| `geonovum-labs.ggo.features.score.luchtkwaliteit-no2` | JSON-FG-profiel voor de NO₂-indicator |
| `geonovum-labs.ggo.features.score.luchtkwaliteit-pm10` | JSON-FG-profiel voor de PM10-indicator |
| `geonovum-labs.ggo.features.api.score-feature-collection` | JSON-FG FeatureCollection voor een OGC API Features items-respons |

## Prefix en imports

Het register gebruikt `identifier-prefix: geonovum-labs.ggo.features.` en verwijst naar `geonovum-labs.ggo.core.score-result` en de twee indicatorspecifieke scoreblokken. Stel de gepubliceerde import-URL in met:

```bash
python configure-import.py https://jouw-host/pad/build/register.json
```

## JSON-FG-profiel

De voorbeelden volgen JSON-FG 1.0:

- `conformsTo` op het rootobject;
- `place` in RD New (EPSG:28992);
- `geometry` als WGS 84-fallback voor GeoJSON-clients;
- `coordRefSys`, `time`, `featureType` en `featureSchema`;
- mediatype `application/vnd.ogc.fg+json` voor de items-respons.

De schema's refereren aan de normatieve OGC JSON-FG-schema's op `https://schemas.opengis.net/json-fg/`. De compacte fixtures onder `vendor/json-fg/` zijn uitsluitend bedoeld voor deterministische lokale validatie.

## Semantische annotatie

De JSON-LD-context koppelt de JSON-FG-leden aan GeoSPARQL, Dublin Core, PROV-O en de GGO-vocabulaire. `place` is de primaire geometrie; `geometry` wordt als fallbackgeometrie onderscheiden.

## Reproduceerbare SensorThings-keten

De voorbeelden onder `properties.observations` bevatten nu `staObservationId`, self-link, `phenomenonTime`, `resultTime`, Datastream- en FeatureOfInterest-links, classificatieregel en deelscore. Onder `integration/sensorthings-chain/` staan de vier stappen van Observation tot JSON-FG Feature.

## Voorbeelddata

Alle geometrieën, concentraties, scores, bronvermeldingen en identifiers zijn synthetisch en niet geschikt voor besluitvorming. De `featureSchema`-URL's onder `example.org` zijn placeholders; vervang ze na publicatie door de echte schema-URL's.

## Valideren

```bash
python -m pip install -r requirements.txt
python validate.py
```

## Ontwerpbronnen

- [OGC Features and Geometries JSON 1.0](https://docs.ogc.org/is/21-045r1/21-045r1.html)
- [Normatieve JSON-FG-schema's](https://schemas.opengis.net/json-fg/)
- [OGC Building Blocks — schemahergebruik en profilering](https://ogcincubator.github.io/bblocks-docs/create/schema)
- [OGC Building Blocks — semantic uplift](https://ogcincubator.github.io/bblocks-docs/create/semantic-uplift)
