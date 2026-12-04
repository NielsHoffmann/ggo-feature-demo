
# Luchtkwaliteit – NO₂ als JSON-FG Feature (Schema)

`geonovum-labs.ggo.features.score.luchtkwaliteit-no2` *v0.3*

JSON-FG/OGC API Feature met het geïmporteerde GGO-scoreblok Luchtkwaliteit – NO₂.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

# Luchtkwaliteit – NO₂ als JSON-FG Feature

Dit blok profileert `geonovum-labs.ggo.features.core.score-feature` en specialiseert `properties` met `geonovum-labs.ggo.score.luchtkwaliteit-no2`.

Het voorbeeld bevat naast het GGO-resultaat een native RD New-polygoon in `place`, een WGS 84-fallback in `geometry`, `time`, `featureType` en `featureSchema`. Alle waarden en geometrieën zijn synthetisch.

## Examples

### Synthetische NO₂-scorefeature in JSON-FG
JSON-FG 1.0-voorbeeld voor schema-validatie en semantische uplift; niet voor besluitvorming.
#### json
```json
{
  "type": "Feature",
  "id": "urn:example:ggo:feature:no2-001",
  "conformsTo": [
    "http://www.opengis.net/spec/json-fg-1/1.0/conf/core",
    "http://www.opengis.net/spec/json-fg-1/1.0/conf/types-schemas"
  ],
  "featureType": "GGO_NO2Score",
  "featureSchema": "https://example.org/schemas/ggo/luchtkwaliteit-no2-score-feature",
  "time": {
    "timestamp": "2026-12-04T10:30:00Z"
  },
  "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/28992",
  "place": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          135659.487,
          455786.498
        ],
        [
          136344.825,
          455783.883
        ],
        [
          136347.743,
          456562.694
        ],
        [
          135662.513,
          456565.309
        ],
        [
          135659.487,
          455786.498
        ]
      ]
    ]
  },
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          5.105,
          52.09
        ],
        [
          5.115,
          52.09
        ],
        [
          5.115,
          52.097
        ],
        [
          5.105,
          52.097
        ],
        [
          5.105,
          52.09
        ]
      ]
    ]
  },
  "properties": {
    "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
    "resultType": "score",
    "theme": "lucht",
    "healthFunction": "bescherming",
    "projectAreaId": "urn:example:ggo:plangebied:no2-001",
    "areaType": "buiten-centrum",
    "score": 8.0,
    "qualityLevel": "basis",
    "calculatedAt": "2026-12-04T11:00:00Z",
    "method": "GGO-classificatie: som(aantal × deelscore) / som(aantal), begrensd op 0–10; regels herleidbaar via observations[].classificationRule.",
    "observations": [
      {
        "observationId": "no2-observation-1",
        "staObservationId": "no2-observation-1",
        "staSelfLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)",
        "phenomenonTime": "2026-12-04T10:30:00Z",
        "resultTime": "2026-12-04T10:35:00Z",
        "datastreamId": "no2-jaargemiddelde",
        "datastreamLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)/Datastream",
        "featureOfInterestLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)/FeatureOfInterest",
        "metric": "jaargemiddelde NO₂",
        "value": 18.5,
        "unit": "µg/m³",
        "unitDefinition": "https://qudt.org/vocab/unit/MicroGM-PER-M3",
        "class": "10-20",
        "count": 1,
        "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-no2-10-20",
        "partialScore": 8
      }
    ],
    "sourceData": [
      {
        "title": "Synthetische SensorThings Observation voor de GGO-featuredemo",
        "version": "0.4",
        "retrievedAt": "2026-12-04T11:00:00Z"
      }
    ],
    "scenario": "feature-demo",
    "remarks": "Niet gebruiken voor besluitvorming."
  }
}

```

