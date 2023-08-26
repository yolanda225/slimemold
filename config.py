bbox_berlin = {'maxlat': 52.6697240587, 
               'minlon': 13.0882097323, 
               'minlat': 52.3418234221, 
               'maxlon': 13.7606105539,
               }

# Framework environment
SIZE = 1100

POPULATION = 0.04 * SIZE**2 #10% of grid area
diffK = 3 # Diffusion kernel size
decayT = 0.3 # Trail-map chemoattractant diffusion decay factor

# Agent
SA = 45 # FL and FR sensor angle from forward position
RA = 45 # Agent rotation angle
SO = 9 # Sensor offset distance
food_strength = 15