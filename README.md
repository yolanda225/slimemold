# SlimeMold

## Steps

#### Process data

- geographical: lakes, .. (osm)
- traffic (Verkehrsdetektion)
- population distribution: https://daten.berlin.de/datensaetze/einwohnerdichte-2022-umweltatlas-wfs 
Planungsräume und Größe
https://www.berlin.de/sen/sbw/stadtdaten/stadtwissen/sozialraumorientierte-planungsgrundlagen/lebensweltlich-orientierte-raeume/
'Flächennutzung der Planungsräume 2015'
https://www.govdata.de/daten/-/details/einwohnerinnen-und-einwohner-in-berlin-in-lor-planungsraumen-am-31-12-2020

- s-bahn (osm)

- bahn https://www.vbb.de/vbb-services/api-open-data/datensaetze/

-paris metro https://gt.rstudio.com/reference/metro.html#dataset-introduced
https://transitfeeds.com/p/regie-autonome-des-transports-parisiens/413

- rome https://data.europa.eu/data/datasets/dati-del-trasporto-pubblico-gtfs-del-comune-di-roma?locale=en 

-metro general https://zenodo.org/record/1186215 

#### Simulate Slime Mold

- implement Paper
- extract food sources from data (metro stations)
    - transform coordinates into image points
    - insert as food
- run simulation
- convert resulting image to Graph -> wolfram
- evalauate:
    - functions for distance between all pair of nodes, length of network

#### Design influence of Data to Slime Mold

- population distribution -> size and strength of food stimuli
- geographical restrictions -> prohibit moving there
- traffic congestion areas -> food stimuli?


