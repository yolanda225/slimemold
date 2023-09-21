import cv2
import numpy as np
from scipy.spatial import distance
from config import *

def calc_point(x, y, rad, offset):
        new_x = x+offset*np.cos(rad)
        new_y = y+offset*np.sin(rad)
        return (int(np.round(new_x)),int(np.round(new_y)))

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
    return (int(y),int(img_size-x)) 

def reverse_convert_coordinates(bbox, x, y, img_size):
    """convert image coordinates to coordinates of bounding box

    Args:
        bbox (dict): bounding box of input coordinates
        x (int): x-coordinate in the image
        y (int): y-coordinate in the image
        img_size (int): image width/height

    Returns:
        (float, float): latitude and longitude
    """
    lat_range = bbox['maxlat'] - bbox['minlat']
    lon_range = bbox['maxlon'] - bbox['minlon']

    x_scaling_factor = lat_range / img_size
    y_scaling_factor = lon_range / img_size

    lat = x * x_scaling_factor + bbox['minlat']
    lon = (img_size - y) * y_scaling_factor + bbox['minlon']
    return [lat, lon]

def derive_points(env_map, num):
    """derive points from high desity areas of an environment map

    Args:
        env_map (int[][]): _description_
        num (int): number of points

    Returns:
        int,int []: coordinates of derived points
    """
    density_threshold = np.max(env_map)/6 
    high_density_areas = np.where(env_map > density_threshold)
    high_density_points = list(zip(high_density_areas[1], high_density_areas[0]))
    representative_points = {}

    # define a distance threshold for point selection
    distance_threshold = 60

    # iterate through high-density points and store one point per area
    for point in high_density_points:
        x, y = point
        if env_map[y, x] not in representative_points or env_map[y, x] > np.all(representative_points[env_map[y, x]]):
            point_is_close = False
            for selected_point in representative_points.values():
                if distance.euclidean(point, selected_point) < distance_threshold:
                    point_is_close = True
                    break
            
            if not point_is_close:
                representative_points[env_map[y, x]] = point

    sorted_points = sorted(representative_points.values(), key=lambda p: env_map[p[1], p[0]], reverse=True)
    selected_points = sorted_points[:num]
    selected_points = [x for x in selected_points if x != []]
    return selected_points