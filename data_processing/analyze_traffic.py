import pandas as pd
import glob
import os
import overpass

# read files
path = "data/detector_data/"
all_files = glob.glob(os.path.join(path, "*.csv"))
df = pd.concat((pd.read_csv(f, sep=';') for f in all_files), ignore_index=True)

# filter data
df = df[['mq_name','q_kfz_mq_hr', 'v_kfz_mq_hr']]

# mean data
df_mean = df.groupby('mq_name').mean()

# merge with base data
base_data = pd.read_excel('data/Stammdaten_Verkehrsdetektion_2022_07_20.xlsx')
base_data = base_data[['MQ_KURZNAME', 'STRASSE', 'RICHTUNG', 'LÄNGE (WGS84)', 'BREITE (WGS84)']].drop_duplicates()

traffic = df_mean.merge(base_data, left_index=True, right_on='MQ_KURZNAME')

# obtain speed limits from osm
api = overpass.API()
maxspeeds = {}

for street in traffic['STRASSE'].unique():
    response = api.get(f'way["name"="{street}"]')
    if response.features == []:
        print(f'empty response for {street}')
        continue
    properties = response['features'][0]['properties']
    if 'maxspeed' in properties:
        maxspeeds[street] = properties['maxspeed']
    else:
        print(f'no maxspeed found for {street}')

maxspeed_df = pd.DataFrame.from_dict(maxspeeds,orient='index',
                       columns=['maxspeed'])
maxspeed_traffic = maxspeed_df.merge(traffic, left_index=True, right_on='STRASSE')

maxspeed_traffic['maxspeed'] = maxspeed_traffic['maxspeed'].astype('float')
maxspeed_traffic['v_kfz_mq_hr'] = maxspeed_traffic['v_kfz_mq_hr'].astype('float')
congested_areas = maxspeed_traffic[maxspeed_traffic['maxspeed'] - maxspeed_traffic['v_kfz_mq_hr'] > 10]
congested_areas['speed_difference'] = congested_areas['maxspeed'] - congested_areas['v_kfz_mq_hr']
# write to file
congested_areas.to_excel('data/traffic_analysis.xlsx')