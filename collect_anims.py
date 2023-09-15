import os
import pandas as pd

# Define the folder containing your files
folder_path = os.path.join(os.getcwd(),'animations2/stuff')

# Initialize an empty list to store data
data_list = []

# Loop through files in the folder
for filename in os.listdir(folder_path):
    # Check if the file has a name with a date format
    if len(filename) == 19:
        file_path = os.path.join(folder_path, filename)

        # Read the content of the file
        with open(file_path, 'r') as file:
            content = file.read()

        # Parse the content into a dictionary
        data = {}
        for line in content.split('\n')[1:]:
            if line:
                key, value = line.split(':')
                data[key.strip()] = value.strip()
        print(data)
        # Add the date to the data
        data['date'] = filename

        # Append the data to the list
        data_list.append(data)

# Create a DataFrame from the list of dictionaries
df = pd.DataFrame(data_list)

# Reorder the columns
column_order = ['date', 'decay', 'food', 'diffK', 'population', 'conditional', 'intersections', 'num derived nodes', 'percent random']
df = df[column_order]

#df['date'] = pd.to_datetime(df['date'])
df.sort_values(by='date', ascending=True, inplace=True)

# Save the DataFrame to a CSV file
df.to_excel('collected_anims.xlsx', index=False)
