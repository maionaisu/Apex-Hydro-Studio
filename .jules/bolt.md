## 2025-02-27 - [GeoDataFrame Iteration Performance]
**Learning:** When iterating over a GeoDataFrame and only the geometry column is required, using `iterrows()` is a major bottleneck due to row-by-row Series object instantiation. Directly iterating over `gdf.geometry` provides a massive performance boost (measured ~60x faster).
**Action:** Always avoid `iterrows()` when only geometries are needed; use `for geom in gdf.geometry:` directly.
