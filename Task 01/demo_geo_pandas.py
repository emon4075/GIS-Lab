import geopandas as gpd
import os


def task_01_geopandas(filepath):
    print(f"Analyzing Shapefile with GeoPandas: {os.path.basename(filepath)}\n" + "=" * 45)

    if not os.path.exists(filepath):
        print(f"Error: Could not find '{filepath}'. Please check the filename.")
        return

    # GeoPandas reads the geometry and attribute table directly from the shapefile.
    gdf = gpd.read_file(filepath)

    file_size_bytes = os.path.getsize(filepath)
    total_features = len(gdf)
    geometry_type = gdf.geom_type.mode().iat[0] if not gdf.empty else "Unknown"
    bounds = gdf.total_bounds
    xmin, ymin, xmax, ymax = bounds
    crs_info = gdf.crs.to_string() if gdf.crs else "No CRS defined"

    print(f"File Size:       {file_size_bytes:,} bytes")
    print(f"Total Features:  {total_features}")
    print(f"Geometry Type:   {geometry_type}")
    print(f"Coordinate Sys:  {crs_info}")
    print("\nBounding Box Extent:")
    print(f"  Xmin (West):  {xmin:.6f}°")
    print(f"  Ymin (South): {ymin:.6f}°")
    print(f"  Xmax (East):  {xmax:.6f}°")
    print(f"  Ymax (North): {ymax:.6f}°")
    print("=" * 45)


if __name__ == "__main__":
    shapefile_path = r"F:\Academics\CSE 617\Lab Tasks\Task 01\geoBoundaries-BGD-ADM0_simplified.shp"
    task_01_geopandas(shapefile_path)