#### jsonld
```jsonld
{
  "@context": "http://localhost:9090/register/build-local/annotated/ggo/features/score/luchtkwaliteit-no2/context.jsonld",
  "type": "Feature",
  "id": "urn:example:ggo:feature:no2-001",
  "conformsTo": [
    "http://www.opengis.net/spec/json-fg-1/1.0/conf/core",
    "http://www.opengis.net/spec/json-fg-1/1.0/conf/types-schemas"
  ],
  "featureType": "GGO_NO2Score",
  "featureSchema": "https://example.org/schemas/ggo/luchtkwaliteit-no2-score-feature",
  "time": {
    "timestamp": "2026-12-04T10:30:00Z"
  },
  "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/28992",
  "place": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          135659.487,
          455786.498
        ],
        [
          136344.825,
          455783.883
        ],
        [
          136347.743,
          456562.694
        ],
        [
          135662.513,
          456565.309
        ],
        [
          135659.487,
          455786.498
        ]
      ]
    ]
  },
  "geometry": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          5.105,
          52.09
        ],
        [
          5.115,
          52.09
        ],
        [
          5.115,
          52.097
        ],
        [
          5.105,
          52.097
        ],
        [
          5.105,
          52.09
        ]
      ]
    ]
  },
  "properties": {
    "indicator": "geonovum-labs.ggo.score.luchtkwaliteit-no2",
    "resultType": "score",
    "theme": "lucht",
    "healthFunction": "bescherming",
    "projectAreaId": "urn:example:ggo:plangebied:no2-001",
    "areaType": "buiten-centrum",
    "score": 8.0,
    "qualityLevel": "basis",
    "calculatedAt": "2026-12-04T11:00:00Z",
    "method": "GGO-classificatie: som(aantal \u00d7 deelscore) / som(aantal), begrensd op 0\u201310; regels herleidbaar via observations[].classificationRule.",
    "observations": [
      {
        "observationId": "no2-observation-1",
        "staObservationId": "no2-observation-1",
        "staSelfLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)",
        "phenomenonTime": "2026-12-04T10:30:00Z",
        "resultTime": "2026-12-04T10:35:00Z",
        "datastreamId": "no2-jaargemiddelde",
        "datastreamLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)/Datastream",
        "featureOfInterestLink": "https://example.org/v1.1/Observations(%27no2-observation-1%27)/FeatureOfInterest",
        "metric": "jaargemiddelde NO\u2082",
        "value": 18.5,
        "unit": "\u00b5g/m\u00b3",
        "unitDefinition": "https://qudt.org/vocab/unit/MicroGM-PER-M3",
        "class": "10-20",
        "count": 1,
        "classificationRule": "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-no2-10-20",
        "partialScore": 8
      }
    ],
    "sourceData": [
      {
        "title": "Synthetische SensorThings Observation voor de GGO-featuredemo",
        "version": "0.4",
        "retrievedAt": "2026-12-04T11:00:00Z"
      }
    ],
    "scenario": "feature-demo",
    "remarks": "Niet gebruiken voor besluitvorming."
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix ggo: <https://data.provincie-utrecht.nl/def/ggo#> .
@prefix ns1: <http://qudt.org/schema/qudt/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix sosa: <http://www.w3.org/ns/sosa/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<urn:example:ggo:feature:no2-001> a geojson:Feature ;
    dct:conformsTo <http://www.opengis.net/spec/json-fg-1/1.0/conf/core>,
        <http://www.opengis.net/spec/json-fg-1/1.0/conf/types-schemas> ;
    dct:temporal "{\"timestamp\":\"2026-12-04T10:30:00Z\"}"^^rdf:JSON ;
    dct:type "GGO_NO2Score" ;
    geo:hasGeometry "{\"coordinates\":[[[135659.487,455786.498],[136344.825,455783.883],[136347.743,456562.694],[135662.513,456565.309],[135659.487,455786.498]]],\"type\":\"Polygon\"}"^^rdf:JSON ;
    geo:hasSpatialReferenceSystem <http://www.opengis.net/def/crs/EPSG/0/28992> ;
    rdfs:isDefinedBy <https://example.org/schemas/ggo/luchtkwaliteit-no2-score-feature> ;
    ggo:fallbackGeometry "{\"coordinates\":[[[5.105,52.09],[5.115,52.09],[5.115,52.097],[5.105,52.097],[5.105,52.09]]],\"type\":\"Polygon\"}"^^rdf:JSON ;
    ggo:scoreResult [ ggo:areaType "buiten-centrum" ;
            ggo:calculatedAt "2026-12-04T11:00:00Z" ;
            ggo:healthFunction "bescherming" ;
            ggo:indicator "geonovum-labs.ggo.score.luchtkwaliteit-no2" ;
            ggo:method "GGO-classificatie: som(aantal × deelscore) / som(aantal), begrensd op 0–10; regels herleidbaar via observations[].classificationRule." ;
            ggo:observations [ ns1:unit <https://qudt.org/vocab/unit/MicroGM-PER-M3> ;
                    sosa:hasFeatureOfInterest <https://example.org/v1.1/Observations(%27no2-observation-1%27)/FeatureOfInterest> ;
                    sosa:phenomenonTime "2026-12-04T10:30:00Z" ;
                    sosa:resultTime "2026-12-04T10:35:00Z" ;
                    ggo:classificationRule "https://geo.provincie-utrecht.nl/Publiek/GGO/2.%20Technische%20beschrijving.html#luchtkwaliteit-no2-10-20" ;
                    ggo:datastreamId "no2-jaargemiddelde" ;
                    ggo:datastreamLink <https://example.org/v1.1/Observations(%27no2-observation-1%27)/Datastream> ;
                    ggo:observationId "no2-observation-1" ;
                    ggo:partialScore 8 ;
                    ggo:staObservationId "no2-observation-1" ;
                    ggo:staSelfLink <https://example.org/v1.1/Observations(%27no2-observation-1%27)> ] ;
            ggo:projectAreaId "urn:example:ggo:plangebied:no2-001" ;
            ggo:qualityLevel "basis" ;
            ggo:remarks "Niet gebruiken voor besluitvorming." ;
            ggo:resultType "score" ;
            ggo:scenario "feature-demo" ;
            ggo:score 8e+00 ;
            ggo:sourceData [ ] ;
            ggo:theme "lucht" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: "Luchtkwaliteit \u2013 NO\u2082 als JSON-FG Feature"
description: "Verbindt een JSON-FG Feature met het ge\xEFmporteerde indicatorschema
  geonovum-labs.ggo.score.luchtkwaliteit-no2."
allOf:
- $ref: http://localhost:9090/register/build-local/annotated/ggo/features/core/score-feature/schema.yaml
- type: object
  properties:
    featureType:
      const: GGO_NO2Score
      x-jsonld-id: http://purl.org/dc/terms/type
    properties:
      $ref: https://nielshoffmann.github.io/ggo-register/build/annotated/ggo/score/luchtkwaliteit-no2/schema.yaml
      x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#scoreResult
x-jsonld-extra-terms:
  id: '@id'
  type: '@type'
  Feature: https://purl.org/geojson/vocab#Feature
  FeatureCollection: https://purl.org/geojson/vocab#FeatureCollection
  conformsTo:
    x-jsonld-id: http://purl.org/dc/terms/conformsTo
    x-jsonld-type: '@id'
    x-jsonld-container: '@set'
  geometry:
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#fallbackGeometry
    x-jsonld-type: '@json'
  place:
    x-jsonld-id: http://www.opengis.net/ont/geosparql#hasGeometry
    x-jsonld-type: '@json'
  coordRefSys:
    x-jsonld-id: http://www.opengis.net/ont/geosparql#hasSpatialReferenceSystem
    x-jsonld-type: '@id'
  time:
    x-jsonld-id: http://purl.org/dc/terms/temporal
    x-jsonld-type: '@json'
  featureSchema:
    x-jsonld-id: http://www.w3.org/2000/01/rdf-schema#isDefinedBy
    x-jsonld-type: '@id'
  features:
    x-jsonld-id: https://purl.org/geojson/vocab#features
    x-jsonld-container: '@set'
  bbox:
    x-jsonld-id: https://purl.org/geojson/vocab#bbox
    x-jsonld-type: '@json'
  links:
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#links
    x-jsonld-container: '@set'
    x-jsonld-context:
      href:
        '@id': https://data.provincie-utrecht.nl/def/ggo#href
        '@type': '@id'
      rel: https://data.provincie-utrecht.nl/def/ggo#rel
      type: https://data.provincie-utrecht.nl/def/ggo#mediaType
      title: http://purl.org/dc/terms/title
      hreflang: http://purl.org/dc/terms/language
  timeStamp:
    x-jsonld-id: http://www.w3.org/ns/prov#generatedAtTime
    x-jsonld-type: http://www.w3.org/2001/XMLSchema#dateTime
  numberMatched:
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#numberMatched
    x-jsonld-type: http://www.w3.org/2001/XMLSchema#integer
  numberReturned:
    x-jsonld-id: https://data.provincie-utrecht.nl/def/ggo#numberReturned
    x-jsonld-type: http://www.w3.org/2001/XMLSchema#integer
x-jsonld-prefixes:
  geojson: https://purl.org/geojson/vocab#
  dct: http://purl.org/dc/terms/
  ggo: https://data.provincie-utrecht.nl/def/ggo#
  geo: http://www.opengis.net/ont/geosparql#
  rdfs: http://www.w3.org/2000/01/rdf-schema#
  prov: http://www.w3.org/ns/prov#
  xsd: http://www.w3.org/2001/XMLSchema#
x-bblocks-metadata:
  itemIdentifier: geonovum-labs.ggo.features.score.luchtkwaliteit-no2
  register: http://localhost:9090/register/build-local/register.json
  version: '0.3'
  dateOfLastChange: '2026-12-04'

```

