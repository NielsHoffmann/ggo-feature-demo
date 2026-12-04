# Changelog

## 0.3 — 2026-12-04

- Voorbeelden gesynchroniseerd met de SensorThings-gebaseerde GGO-keten 0.4.
- NO₂- en PM10-scores zijn reproduceerbaar uit `ogc.api.sta.Observation`.
- SensorThings-herkomst blijft aanwezig in `properties.observations`.
- Integratie-fixtures voor alle vier ketenstappen toegevoegd.
- Lokale GGO-schemafixtures bijgewerkt; de JSON-FG Feature-structuur zelf blijft ongewijzigd.

## 0.2 — 2026-12-04

- Prefix gemigreerd naar `geonovum-labs.ggo.features.` en GGO-importverwijzingen naar `geonovum-labs.ggo.*`.
- GeoJSON-voorbeelden vervangen door JSON-FG 1.0-voorbeelden.
- `place`, `coordRefSys`, `time`, `featureType`, `featureSchema` en root-`conformsTo` toegevoegd.
- Native voorbeeldgeometrieën toegevoegd in RD New met WGS 84-fallbackgeometrieën.
- OGC API Features-mediatype gewijzigd in `application/vnd.ogc.fg+json`.
- JSON-LD-context en lokale validatie uitgebreid voor JSON-FG.
