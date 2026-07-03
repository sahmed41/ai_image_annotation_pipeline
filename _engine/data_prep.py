import geopandas as gpd
import numpy as np
import rasterio
from rasterio.features import rasterize
from shapely.geometry import box

import _engine.file_operations as fn

def configuration(shape_files, aerial_images, tile_size, output_images_dir, output_masks_dir):

    print(f"\nRetiling and Masking {fn.extractFileName(aerial_images)}")

    shapefile_path = shape_files  # Your raw ALKIS shapefile
    aerial_image_path = aerial_images      # Your 5000x5000 image file
    tile_size = tile_size

    # 1. READ AERIAL IMAGE BOUNDS
    print("Reading aerial photograph grid bounds...")
    with rasterio.open(aerial_image_path) as src:
        aerial_shape = src.shape  # (height, width)
        aerial_bounds = src.bounds
        aerial_transform = src.transform
        img_data = src.read()     # Extract pixel array

    # Create a bounding box polygon of the image frame
    image_box = box(aerial_bounds.left, aerial_bounds.bottom, aerial_bounds.right, aerial_bounds.top)

    # 2. LOAD SHAPEFILE AS NATIVE METERS (EPSG:25832)
    print("Loading shapefile natively...")
    gdf = gpd.read_file(shapefile_path)
    # Force coordinate assignment to match the image system without altering raw numbers
    gdf = gdf.set_crs("EPSG:25832", allow_override=True)
    gdf = gdf[gdf.geometry.notnull()]

    # 3. SPATIAL CLIP (Extracting only the buildings inside the image)
    print("Clipping buildings directly to the footprint of the aerial photo...")
    gdf_clipped = gdf[gdf.geometry.intersects(image_box)]
    print(f"-> Successfully caught {len(gdf_clipped)} buildings inside this image tile!")

    # 4. GENERATE THE MASTER MASK
    print("Baking spatial vectors into a master mask...")
    if not gdf_clipped.empty:
        shapes = [(geom, 255) for geom in gdf_clipped.geometry]
        master_mask = rasterize(shapes=shapes, out_shape=aerial_shape, transform=aerial_transform, fill=0, dtype='uint8')
    else:
        print("Warning: No buildings found within the image bounds! Generating blank mask.")
        master_mask = np.zeros(aerial_shape, dtype='uint8')

    # 5. CHOP EVERYTHING INTO PERFECT 256x256 TRAINING TONS
    print("Slicing imagery and masks into uniform training pairs...")
    h, w = aerial_shape
    count = 0

    for y in range(0, h - tile_size + 1, tile_size):
        for x in range(0, w - tile_size + 1, tile_size):
            
            # Slice out the image tile and mask tile
            img_tile = img_data[:, y:y+tile_size, x:x+tile_size]
            mask_tile = master_mask[y:y+tile_size, x:x+tile_size]
            
            # Save image tile
            img_name = f"{output_images_dir}/{fn.extractFileName(aerial_images)}_tile_{count}.tif"
            with rasterio.open(img_name, 'w', driver='GTiff', height=tile_size, width=tile_size, 
                            count=src.count, dtype=img_data.dtype) as dst_img:
                dst_img.write(img_tile)
                
            # Save mask tile
            mask_name = f"{output_masks_dir}/{fn.extractFileName(aerial_images)}_mask_tile_{count}.tif"
            with rasterio.open(mask_name, 'w', driver='GTiff', height=tile_size, width=tile_size, 
                            count=1, dtype='uint8') as dst_mask:
                dst_mask.write(mask_tile, 1)
                
            count += 1

    print(f"\n🎉 Success! Generated {count} perfect 256x256 dataset pairs inside '{output_images_dir}' and '{output_masks_dir}'.")