## 2024-06-16 - Optimize GeoDataFrame Iteration
**Learning:** Iterating through a GeoDataFrame using `iterrows()` when only the geometry column is required causes severe performance overhead due to row-by-row Series object instantiation. Directly iterating over `gdf.geometry` provides an immense performance boost (measured at over 60x faster).
**Action:** Replace `for _, row in gdf.iterrows(): geom = row.geometry` with `for geom in gdf.geometry:` wherever applicable when only the geometry is needed.
