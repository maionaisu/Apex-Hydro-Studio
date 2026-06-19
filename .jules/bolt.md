## 2024-06-19 - Optimize GeoDataFrame Iteration
**Learning:** When iterating over a GeoDataFrame and only the geometry column is required, avoid using `iterrows()`. Directly iterating over `gdf.geometry` provides a massive performance boost by avoiding row-by-row Series object instantiation.
**Action:** Replace `for i, row in gdf.iterrows(): geom = row.geometry` with `for geom in gdf.geometry:` in all future GeoDataFrame geometry traversals.
