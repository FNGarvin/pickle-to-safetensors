#!/bin/bash
#
# pickle-to-safetensors.sh - Podman wrapper for safe model conversion
#
# This script mounts the target file's directory into a network-isolated
# container to perform the conversion safely. It attempts to sync
# permissions and ownership of the output file with the input file.

# Check if a file was provided
if [ -z "$1" ]; then
  echo "Usage: $(basename "$0") <path_to_pickle_file>"
  exit 1
fi

# Get the absolute path and directory of the input file
INPUT_FILE=$(realpath "$1")
INPUT_DIR=$(dirname "$INPUT_FILE")
BASENAME=$(basename "$INPUT_FILE")
OUTPUT_FILE="${INPUT_FILE%.*}.safetensors"

# Run the container
podman run --rm \
  --network none \
  -v "$INPUT_DIR:/data" \
  pickle-to-safetensors \
  "/data/$BASENAME"

# Handle permissions/ownership sync if the output was successfully created
if [ -f "$OUTPUT_FILE" ]; then
    echo "Syncing permissions for: $(basename "$OUTPUT_FILE")"
    
    # Get metadata from the source file
    SRC_PERMS=$(stat -c "%a" "$INPUT_FILE")
    SRC_GROUP=$(stat -c "%G" "$INPUT_FILE")

    # Apply permissions (non-fatal)
    chmod "$SRC_PERMS" "$OUTPUT_FILE" 2>/dev/null || echo "Note: Could not set permissions."
    
    # Apply group ownership (non-fatal)
    chgrp "$SRC_GROUP" "$OUTPUT_FILE" 2>/dev/null || echo "Note: Could not set group ownership."
fi

# EOF

