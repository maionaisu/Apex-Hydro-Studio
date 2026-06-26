## 2024-05-24 - GeoDataFrame Iteration Optimization
**Learning:** When iterating over a GeoDataFrame and only the geometry column is required, using `iterrows()` is extremely slow because it instantiates a Series object for every row. Directly iterating over `gdf.geometry` provides a massive performance boost (measured up to ~60x faster).
**Action:** Always iterate directly over `.geometry` (or specific columns) instead of using `iterrows()` when full row data isn't needed.
