import matplotlib.pyplot as plt

from data_processing.generate_geo_map import geo_map
from data_processing.generate_traffic_map import traf_map
from data_processing.generate_population_map import pop_map

plt.imshow(geo_map)

plt.show()