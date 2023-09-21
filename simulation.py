from tqdm import tqdm
import matplotlib.image as mpimg
from PIL import Image
import datetime
import os
import random
import pickle
import warnings
warnings.filterwarnings("ignore")

from data_processing.generate_population_map import pop_map
from data_processing.generate_traffic_map import traf_map
from data_processing.generate_geo_map import geo_map
from utils import *
from metro_extraction import positions_intersection, pos
from config import *
from slime.agent import Agent
from slime.data_map import DataMap
from slime.trail_map import TrailMap
from slime.food import FoodSources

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
    return (int(img_size-x),int(y)) #try switching x and y

def select_random_percent(dictionary, percent):
    """select a given share of random stations

    Args:
        dictionary (dict): dictionary of stations
        percent (float): share of random stations

    Returns:
        dict: dictionary of stations
    """
    random.seed(4)
    items = list(dictionary.items())
    random.shuffle(items)
    num_to_select = int(len(items) * percent)
    selected_items = items[:num_to_select]
    selected_dict = dict(selected_items)
    return selected_dict

def create_nodes(num_derived_nodes, intersection=True, percent_random=0):
    """create the starting points for the slime mold simulation

    Args:
        num_derived_nodes (int): number of derived points from conditional maps
        intersection (bool, optional): if to use only intersections from Berlins metro network. Defaults to True.
        percent_random (float, optional): share of random stations. Defaults to 0.

    Returns:
        dict: dictionary of starting points for the slime mold simulation
    """
    converted_nodes = []
    randoms = {}
    if percent_random > 0:
        randoms = select_random_percent(pos, percent_random)

    if intersection: 
        positions = positions_intersection
        positions.update(randoms)
    else: 
        positions = pos
        if percent_random > 0:
            positions = randoms
        
    for p in positions.values():
        converted_nodes.append(convert_coordinates(bbox_berlin, p[1], p[0], SIZE))
    all_nodes = converted_nodes + derive_points(pop_map,int(num_derived_nodes*0.75)) + derive_points(traf_map, int(num_derived_nodes*0.25))
    nodes_zoomed = [(x-150,y-150) for (x,y) in all_nodes]
    return nodes_zoomed

def remove_restricted_nodes(nodes, conditional_map):
    """remove nodes that lay in restricted areas of conditional map

    Args:
        nodes (dict): dictionary of stations
        conditional_map (float[][]): map that includes population density, traffic congestion and geographical restrictions of Berlin

    Returns:
        dict: dictionary of station locations
    """
    for node in nodes:
        if conditional_map[node] < 0:
            nodes.remove(node)
    return nodes

def combine_maps(maps):
    return sum(maps)[150:950,150:950] # zoom in for better network formation


def initialize(nodes):
    """initialize the slime mold simulation

    Args:
        nodes (dict): dictionary of starting points for the slime mold simulation behaving as food sources

    Returns:
        TrailMap: map that stores slime mold trails
        DataMap: map that stores slime mold agent positions
        FoodSources: food locations
    """
    data_map = DataMap(SIZE, POPULATION)
    trail_map = TrailMap(SIZE)
    food = FoodSources(nodes)

    trail_map.grid = trail_map.grid[150:950,150:950]
    data_map.grid = data_map.grid[150:950,150:950]
    food.apply(trail_map, food_strength)
    trail_map.diffuse(diffK)
    data_map.init_environment()
    data_map.clear_outer_parameter(geo_map)
    return trail_map, data_map, food

def step(trail_map, data_map, food, iterations, conditional_maps=[]):
    """one step of evolving slime mold

    Args:
        trail_map (TrailMap): map that stores slime mold trails
        data_map (DataMap): map that stores slime mold agent positions
        food (FoodSources): food locations
        iterations (int): number of iterations
        conditional_maps (float[][], optional): map that includes population density, traffic congestion and geographical restrictions of Berlin. Defaults to [].

    Returns:
        float[][]: map of slime mold trails
    """
    for i in range(iterations):
        food.apply(trail_map, food_strength)
        trail_map.diffuse(diffK)
        trail_map.decay(decayT)
        # sensor stage
        for agent in data_map.agent_list:
            agent.sense(trail_map, SA, RA, SO, conditional_maps)
        # motor stage
        for agent in data_map.agent_list:
            agent.move(data_map, trail_map)
    return trail_map.grid

def save_animation(ims, data_map, trail_map, food, use_conditional_maps, use_intersections, num_derived_nodes, percent_random_nodes):
    """saves animation, final image and parameters to folder 'animations'

    Args:
        ims (float[][][]): array of trail map images
        trail_map (TrailMap): map that stores slime mold trails
        data_map (DataMap): map that stores slime mold agent positions
        food (FoodSources): food locations
        use_conditional_maps (bool): if to influence slime mold simulation with conditional maps
        use_intersections (bool): if to use only intersections from Berlins metro network
        num_derived_nodes (int): number of derived points from conditional maps
        percent_random_nodes (float): share of random stations
    """
    time = str(datetime.datetime.now())[:19]
    file_path= os.path.join("animations", f"{time}")
    # save gif and resulting image
    images = [Image.fromarray(np.uint8(frame*255)) for frame in ims]
    images[0].save(file_path+'.gif', save_all=True, append_images=images[1:], loop=0, duration=100)  
    mpimg.imsave(file_path+'.jpeg',trail_map.grid, cmap='gray')
    with open(file_path, 'w') as fout :
        fout.write(f"{time} : \ndecay:{decayT},\nfood:{food_strength},\ndiffK:{diffK},\npopulation:{POPULATION},\nconditional:{use_conditional_maps},\nintersections:{use_intersections},\nnum derived nodes:{num_derived_nodes},\npercent random:{percent_random_nodes}\n")
    state = {"trail_map": trail_map, "data_map": data_map, "food": food, "ims": ims}
    with open(file_path+"pickled_state.pkl", "wb") as f:
        pickle.dump(state, f)

if __name__ == "__main__" :

    # parameters
    use_conditional_maps = True
    use_intersections = True
    num_derived_nodes = 20
    percent_random_nodes = 0

    # if starting from pickled state enter path
    pickle_file = 'animations/pickled_state_time.pkl'

    nodes = create_nodes(num_derived_nodes, use_intersections, percent_random_nodes)
    if use_conditional_maps:
        conditional_maps = combine_maps([geo_map, traf_map, pop_map])
        nodes = remove_restricted_nodes(nodes, conditional_maps)
    else:
        conditional_maps = []

    if os.path.exists(pickle_file):
        # load pickled state if available
        with open(pickle_file, "rb") as f:
            state = pickle.load(f)
        trail_map, data_map, food, ims = state["trail_map"], state["data_map"], state["food"], state["ims"]
        print("continuing from pickled state")
    else:
        # initialize if no pickled state found
        trail_map, data_map, food = initialize(nodes)
        ims = []

    # append images to gif
    iterations = 10
    with tqdm(total=iterations) as pbar:
        for i in range(iterations):
            im = step(trail_map, data_map, food, 4, conditional_maps)
            ims.append(im)
            pbar.update(1)

    save_animation(ims, data_map, trail_map, food, use_conditional_maps, use_intersections, num_derived_nodes, percent_random_nodes)
    