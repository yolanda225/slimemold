bbox_berlin = {'maxlat': 52.6697240587, 
               'minlon': 13.0882097323, 
               'minlat': 52.3418234221, 
               'maxlon': 13.7606105539,
               }

parameters = {
    'berlin': {'area': 891.8, 'population': 3.645, 'passengers': 1.4},
    'rome' : {'area': 1285, 'population': 2.873, 'passengers': 0.819421},
    'paris': {'area': 105.4, 'population': 2.161, 'passengers': 4.1 }
}

# Slime
# Framework environment
SIZE = 1100
POPULATION = 0.02 * SIZE**2 #10% of grid area
diffK = 5 # Diffusion kernel size
decayT = 0.96 # Trail-map chemoattractant diffusion decay factor

# Agent
SA = 45 # FL and FR sensor angle from forward position
RA = 45 # Agent rotation angle
SO = 9 # Sensor offset distance

food_strength = 5