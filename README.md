# AI Annotation Pipeline
This script can be used to identify building outlines in an aerial image (`.tif`) file or aerial images  in a folder by laying a shape (`.shp`) file on top.

## Libraries
- `os`
- `geopandas`
- `numpy`
- `rasterio`
- From `rasterio.features` import `rasterize`
- From `shapely.geometry` import `box`