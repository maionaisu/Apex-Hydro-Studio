## 2025-02-15 - [GeoDataFrame iteration optimization]
**Learning:** Using `iterrows()` on a GeoDataFrame is extremely slow when only the geometry column is needed. Row-by-row Series object instantiation creates massive overhead.
**Action:** Directly iterate over `gdf.geometry` instead of `gdf.iterrows()` to avoid Series creation and gain up to a ~60x performance boost.