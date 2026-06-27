## 2024-06-27 - [GeoDataFrame Iteration Optimization]
**Learning:** [For single-column access (e.g., geometry) in large GeoDataFrames, using `iterrows()` is extremely slow because it creates a pandas Series for every row. Iterating directly over `gdf.geometry` avoids Series instantiation and provides massive performance boosts (~60x faster).]
**Action:** [Always iterate directly over columns (like `gdf.geometry`) when processing GeoDataFrame data, completely avoiding `iterrows()` unless row-wise object manipulation is strictly required.]
