import struct
import os

def task_01(filepath):
    print(f"Analyzing Header for: {os.path.basename(filepath)}\n" + "="*45)
    
    # Open the shapefile strictly in Read-Binary ('rb') mode
    with open(filepath, 'rb') as f:
        header_bytes = f.read(100)
        
    if len(header_bytes) < 100:
        print("Error: File is too small to contain a standard valid shapefile header.")
        return

    # 1. Byte 0-3: File Code (Big Endian integer: '>i')
    file_code = struct.unpack('>i', header_bytes[0:4])[0]
    
    # 2. Byte 24-27: File Length in 16-bit words (Big Endian integer: '>i')
    # The spec defines length in 16-bit words. Multiply by 2 to get the actual byte size.
    file_length_words = struct.unpack('>i', header_bytes[24:28])[0]
    file_length_bytes = file_length_words * 2
    
    # 3. Byte 28-31: Version (Little Endian integer: '<i')
    version = struct.unpack('<i', header_bytes[28:32])[0]
    
    # 4. Byte 32-35: Shape Type (Little Endian integer: '<i')
    shape_type_code = struct.unpack('<i', header_bytes[32:36])[0]
    
    # Dictionary mapping ESRI shape type codes to readable text
    shape_types = {
        0: "Null Shape",
        1: "Point",
        3: "PolyLine",
        5: "Polygon",
        8: "MultiPoint",
        11: "PointZ",
        13: "PolyLineZ",
        15: "PolygonZ",
        18: "MultiPointZ"
    }
    shape_type_str = shape_types.get(shape_type_code, f"Unknown Code ({shape_type_code})")
    
    # 5. Byte 36-67: Bounding Box (Little Endian double-precision floats: '<d')
    # Each double is 8 bytes.
    xmin = struct.unpack('<d', header_bytes[36:44])[0]
    ymin = struct.unpack('<d', header_bytes[44:52])[0]
    xmax = struct.unpack('<d', header_bytes[52:60])[0]
    ymax = struct.unpack('<d', header_bytes[60:68])[0]
    
    # Displaying the output cleanly for your lab demonstration
    print(f"File Code:       {file_code} (Standard ESRI: 9994)")
    print(f"File Size:       {file_length_bytes:,} bytes")
    print(f"Version:         {version}")
    print(f"Shape Type:      {shape_type_str} (Code: {shape_type_code})")
    print("\nBounding Box Extent:")
    print(f"  Xmin (Longitude): {xmin:.6f}°")
    print(f"  Ymin (Latitude):  {ymin:.6f}°")
    print(f"  Xmax (Longitude): {xmax:.6f}°")
    print(f"  Ymax (Latitude):  {ymax:.6f}°")
    print("="*45)

if __name__ == "__main__":
    # Replace with the path to your actual shapefile
    sample_file = r"F:\Academics\CSE 617\Lab Tasks\Task 01\geoBoundaries-BGD-ADM0_simplified.shp" 
    
    if os.path.exists(sample_file):
        task_01(sample_file)
    else:
        print(f"Please ensure '{sample_file}' is placed in the same folder as this script.")