import matplotlib.pyplot as plt
import os
import pandas as pd

folder_path = os.path.join(os.getcwd(),'slime_results')

costs = []
efficiencies = []

# loop through files in the folder
for filename in os.listdir(folder_path):
    if filename.startswith('score'):
        file_path = os.path.join(folder_path, filename)

        # read content of the files
        with open(file_path, 'r') as file:
            content = file.read()

        for line in content.split('\n'):
            if line:
                key, value = line.split(':')
                if key == 'Total cost':
                    costs.append(float(value.strip()))
                if key == 'E':
                    efficiencies.append(float(value.strip()))

plt.xlabel('Cost')
plt.ylabel('Efficiency')
plt.scatter(125.55, 0.16, color='red', marker='o', label='Original')
plt.scatter(costs, efficiencies, color='black', marker='s', label='Slime')

plt.legend() 
plt.savefig('slime_results/scatter_plot.png')
plt.show()