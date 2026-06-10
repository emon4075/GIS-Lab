import struct
import os
import matplotlib.pyplot as plt

def task_02(filepath):
    print(f"Reading and displaying geometries from: {os.path.basename(filepath)}")
    
    # Setup the plot
    fig, ax = plt.subplots(figsize=(7, 7))
    
    with open(filepath, 'rb') as f:
        # Skip the 100-byte main header (already done in Task 1.1)
        f.read(100)
        
        # Loop through the records
        while True:
            # Read the 8-byte record header
            record_header = f.read(8)
            if not record_header or len(record_header) < 8:
                break # Reached end of file
                
            # Unpack record length (Big Endian)
            rec_num, rec_len_words = struct.unpack('>ii', record_header)
            rec_len_bytes = rec_len_words * 2
            
            # Read the record content
            record_content = f.read(rec_len_bytes)
            
            # Read Shape Type (Little Endian)
            shape_type = struct.unpack('<i', record_content[0:4])[0]
            
            # 5 represents a Polygon shape
            if shape_type == 5: 
                num_parts = struct.unpack('<i', record_content[36:40])[0]
                num_points = struct.unpack('<i', record_content[40:44])[0]
                
                parts_offset = 44
                points_offset = parts_offset + (num_parts * 4)
                
                # Get the indices where each part of the polygon starts
                parts = list(struct.unpack('<' + 'i'*num_parts, record_content[parts_offset:points_offset]))
                parts.append(num_points) # Add total points to the end
                
                # Extract coordinates and plot
                for i in range(num_parts):
                    start = parts[i]
                    end = parts[i+1]
                    
                    x_coords, y_coords = [], []
                    for j in range(start, end):
                        pt_start = points_offset + (j * 16)
                        # Extract 2 doubles (X and Y)
                        lon, lat = struct.unpack('<dd', record_content[pt_start:pt_start+16])
                        x_coords.append(lon)
                        y_coords.append(lat)
                        
                    # Draw the lines for this part
                    ax.plot(x_coords, y_coords, color='teal', linewidth=1)

    # Format the display
    ax.set_aspect('equal') # Prevents the map from looking stretched
    plt.title("Task 1.2: Shapefile Display")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.show()

if __name__ == "__main__":
    sample_file = r"F:\Academics\CSE 617\Lab Tasks\Task 01\geoBoundaries-BGD-ADM0_simplified.shp"
    if os.path.exists(sample_file):
        task_02(sample_file)