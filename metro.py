import momepy
import numpy as np
import geopandas as gpd
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

path = 'data/metros/gtfs_berlin/'

routes = pd.read_csv(path+'routes.txt')
if 'rome' in path:
    routes = routes[routes['agency_id'] == 'OP1']
    routes = routes[routes['route_short_name'].str.startswith('ME')]
if 'paris' in path:
    routes = routes[routes['route_short_name'].isin(map(str,range(17)))]
if 'berlin' in path:
    routes = routes[routes['route_type'] == 400]

trips = pd.read_csv(path+'trips.txt')
trips = routes.merge(trips, left_on='route_id', right_on='route_id')

stop_times = pd.read_csv(path+'stop_times.txt')
ubahn = trips.merge(stop_times, left_on='trip_id', right_on='trip_id')

lines = []
for u in ubahn['route_short_name'].unique():
    line = ubahn[ubahn['route_short_name']== u].reset_index()
    max_id = int(line[['stop_sequence']].idxmax())
    start = max_id - line['stop_sequence'][max_id] 
    max_line = line[start:max_id]
    lines.append(max_line)

lines_df = pd.concat(lines)

stops = pd.read_csv(path+'stops.txt')
stops = stops[['stop_id','stop_name','stop_lat', 'stop_lon']]
metro_lines = lines_df.merge(stops, right_on='stop_id', left_on='stop_id',how='left')
metro_lines = metro_lines[['route_short_name', 'stop_name', 'stop_lat', 'stop_lon']]

edges = []
for (i, row), (i2, row2) in zip(metro_lines.iterrows(), metro_lines[1:].iterrows()):
    if row['route_short_name'] == row2['route_short_name']:
        edges.append((row['stop_name'],row2['stop_name']))


G = nx.Graph()
G.add_nodes_from(metro_lines['stop_name'].unique())
G.add_edges_from(edges)

pos = {}
for n in G.nodes:
    mask = metro_lines['stop_name'] == n
    lon = metro_lines[mask]['stop_lon'].to_numpy()[0]
    lat = metro_lines[mask]['stop_lat'].to_numpy()[0]
    pos[n] = [lon,lat]

import networkx as nx
import matplotlib.pyplot as plt


# Get positions of nodes with one or three or more edges
positions_with_one_edge = {node: position for node, position in pos.items() if G.degree(node) == 1}
positions_intersection = {node: position for node, position in pos.items() if G.degree(node) >= 3}

positions_intersection.update(positions_with_one_edge)



"""fig = plt.figure(figsize=(10, 7))
nx.draw(G, pos, 

        node_color='C1', 
        node_shape='s', 
        node_size=12, 
        with_labels=False)

plt.show()"""