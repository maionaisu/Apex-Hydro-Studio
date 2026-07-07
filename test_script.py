import geopandas as gpd
from shapely.geometry import Polygon

p1 = Polygon([(0, 0), (1, 0), (1, 1)])
p2 = Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])
gdf = gpd.GeoDataFrame(geometry=[p1, p2])

for geom in gdf.geometry:
    print(geom.geom_type)
