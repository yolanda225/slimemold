import geopandas as gpd

bbox_berlin = {'maxlat': 52.6697240587, 
               'minlon': 13.0882097323, 
               'minlat': 52.3418234221, 
               'maxlon': 13.7606105539,
               }

# convert to image size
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
    return (int(x),int(img_size-y)) 



metro = gpd.read_file('data/berlin_metro.geojson')
metro = metro[['id','geometry','name']]
edges = metro[metro['id'].str.contains("way")]


nodes = metro[metro['id'].str.contains("node")] # 208 stations
nodes.dropna(subset = ['name'], inplace=True)
nodes.drop_duplicates(subset = ['name'], inplace = True)

converted_nodes = []
for _, node in nodes.iterrows():
    x = node['geometry'].x
    y = node['geometry'].y
    converted_nodes.append(convert_coordinates(bbox_berlin, y, x, 400))

print(converted_nodes)

