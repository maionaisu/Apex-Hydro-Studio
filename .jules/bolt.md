## 2025-03-02 - Avoid GeoDataFrame.iterrows when only geometry is needed
**Learning:** For performance, avoid using `.iterrows()` on a GeoDataFrame when only the geometry column is needed. Iterating over `.iterrows()` instantiates a Series object row-by-row, introducing massive O(N) overhead.
**Action:** Always iterate directly over the `.geometry` attribute (`for geom in gdf.geometry:`) which avoids this overhead and yields up to ~60x faster iterations.
