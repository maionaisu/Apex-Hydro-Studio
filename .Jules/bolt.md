## 2024-05-24 - Avoid `iterrows` for GeoDataFrame Geometry Iteration
**Learning:** When iterating over a GeoDataFrame and only the geometry column is required, avoid using `iterrows()`. It instantiates a pandas Series object for each row, causing significant overhead.
**Action:** Directly iterate over `gdf.geometry` (e.g., `for geom in gdf.geometry:`) to achieve a substantial performance boost (~93% overhead reduction).
