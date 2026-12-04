# GGO-scorefeatures in JSON-FG voor OGC API Features

JSON-FG- en OGC API Features-profielen die GGO-scoreblokken uit een afzonderlijk register hergebruiken.

Demonstratieregister met een generieke GGO-scorefeature, NO2- en PM10-profielen, een JSON-FG FeatureCollection-respons en JSON-LD-semantiek.

## Building Blocks

### `geonovum-labs.ggo.features.core.score-feature` — GGO-score als JSON-FG Feature

**Type:** schema

JSON-FG Feature met native geometrie, WGS 84 fallback, temporele informatie en een geïmporteerd generiek GGO-score-resultaat.

### `geonovum-labs.ggo.features.score.luchtkwaliteit-no2` — Luchtkwaliteit – NO₂ als JSON-FG Feature

**Type:** schema

JSON-FG/OGC API Feature met het geïmporteerde GGO-scoreblok Luchtkwaliteit – NO₂.

### `geonovum-labs.ggo.features.score.luchtkwaliteit-pm10` — Luchtkwaliteit – PM10 als JSON-FG Feature

**Type:** schema

JSON-FG/OGC API Feature met het geïmporteerde GGO-scoreblok Luchtkwaliteit – PM10.

