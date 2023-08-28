import numpy as np
import random
from .agent import Agent


class DataMap:
    def __init__(self, size, num_agents):
        self.grid = self._create_grid(size, num_agents)
        self.agent_list = self._create_agent_list()
        self.environment = self.init_environment()

    def _create_grid(self, size, num_agents):
        n_row = int(num_agents/size)
        rest = int(num_agents%size)
        grid = np.zeros((size, size))
        # insert agents
        grid[:][:n_row] = 1
        if rest>0:
            grid[:rest][n_row+1] = 1
        # distribute agents randomly
        grid_split = np.hsplit(grid,size)
        for column in grid_split:
            np.random.shuffle(column)
        grid = np.concatenate(grid_split,axis=1)
        return grid
    
    def _create_agent_list(self):
        agent_list = []
        for i, cell in np.ndenumerate(self.grid):
            if cell == 1:
                agent_list.append(Agent(i, random.randint(0,360)))
        return agent_list
    
    def clear_outer_parameter(self, geo_map, other_radius=0):
        for i, cell in np.ndenumerate(self.grid):
            x = i[0]
            y = i[1]
            if cell == 1:
                if self.environment[(x,y)]==0:
                    self.grid[i] = 0
        self.agent_list = self._create_agent_list()

    def init_environment(self, other_radius=0):
        size = len(self.grid)
        self.environment = np.zeros((size, size))
        center = radius = size/2
        if not other_radius == 0 : radius = other_radius
        for x in range(size):
            for y in range(size):
                distance=((x-center)**2 + (y-center)**2)**0.5
                if distance<radius:
                    self.environment[x][y] = 1
