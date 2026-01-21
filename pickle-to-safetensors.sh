#!/bin/bash

# Check if a file was provided
if [ -z "$1" ]; then
  echo "Usage: pickle-to-safetensors.sh <path_to_pickle_file>"
  exit 1
fi

# Get the absolute path and directory of the input file
# This allows the script to work from any location, not just the current dir
INPUT_FILE=$(realpath "$1")
INPUT_DIR=$(dirname "$INPUT_FILE")
BASENAME=$(basename "$INPUT_FILE")

# Run the container
# We mount only the directory containing the file to /data
podman run --rm \
  --network none \
  -v "$INPUT_DIR:/data" \
  pickle-to-safetensors \
  "/data/$BASENAME"

#EOF
