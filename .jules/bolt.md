## 2024-06-18 - GeoDataFrame Iteration Optimization
**Learning:** When iterating over a GeoDataFrame and only the geometry column is required, avoid using iterrows(). Directly iterating over gdf.geometry provides a massive performance boost (measured up to ~60x faster) by avoiding row-by-row Series object instantiation.
**Action:** Always iterate directly over the geometry column (e.g., `for geom in gdf.geometry:`) instead of using `iterrows()` when processing geometries.
