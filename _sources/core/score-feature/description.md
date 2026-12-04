# GGO-score als JSON-FG Feature

Dit blok combineert het generieke GGO-score-resultaat met **OGC Features and Geometries JSON (JSON-FG) 1.0**. Het profiel gebruikt:

- `place` voor de native geometrie in RD New (EPSG:28992);
- `geometry` voor de WGS 84-fallback voor GeoJSON-clients;
- `coordRefSys` voor de CRS-identificatie;
- `time` voor het rekentijdstip;
- `featureType` en `featureSchema` voor expliciete typering;
- `properties` voor het volledige geïmporteerde GGO-score-resultaat.

Een zelfstandig JSON-FG-document bevat `conformsTo`. Binnen een FeatureCollection staat deze verklaring alleen op het rootobject, zoals JSON-FG voorschrijft.
