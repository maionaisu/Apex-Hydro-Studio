## 2024-06-07 - Avoid iterrows() for GeoDataFrame geometry iteration
**Learning:** Iterating through a GeoDataFrame using `iterrows()` when only the geometry column is required causes massive overhead (~93% measured) due to creating a Pandas Series object per row.
**Action:** Always iterate directly over the geometry property (e.g., `for geom in gdf.geometry:`) when full row access is unnecessary.
