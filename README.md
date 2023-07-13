# SlimeMold

## Steps

#### Process data

- geographical: lakes, .. (osm)
- traffic (Verkehrsdetektion)
- population distribution: https://daten.berlin.de/datensaetze/einwohnerdichte-2022-umweltatlas-wfs
- s-bahn (osm)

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


