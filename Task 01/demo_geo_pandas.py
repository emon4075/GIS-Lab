import geopandas as gpd
import matplotlib.pyplot as plt
import os

def demonstrate_task01_geopandas(filepath):
    print(f"Loading Shapefile via GeoPandas: {os.path.basename(filepath)}")
    print("="*50)
    
    # --- SUB-TASK (i) & (ii): Read the whole shapefile ---
    # GeoPandas automatically parses the header, database (.dbf), and geometry
    gdf = gpd.read_file(filepath)
    
    # --- Extracting Header-Equivalent Metadata ---
    # 1. Get the predominant geometry type (e.g., Polygon, MultiPolygon)
    shape_type = gdf.geom_type.unique()[0]
    
    # 2. Get the full bounding box (total_bounds returns [xmin, ymin, xmax, ymax])
    bounds = gdf.total_bounds
    xmin, ymin, xmax, ymax = bounds[0], bounds[1], bounds[2], bounds[3]
    
    # 3. Check the Coordinate Reference System (CRS)
    crs_info = gdf.crs.name if gdf.crs else "No CRS defined"
    
    print("=== METADATA (Header Information) ===")
    print(f"Total Features (Rows): {len(gdf)}")
    print(f"Geometry Type:         {shape_type}")
    print(f"Coordinate System:     {crs_info}")
    print("\nBounding Box Extent:")
    print(f"  Xmin (West):  {xmin:.4f}°")
    print(f"  Ymin (South): {ymin:.4f}°")
    print(f"  Xmax (East):  {xmax:.4f}°")
    print(f"  Ymax (North): {ymax:.4f}°")
    print("="*50)
    
    # --- SUB-TASK (ii) & (iii): Visualize the Map of Bangladesh ---
    print("\nGenerating map visualization...")
    
    # Create a nice figure layout
    fig, ax = plt.subplots(figsize=(8, 8))
    
    # Plot the GeoDataFrame
    # 'cmap' adds a nice colormap if your shapefile has multiple divisions/districts
    gdf.plot(ax=ax, color='forestgreen', edgecolor='black', linewidth=0.5, alpha=0.8)
    
    # Customize the interface for a clean demonstration
    ax.set_title("Bangladesh Map Visualization (GeoPandas)", fontsize=14, fontweight='bold')
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.grid(True, linestyle='--', alpha=0.5)
    
    # Ensure layout is clean and display the GUI window
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Ensure your Bangladesh shapefile (.shp, .shx, .dbf) is in the same folder
    shapefile_path = r"F:\Academics\CSE 617\Lab Tasks\Task 01\geoBoundaries-BGD-ADM0_simplified.shp" 
    
    if os.path.exists(shapefile_path):
        demonstrate_task01_geopandas(shapefile_path)
    else:
        print(f"Error: Could not find '{shapefile_path}'. Please check the filename.")