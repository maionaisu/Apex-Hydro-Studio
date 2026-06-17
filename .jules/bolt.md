## 2025-02-18 - Optimize GeoDataFrame iterations
**Learning:** Iterating over GeoDataFrame using `iterrows()` to access only geometry is very slow because it instantiates a Series object per row.
**Action:** Use `for geom in gdf.geometry:` when only the geometry column is required to avoid Series instantiation and achieve significant performance gains.
