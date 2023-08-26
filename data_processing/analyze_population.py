import pandas as pd
from geopy.geocoders import Nominatim


# create a Nominatim object
geolocator = Nominatim(user_agent="population map")

# read files
lor = pd.read_excel('data/population/lor_nutzung_isu5_2015.xlsx',skiprows=14,usecols = "A:C", names=['RaumId', 'Name', 'Größe']).dropna()
population_num = pd.read_csv('data/population/EWR202012E_Matrix.csv',sep=';')
population_num = population_num[['RAUMID','E_E']]
# process data
lor['RaumId']= lor['RaumId'].astype('Int32')
lor['Name'] = lor['Name'].str.replace('ä', 'ae')
lor['Name'] = lor['Name'].str.replace('ü', 'ue')
lor['Name'] = lor['Name'].str.replace('ö', 'oe')
lor['Name'] = lor['Name'].str.replace('ẞ', 'ss')
# merge
df = population_num.merge(lor, left_on='RAUMID',right_on='RaumId')
# get coordinates from osm
df['location'] = df.Name.apply(lambda name: geolocator.geocode("{}, Berlin".format(name)))
df['lat'] = df['location'].apply(lambda x: x.latitude if not(x == None) else None)
df['lon'] = df['location'].apply(lambda x: x.longitude if not(x == None) else None)
df = df.dropna()
df['E/km2'] = df['E_E']/(df['Größe']/1000**2)
df['E/km2'].mean
#write to file
df.to_excel('data/population_analysis.xlsx')