## 2025-03-04 - [GeoDataFrame Geometry Iteration Avoids Pandas Row Serialization]
**Learning:** For situations where we only need the geometries of a GeoDataFrame, using `for _, row in gdf.iterrows(): geom = row.geometry` has massive overhead since pandas generates a full `Series` object for every single row.
**Action:** When you just need to access geometries natively, iterate over the `geometry` property directly using `for geom in gdf.geometry:`. This reduces row overhead iteration significantly (around ~93%).
