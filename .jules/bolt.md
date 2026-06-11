## 2025-02-23 - Avoid cKDTree for Single-Point Queries
**Learning:** Building a `scipy.spatial.cKDTree` has an O(N log N) overhead, which is significantly slower than calculating the squared distance directly and using `np.argmin` (O(N)) when performing a single-point nearest neighbor query on large unstructured meshes.
**Action:** Always use squared distance `(dx**2 + dy**2)` and `np.argmin` for single queries. Reserve `cKDTree` for cases where multiple queries will be performed against the same fixed tree.
