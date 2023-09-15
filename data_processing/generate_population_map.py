import pandas as pd
import numpy as np
import cv2

from config import SIZE, bbox_berlin

def convert_coordinates(bbox, lat, lon, img_size):
    """convert coordinates of bounding box to image coordinates

    Args:
        bbox (dict): bounding box of input coordinates
        lat (float): latitude
        lon (float): longitude
        img_size (int): image width/height

    Returns:
        (int, int): image coordinates
    """
    lat_range = bbox['maxlat'] - bbox['minlat']
    lon_range = bbox['maxlon'] - bbox['minlon']

    x_scaling_factor = img_size/lat_range
    y_scaling_factor = img_size/lon_range

    x = (lat-bbox['minlat']) * x_scaling_factor
    y = (lon-bbox['minlon']) * y_scaling_factor
    return (int(img_size-x),int(y)) 


df = pd.read_excel('data/population_analysis.xlsx')

image = np.zeros((SIZE,SIZE))
for i, row in df.iterrows():
    coords = convert_coordinates(bbox_berlin, row.lat, row.lon, SIZE)
    if coords[0] < SIZE and coords[1] < SIZE:
        image[coords] = row['E/km2']

pop_map = cv2.GaussianBlur(image,(101,101),0)
min_value = np.min(pop_map)
max_value = np.max(pop_map)

# Rescale the image pixel values to be between 0 and 1
pop_map = (pop_map - min_value) / (max_value - min_value)
pop_map *= 0.5