import os

def extractFileName(path):
    # os.path.basename gets "dop20rgb_32_508_5406_1_bw_2024.tif"
    filename = os.path.basename(path)
    # os.path.splitext splits it into ('dop20rgb_32_508_5406_1_bw_2024', '.tif')
    return os.path.splitext(filename)[0]

def extractTiffFIles(parent_folder):
    tiff_files = []

    # os.walk loops through the parent folder and all hidden subfolders
    for root, dirs, files in os.walk(parent_folder):
        for file in files:
            # Check if the file ends with .tiff or .tif (making it lowercase to avoid case issues)
            if file.lower().endswith(('.tiff', '.tif')):
                # Append ONLY the filename, leaving behind the folder paths
                tiff_files.append(file)

    return tiff_files

def extractTiffAbsolutePaths(parent_folder):
    absolute_paths = []
    
    # os.walk drills down into all nested subfolders
    for root, dirs, files in os.walk(parent_folder):
        for file in files:
            # Catch both .tiff and .tif extensions
            if file.lower().endswith(('.tiff', '.tif')):
                # Glue the folder path (root) and filename (file) together
                full_path = os.path.join(root, file)
                
                # Convert it to a guaranteed absolute path
                abs_path = os.path.abspath(full_path)
                
                absolute_paths.append(abs_path)
                
    return absolute_paths

