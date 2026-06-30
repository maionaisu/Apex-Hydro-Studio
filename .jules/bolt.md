## 2024-05-15 - Avoid iterrows() on GeoDataFrames
**Learning:** Iterating over a GeoDataFrame with `iterrows()` and extracting `row.geometry` is extremely slow because it instantiates a Pandas Series for every row. Directly iterating over `gdf.geometry` provides a massive performance boost (measured up to ~60x faster).
**Action:** When only the geometry column is required in a loop over a GeoDataFrame, always use `for geom in gdf.geometry:` instead of `iterrows()`.
