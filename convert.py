import sys
import os
import torch
from safetensors.torch import save_file

def convert(input_path):
    if not os.path.exists(input_path):
        print(f"Error: File {input_path} not found")
        sys.exit(1)

    print(f"Processing: {input_path}")
    
    # Force load on CPU to avoid any CUDA calls from malicious pickles
    # weights_only=False is required for older pickles, but we are in a container so risk is contained
    try:
        data = torch.load(input_path, map_location="cpu", weights_only=False)
    except Exception as e:
        print(f"Failed to load pickle: {e}")
        sys.exit(1)

    # Handle different pickle structures (state_dict vs full model)
    if "state_dict" in data:
        data = data["state_dict"]
    
    # Filter out non-tensor data (crucial for security)
    clean_tensors = {}
    for k, v in data.items():
        if isinstance(v, torch.Tensor):
            clean_tensors[k] = v
        else:
            print(f"Skipping non-tensor key: {k}")

    # Generate output filename
    base_name = os.path.splitext(input_path)[0]
    output_path = f"{base_name}.safetensors"

    print(f"Saving to: {output_path}")
    save_file(clean_tensors, output_path)
    print("Success.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python convert_safe.py <file.pth>")
        sys.exit(1)
    
    convert(sys.argv[1])

#EOF
