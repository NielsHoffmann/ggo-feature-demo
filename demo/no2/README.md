# NO2 end-to-end fixture chain

1. SensorThings contour Observations (`01-...`)
2. count of dwellings per concentration class (`02-...`)
3. dwelling-weighted GGO score result (`03-...`)
4. the same result as JSON-FG `Feature.properties` (`04-...`)
5. OGC API Features / JSON-FG items response (`05-...`)

The score-result object in step 3 is byte-for-byte equal, after JSON parsing, to
the `properties` object in step 4 and the first feature's `properties` in step 5.
