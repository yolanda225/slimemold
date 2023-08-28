import cv2
import numpy as np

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



def fill_polygons(image, df, bbox):
    """fills polygons of geometry column of a dataframe

    Args:
        image (np.array): 2d-array
        df (pd.DataFrame): dataframe, must contain geometry
        bbox (dict): bounding box of input coordinates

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
                converted = convert_coordinates(bbox, coord[1], coord[0], len(image))
                if (all(ele >= 0 for ele in converted)):
                    contour.append(converted)

            if not contour == []:
                cv2.fillPoly(image, pts = [np.array(contour)], color =(1))
    return image

def calc_point(x, y, rad, offset):
        new_x = x+offset*np.cos(rad)
        new_y = y+offset*np.sin(rad)
        return (int(np.round(new_x)),int(np.round(new_y)))