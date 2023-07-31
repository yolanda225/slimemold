import geopandas as gpd
import numpy as np
import matplotlib.pyplot as plt

from utils import fill_polygons
from config import SIZE, bbox_berlin

lakes = gpd.read_file('data/lakes.geojson')
lakes = lakes[['name','geometry']].dropna()

protected_areas = gpd.read_file('data/protected_areas.geojson')
protected_areas = protected_areas[['id','name','geometry']].dropna()

image = np.zeros((SIZE,SIZE))
fill_polygons(image, protected_areas, bbox_berlin)
fill_polygons(image, lakes, bbox_berlin)

print(np.unique(image))
plt.imshow(np.array(image))
plt.show()