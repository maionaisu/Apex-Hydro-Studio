## 2026-06-10 - GeoDataFrame Iteration Overhead
**Learning:** When iterating over a GeoDataFrame and only the geometry column is required, using `iterrows()` introduces a significant ~93% overhead due to row-by-row Series object instantiation.
**Action:** Avoid `iterrows()` in such cases and directly iterate over the geometry column (e.g., `for geom in gdf.geometry:`).