Links to the schema:

* YAML version: [schema.yaml](http://localhost:9090/register/build-local/annotated/ggo/features/score/luchtkwaliteit-no2/schema.json)
* JSON version: [schema.json](http://localhost:9090/register/build-local/annotated/ggo/features/score/luchtkwaliteit-no2/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "type": "@type",
    "id": "@id",
    "featureType": "dct:type",
    "featureSchema": {
      "@id": "rdfs:isDefinedBy",
      "@type": "@id"
    },
    "time": {
      "@id": "dct:temporal",
      "@type": "@json"
    },
    "coordRefSys": {
      "@id": "geo:hasSpatialReferenceSystem",
      "@type": "@id"
    },
    "place": {
      "@id": "geo:hasGeometry",
      "@type": "@json"
    },
    "geometry": {
      "@id": "ggo:fallbackGeometry",
      "@type": "@json"
    },
    "properties": {
      "@context": {
        "indicator": "ggo:indicator",
        "resultType": "ggo:resultType",
        "theme": "ggo:theme",
        "healthFunction": "ggo:healthFunction",
        "projectAreaId": "ggo:projectAreaId",
        "areaType": "ggo:areaType",
        "scenario": "ggo:scenario",
        "score": "ggo:score",
        "qualityLevel": "ggo:qualityLevel",
        "calculatedAt": "ggo:calculatedAt",
        "method": "ggo:method",
        "observations": {
          "@context": {
            "observationId": "ggo:observationId",
            "classificationRule": "ggo:classificationRule",
            "partialScore": "ggo:partialScore",
            "staObservationId": "ggo:staObservationId",
            "staSelfLink": {
              "@id": "ggo:staSelfLink",
              "@type": "@id"
            },
            "phenomenonTime": "http://www.w3.org/ns/sosa/phenomenonTime",
            "resultTime": "http://www.w3.org/ns/sosa/resultTime",
            "datastreamId": "ggo:datastreamId",
            "datastreamLink": {
              "@id": "ggo:datastreamLink",
              "@type": "@id"
            },
            "featureOfInterestLink": {
              "@id": "http://www.w3.org/ns/sosa/hasFeatureOfInterest",
              "@type": "@id"
            },
            "unitDefinition": {
              "@id": "http://qudt.org/schema/qudt/unit",
              "@type": "@id"
            }
          },
          "@id": "ggo:observations"
        },
        "sourceData": "ggo:sourceData",
        "remarks": "ggo:remarks"
      },
      "@id": "ggo:scoreResult"
    },
    "conformsTo": {
      "@id": "dct:conformsTo",
      "@type": "@id",
      "@container": "@set"
    },
    "Feature": "geojson:Feature",
    "FeatureCollection": "geojson:FeatureCollection",
    "features": {
      "@id": "geojson:features",
      "@container": "@set"
    },
    "bbox": {
      "@id": "geojson:bbox",
      "@type": "@json"
    },
    "links": {
      "@id": "ggo:links",
      "@container": "@set",
      "@context": {
        "href": {
          "@id": "ggo:href",
          "@type": "@id"
        },
        "rel": "ggo:rel",
        "type": "ggo:mediaType",
        "title": "dct:title",
        "hreflang": "dct:language"
      }
    },
    "timeStamp": {
      "@id": "prov:generatedAtTime",
      "@type": "xsd:dateTime"
    },
    "numberMatched": {
      "@id": "ggo:numberMatched",
      "@type": "xsd:integer"
    },
    "numberReturned": {
      "@id": "ggo:numberReturned",
      "@type": "xsd:integer"
    },
    "geojson": "https://purl.org/geojson/vocab#",
    "dct": "http://purl.org/dc/terms/",
    "ggo": "https://data.provincie-utrecht.nl/def/ggo#",
    "geo": "http://www.opengis.net/ont/geosparql#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "prov": "http://www.w3.org/ns/prov#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](http://localhost:9090/register/build-local/annotated/ggo/features/score/luchtkwaliteit-no2/context.jsonld)


# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/NielsHoffmann/ggo-feature-demo](https://github.com/NielsHoffmann/ggo-feature-demo)
* Path: `_sources/score/luchtkwaliteit-no2`

