## 2024-05-24 - Optimize GeoDataFrame iteration
**Learning:** When iterating over a GeoDataFrame and only the geometry column is required, avoid using `iterrows()`. Directly iterating over `gdf.geometry` provides a massive performance boost (measured up to ~60x faster) by avoiding row-by-row Series object instantiation.
**Action:** Always use `for geom in gdf.geometry:` instead of `for index, row in gdf.iterrows(): geom = row.geometry` when only geometries are needed.
