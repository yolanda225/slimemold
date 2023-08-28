"""An agent occupies a single discrete location in the environment, corresponding to a single pixel of a digitized image. Each agent is typically initialized at a randomly
chosen unoccupied and habitable location and with a random orientation"""

from utils import *
import random

class Agent:
    def __init__(self, location, orientation):
        self.location = location
        self.orientation = orientation

    def move(self, data_map, trail_map):
        curr_x = self.location[0]
        curr_y = self.location[1]

        # determine next location by orientation
        (x, y) = calc_point(curr_x, curr_y, np.deg2rad(self.orientation), 1)

        # if next location is available, move there
        if Agent.is_inside_biggest_circle(data_map, x ,y):
            if data_map.grid[x][y] == 0:
                data_map.grid[self.location] = 0
                data_map.grid[x][y] = 1
                self.location = (x,y)
                self._deposit_trail(trail_map)
                return
        self.orientation = random.randint(0,360)
        return
    
    def _deposit_trail(self, trail_map):
        trail_map.grid[self.location] = 0.5


    def sense(self, trail_map, sensor_angle, rotation_angle, offset, conditional_map=[]):
        initial_angle = np.deg2rad(self.orientation)
        sensor_angle = np.deg2rad(sensor_angle)
        x = self.location[0]
        y = self.location[1]

        # calculate location of sensors
        sensor_front = calc_point(x, y, initial_angle, offset)
        sensor_left = calc_point(x, y, initial_angle-sensor_angle, offset)
        sensor_right = calc_point(x, y, initial_angle+sensor_angle, offset)

        # sample trail map values left front and right
        f = self.sample_trail(trail_map.grid, sensor_front)
        fl = self.sample_trail(trail_map.grid, sensor_left)
        fr = self.sample_trail(trail_map.grid, sensor_right)

        if not conditional_map==[]:
            if random.random() < 0.1:
                f += self.sample_trail(conditional_map, sensor_front)
                fl += self.sample_trail(conditional_map, sensor_left)
                fr += self.sample_trail(conditional_map, sensor_right)

        self._rotate(f, fl, fr, rotation_angle)
        return
        
    def _rotate(self, f, fl, fr, ra):
        # rotate depending on values
        if (f>fl) and (f>fr):
            return
        elif (f<fl) and (f<fr):
            self.orientation += ra*random.choice((-1, 1))
        elif (fl<fr):
            self.orientation += ra
        elif (fr<fl):
            self.orientation -= ra
        else: 
            return
  
    def sample_trail(self, map, sensor):
        size = len(map)
        if sensor[0] < size and sensor[1] < size:
            return map[sensor]
        return 0
    
    def is_inside_biggest_circle(data_map, x, y, other_radius=0):
        if x >= len(data_map.grid) or y >= len(data_map.grid):
            return False
        return data_map.environment[(x,y)] == 1