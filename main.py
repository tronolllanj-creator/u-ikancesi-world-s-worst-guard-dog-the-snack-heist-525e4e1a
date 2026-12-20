# Standard library imports
import os
import sys

def main():
    # Resolve the path to guard.jpg next to main.py
    script_dir = os.path.dirname(os.path.abspath(__file__))
    guard_path = os.path.join(script_dir, "guard.jpg")
    
    # Read the file bytes
    with open(guard_path, "rb") as f:
        data = f.read()
        
    # Validate JPEG magic bytes (SOI marker: 0xFFD8)
    if len(data) < 2 or data[0:2] != b"\xff\xd8":
        raise ValueError("Invalid JPEG magic bytes")
        
    # Validate file size (at most 1048576 bytes)
    if len(data) > 1048576:
        raise ValueError("File size exceeds 1MB limit")
        
    # Determine primary output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    primary_out_path = f"{out_dir}{os.sep}entry.png"
    with open(primary_out_path, "wb") as f:
        f.write(data)
        
    # Best-effort secondary write to /output/entry.png if not already there
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.png", "wb") as f:
                f.write(data)
        except Exception:
            pass
            
    # Print output path and byte count deterministically
    print(f"{primary_out_path} {len(data)}")

if __name__ == "__main__":
    main()
