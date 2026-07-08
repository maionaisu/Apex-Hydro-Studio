## 2025-02-20 - GeoDataFrame Iteration Optimization
**Learning:** Iterating over a GeoDataFrame using `iterrows()` is incredibly slow because it instantiates a Series object for every single row. When only the geometry is needed, directly iterating over the geometry column (e.g., `for geom in gdf.geometry:`) provides a massive performance boost (measured up to ~60x faster).
**Action:** Never use `iterrows()` on a GeoDataFrame if only the `geometry` (or a single specific column) is required. Always iterate over the specific series/column directly.
