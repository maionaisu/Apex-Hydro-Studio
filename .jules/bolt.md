## 2024-05-24 - Optimize GeoDataFrame Geometry Iteration
**Learning:** Iterating over a GeoDataFrame using `iterrows()` when only the geometry is needed is highly inefficient due to row-by-row Series object instantiation. Directly iterating over `gdf.geometry` provides a massive performance boost (measured up to ~60x faster).
**Action:** Avoid `iterrows()` for geometry-only operations in GeoDataFrames. Always use `for geom in gdf.geometry:` instead.
