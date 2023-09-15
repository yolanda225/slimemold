import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import distance
from config import *

from data_processing.generate_geo_map import geo_map
from data_processing.generate_traffic_map import traf_map
from data_processing.generate_population_map import pop_map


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

    # Iterate through high-density points and store one point per area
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

