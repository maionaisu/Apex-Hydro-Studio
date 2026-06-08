## 2024-06-08 - Optimize Single-Point Nearest Neighbor Queries
**Learning:** Building a `cKDTree` for a single-point query on large unstructured meshes introduces O(N log N) overhead, which is significantly slower than computing distances directly. Furthermore, `np.hypot` is slower than calculating the squared distance and applying `np.sqrt` only to the minimum value.
**Action:** For single-point lookups, always use vectorized squared distance (`dx**2 + dy**2`) and `np.argmin` (O(N)) instead of building a spatial index.
