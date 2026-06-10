import struct
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog

def task_03():
    # 1. Initialize the GUI File Dialog
    root = tk.Tk()
    root.withdraw() # Hide the empty main window
    
    print("Opening GUI to select file...")
    filepath = filedialog.askopenfilename(
        title="Select a Shapefile to Visualize",
        filetypes=[("ESRI Shapefiles", "*.shp")]
    )
    
    if not filepath:
        print("No file was selected.")
        return
        
    print(f"Loading: {filepath}")
    
    # 2. Setup the plot
    fig, ax = plt.subplots(figsize=(7, 7))
    
    # 3. Read and parse binary data (Same as Task 1.2)
    with open(filepath, 'rb') as f:
        f.read(100)
        
        while True:
            record_header = f.read(8)
            if not record_header or len(record_header) < 8:
                break
                
            rec_num, rec_len_words = struct.unpack('>ii', record_header)
            rec_len_bytes = rec_len_words * 2
            record_content = f.read(rec_len_bytes)
            
            shape_type = struct.unpack('<i', record_content[0:4])[0]
            
            if shape_type == 5: # Polygon
                num_parts = struct.unpack('<i', record_content[36:40])[0]
                num_points = struct.unpack('<i', record_content[40:44])[0]
                
                parts_offset = 44
                points_offset = parts_offset + (num_parts * 4)
                
                parts = list(struct.unpack('<' + 'i'*num_parts, record_content[parts_offset:points_offset]))
                parts.append(num_points)
                
                for i in range(num_parts):
                    start = parts[i]
                    end = parts[i+1]
                    
                    x_coords, y_coords = [], []
                    for j in range(start, end):
                        pt_start = points_offset + (j * 16)
                        lon, lat = struct.unpack('<dd', record_content[pt_start:pt_start+16])
                        x_coords.append(lon)
                        y_coords.append(lat)
                        
                    # You can also use ax.fill() to color inside the borders
                    ax.fill(x_coords, y_coords, color='lightblue', alpha=0.8)
                    ax.plot(x_coords, y_coords, color='black', linewidth=0.5)

    # 4. Display the visual GUI
    ax.set_aspect('equal')
    plt.title("Task 1.3: Map Visualizer")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.show()

if __name__ == "__main__":
    task_03()