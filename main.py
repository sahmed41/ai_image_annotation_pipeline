import os
import _engine.data_prep as conf
from _engine.file_operations import extractTiffFIles, extractTiffAbsolutePaths
import argparse
from _engine.verification import fileExtensionCheck

# --- CONFIGURATION ---

# Defining output folders 
output_images_dir = "AI_Images_256"
output_masks_dir = "AI_Masks_256"


# Create clean output folders
os.makedirs(output_images_dir, exist_ok=True)
os.makedirs(output_masks_dir, exist_ok=True)

# Generating Image tiles and maskes
files = extractTiffAbsolutePaths(r"x")


for file in files:
    conf.configuration("x", file, 256, output_images_dir, output_masks_dir)  

# Taking arguments
parser = argparse.ArgumentParser("This script can be used to identify building outlines in an aerial image (.tif) file or aerial images in a folder by laying a shape (.shp) file on top.")
parser.add_argument("shape_file", help="This is the shape file tha will be used to annotate the image.")
parser.add_argument("dop_folder", help="This is the folder containing the aerial images.")
parser.add_argument("tile_size", default=256, type=int, help="This is the size of the tiles that will be generated from the aerial images.")
parser.add_argument("-oi", "--output_images_dir", default=output_images_dir, help="This is the folder where the generated image tiles will be stored.")
parser.add_argument("-om","--output_masks_dir", default=output_masks_dir, help="This is the folder where the generated mask tiles will be stored.")

# Parsing arguments
args = parser.parse_args()
print("Shape file:", args.shape_file)
print("DOP Folder:", args.dop_folder)
print("Tile Size:", args.tile_size)
print("Output Images Directory:", args.output_images_dir)
print("Output Masks Directory:", args.output_masks_dir)

