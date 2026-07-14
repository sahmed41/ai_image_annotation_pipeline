import os
# import geopandas as gpd
# import numpy as np
# import rasterio
# from rasterio.features import rasterize
# from shapely.geometry import box
import _engine.data_prep as conf
from _engine.file_operations import extractTiffFIles, extractTiffAbsolutePaths

import argparse as ag # Importing argparser

# print("Welcome to demo")
parser = ag.ArgumentParser(description="This script can be used to identify building outlines in an aerial image (.tif) file or aerial images in a folder by laying a shape (.shp) file on top.")
parser.add_argument("source_folder")

args = parser.parse_args()
print(args.source_folder)

# --- CONFIGURATION ---
output_images_dir = "AI_Images_256"
output_masks_dir = "AI_Masks_256"


# Create clean output folders
# os.makedirs(output_images_dir, exist_ok=True)
# os.makedirs(output_masks_dir, exist_ok=True)

# # Generating Image tiles and maskes
# files = extractTiffFIles("_data\images")

# for file in files:
#     conf.configuration("x", f"x", 256, output_images_dir, output_masks_dir)




######################################################################

# --- EXECUTION ---
# Using the raw string 'r' to prevent the unicodeescape error completely!
# target_folder = r"x"

# tiff_paths = extractTiffAbsolutePaths(target_folder)

# Print out your results
# print(f"Found {len(tiff_paths)} TIFF files with absolute paths:\n")
# for path in tiff_paths:
#     print(path)