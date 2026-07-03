import geopandas as gpd
import rasterio

shapefile_path = r"_data\\ALKIS\\gebaeudeBauwerke.shp"
aerial_image_path = r"_data\\images\\dop20rgb_32_508_5406_1_bw_2024.tif"   # Ensure this matches your filename

print("--- GEOSPATIAL TRUTH CHECK ---")

# 1. Check Image Coordinates
try:
    with rasterio.open(aerial_image_path) as src:
        print("\n[AERIAL IMAGE]")
        print(f"  -> File found successfully!")
        print(f"  -> Raw Bounds: {src.bounds}")
        print(f"  -> CRS Label in file: {src.crs}")
except Exception as e:
    print(f"\n[AERIAL IMAGE] Error reading file: {e}")

# 2. Check Shapefile Coordinates
try:
    gdf = gpd.read_file(shapefile_path)
    print("\n[SHAPEFILE]")
    print(f"  -> File found successfully!")
    print(f"  -> Number of buildings in file: {len(gdf)}")
    # Look at the unprojected raw bounding box
    bounds = gdf.total_bounds
    print(f"  -> Raw Bounds (MinX, MinY, MaxX, MaxY):")
    print(f"     ({bounds[0]}, {bounds[1]}, {bounds[2]}, {bounds[3]})")
except Exception as e:
    print(f"\n[SHAPEFILE] Error reading file: {e}")
print("\n------------------------------")