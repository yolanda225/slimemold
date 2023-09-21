# Slime Mold

Biological network formation serves as an inspiration for transportation networks. One organism that is known to create efficient networks is the slime mold. This work uses a slime
mold simulation to create an optimized Berlin metro network by letting the slime mold sim-
ulation connect the metro stations in an efficient manner. Conditional Planning is applied by
including the factors population, traffic, and, geography into the model. The additional infor-
mation ensures a better adaptation of the network to the specific environment. The resulting
networks are evaluated and compared to the original metro network.

![Animated GIF](animations/simulation_allnodes.gif)

## How to run the simulation:

- clone repository and install requirements 
```bash
$ pip install -r requirements.txt
```

- navigate to the simulation.py file and specify which combination of stations to use, if to include conditional factors, etc. 

- execute the file, which will save the simulation as gif and the final image in 'animations' 

- if a conversion of the network image to a graph is desired, the path to the image should be entered in 'image_to_graph.ipynb' and the code cells executed

## Structure of the project:

![Alt Text](docs/architecture.png)








