import os
# import geopandas as gpd
# import numpy as np
# import rasterio
# from rasterio.features import rasterize
# from shapely.geometry import box
import _engine.data_prep as conf
from _engine.file_operations import extractTiffFIles, extractTiffAbsolutePaths

# --- CONFIGURATION ---
output_images_dir = "C:\\Users\\51mosh1mst\\Desktop\\Ind-Supply\\Data\\AI Model Testing and Trainig Data\\AI_Images_256"
output_masks_dir = "C:\\Users\\51mosh1mst\\Desktop\\Ind-Supply\\Data\\AI Model Testing and Trainig Data\\AI_Masks_256"


# Create clean output folders
os.makedirs(output_images_dir, exist_ok=True)
os.makedirs(output_masks_dir, exist_ok=True)

# Generating Image tiles and maskes
files = extractTiffAbsolutePaths(r"x")


for file in files:
    conf.configuration("x", file, 256, output_images_dir, output_masks_dir)  
