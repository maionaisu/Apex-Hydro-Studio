## 2026-07-03 - Optimize GeoDataFrame Iteration
**Learning:** For iterating over GeoDataFrame, avoiding `iterrows()` when only geometry is needed provides massive performance boosts (up to ~60x faster).
**Action:** Always iterate directly over `.geometry` (e.g., `for geom in gdf.geometry:`) instead of using `.iterrows()`.
