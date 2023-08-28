import geopandas as gpd
import matplotlib.pyplot as plt
import cv2
import numpy as np

from config import *
from utils import *

def fill_polygons(image, df):
    """fills polygons of geometry column of a dataframe

    Args:
        image (np.array): 2d-array
        df (pd.DataFrame): dataframe, must contain geometry

    Returns:
        image: image with filled in polygons
    """
    for i, row in df.iterrows():

        if row.geometry.geom_type == 'Polygon':
            polys = [row.geometry]
        elif row.geometry.geom_type == 'MultiPolygon':
            polys = list(row.geometry.geoms)

        contour = []
        for poly in polys:
            for coord in poly.exterior.coords:
                converted = convert_coordinates(bbox_berlin, coord[1], coord[0], SIZE)
                if (all(ele >= 0 for ele in converted)):
                    contour.append(converted)

            if not contour == []:
                cv2.fillPoly(image, pts = [np.array(contour)], color =-1)
    return image

# data retrieved from osm with tags: natural=water and water=lake
lakes = gpd.read_file('data/lakes.geojson')
lakes = lakes[['name','geometry']].dropna()
# data retrieved from osm with tags: boundary=protected_area
protected_areas = gpd.read_file('data/protected_areas.geojson')
protected_areas = protected_areas[['id','name','geometry']].dropna()

image = np.zeros((SIZE,SIZE))
fill_polygons(image, protected_areas)
fill_polygons(image, lakes)

geo_map = np.array(image)
geo_map *= 0.2

