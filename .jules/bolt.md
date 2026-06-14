## 2025-02-25 - [Iterating GeoDataFrames without row instantiation]
**Learning:** [Iterating over a GeoDataFrame and only extracting the geometry column using iterrows() incurs significant overhead (~93% overhead reduction measured) because a Series object is instantiated for every row.]
**Action:** [When only geometry data is needed, iterate directly over gdf.geometry (e.g. `for geom in gdf.geometry:`) instead of using `iterrows()`.]
