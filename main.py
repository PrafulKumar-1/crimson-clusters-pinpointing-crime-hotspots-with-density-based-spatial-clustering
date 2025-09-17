import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN
import matplotlib.pyplot as plt
import seaborn as sns
import geopandas as gpd
from shapely.geometry import Point

# Generate synthetic crime data
np.random.seed(42)
num_crimes = 300

# Create clusters of crime incidents
cluster1_x = np.random.normal(loc=-73.98, scale=0.02, size=100)
cluster1_y = np.random.normal(loc=40.75, scale=0.02, size=100)

cluster2_x = np.random.normal(loc=-73.93, scale=0.015, size=75)
cluster2_y = np.random.normal(loc=40.70, scale=0.015, size=75)

cluster3_x = np.random.normal(loc=-74.00, scale=0.025, size=125)
cluster3_y = np.random.normal(loc=40.72, scale=0.025, size=125)

crime_data = pd.DataFrame({
    'longitude': np.concatenate([cluster1_x, cluster2_x, cluster3_x]),
    'latitude': np.concatenate([cluster1_y, cluster2_y, cluster3_y])
})

# Apply DBSCAN clustering
dbscan = DBSCAN(eps=0.005, min_samples=5) # Adjust eps and min_samples
crime_data['cluster'] = dbscan.fit_predict(crime_data[['latitude', 'longitude']])

# Visualize the clusters
plt.figure(figsize=(10, 8))
sns.scatterplot(x='longitude', y='latitude', hue='cluster', data=crime_data, palette='viridis')
plt.title('Crime Hotspot Analysis using DBSCAN')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

# Convert to GeoDataFrame for spatial analysis (optional, requires shapefile)
geometry = [Point(xy) for xy in zip(crime_data['longitude'], crime_data['latitude'])]
gdf = gpd.GeoDataFrame(crime_data, geometry=geometry, crs="EPSG:4326")

# Example: Load a shapefile of city boundaries (replace with your actual shapefile)
# city_boundaries = gpd.read_file("city_boundaries.shp") # Requires a shapefile

# Perform spatial join (optional)
# gdf = gpd.sjoin(gdf, city_boundaries, how="inner", op="within")

# Print cluster summary
print(crime_data['cluster'].value_counts())
print("DBSCAN identified the following clusters (negative values are noise):")
print(crime_data.groupby('cluster')[['latitude', 'longitude']].mean())