class FoodSources:
    def __init__(self, locations):
        self.locations = locations

    def apply(self, trail_map, strength=9):
        for location in self.locations:
            trail_map.grid[location] = strength
