"""
Safe Pickle to SafeTensors Converter

Loads PyTorch pickle files on CPU and converts them to SafeTensors format
while stripping non-tensor data. Includes recursive search for weights.
"""
import sys
import os
import torch
from safetensors.torch import save_file

def find_tensors(obj):
    """Recursively search for the largest dictionary of tensors."""
    if isinstance(obj, dict):
        tensors = {k: v for k, v in obj.items() if isinstance(v, torch.Tensor)}
        if len(tensors) > 0:
            return tensors
        for val in obj.values():
            result = find_tensors(val)
            if result:
                return result
    return None

def convert(input_path):
    if not os.path.exists(input_path):
        print(f"Error: File {input_path} not found")
        sys.exit(1)

    print(f"Processing: {input_path}")
    
    try:
        data = torch.load(input_path, map_location="cpu", weights_only=False)
    except Exception as e:
        print(f"Failed to load pickle: {e}")
        sys.exit(1)

    clean_tensors = find_tensors(data)

    if not clean_tensors:
        print("Error: No tensors found in the pickle file structure.")
        sys.exit(1)

    print(f"Found {len(clean_tensors)} tensors.")

    base_name = os.path.splitext(input_path)[0]
    output_path = f"{base_name}.safetensors"

    print(f"Saving to: {output_path}")
    save_file(clean_tensors, output_path)
    print("Success.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: python {os.path.basename(sys.argv[0])} <file.pth>")
        sys.exit(1)
    
    convert(sys.argv[1])

# EOF
