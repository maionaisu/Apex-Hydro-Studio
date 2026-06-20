## 2024-12-14 - cKDTree Overhead on Single Point Query
**Learning:** Building a `scipy.spatial.cKDTree` for a single-point nearest neighbor query on large unstructured meshes introduces massive O(N log N) construction overhead, making it significantly slower than a direct array calculation.
**Action:** For single nearest-neighbor queries across large arrays, calculate the squared distance `(dx**2 + dy**2)` directly and use `np.argmin` (O(N)), avoiding `cKDTree` construction and expensive `np.hypot` calculations.
