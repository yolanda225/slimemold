import pandas as pd
import numpy as np
import cv2

from config import *
from utils import convert_coordinates

# read file
congested_areas = pd.read_excel('data/traffic_analysis.xlsx')

image = np.zeros((SIZE,SIZE))
for i, row in congested_areas.iterrows():
    coords = convert_coordinates(bbox_berlin, row['BREITE (WGS84)'], row['LÄNGE (WGS84)'], SIZE)
    image[coords] = row['speed_difference']

traf_map = cv2.GaussianBlur(image,(121,121),0)

min_value = np.min(traf_map)
max_value = np.max(traf_map)

# Rescale the image pixel values to be between 0 and 1
traf_map = (traf_map - min_value) / (max_value - min_value)
traf_map += 0.02