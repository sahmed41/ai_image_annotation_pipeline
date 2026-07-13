# AI Annotation Pipeline
This script can be used to identify building outlines in an aerial image (`.tif`) file or aerial images  in a folder by laying a shape (`.shp`) file on top. This can be used to prepare training data for AI models that detects roof or building outlines.

## Libraries
- `os`
- `geopandas`
- `numpy`
- `rasterio`
- From `rasterio.features` import `rasterize`
- From `shapely.geometry` import `box`