## 2025-02-18 - Avoid iterrows() on GeoDataFrames
**Learning:** When iterating over a GeoDataFrame and only the geometry column is required, using `iterrows()` is extremely slow due to row-by-row Series object instantiation.
**Action:** Directly iterate over `gdf.geometry` instead, which avoids this overhead and is significantly faster.
