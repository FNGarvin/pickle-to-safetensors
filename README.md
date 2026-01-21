# Pickle to SafeTensors Converter

## Overview
This project provides a secure, isolated environment for converting unsafe PyTorch pickle files (`.pth`) into the safer `.safetensors` format.  The conversion process executes within a network-isolated container to mitigate the security risks associated with unpickling untrusted model files.  This ensures that any potential malicious code contained within a pickle file cannot access the host network, exfiltrate data, or modify the host file system.

## Project Structure
* **`Dockerfile`**: Defines the container environment, based on a full Python 3.11 image with the necessary PyTorch and SafeTensors libraries.
* **`convert.py`**: The Python script that performs the actual conversion, stripping non-tensor data and saving the result.
* **`pickle-to-safetensors.sh`**: A shell wrapper script that handles volume mounting and executes the container with strict isolation flags.

## Build Instructions
Before using the tool, you must build the container image.  Run the following command in the project root:

~~~~bash
podman build -t pickle-to-safetensors .
~~~~

## Usage
To convert a model, execute the wrapper script with the path to your `.pth` file.  The script can handle absolute or relative paths.

~~~~bash
./pickle-to-safetensors.sh <path/to/model.pth>
~~~~

### Example
~~~~bash
./pickle-to-safetensors.sh ~/ssd_models/upscale_models/RealESRGAN_x4.pth
~~~~

Upon success, a new file with the `.safetensors` extension will be created in the same directory as the source file.

## Security Features
* **Network Isolation**: The container runs with `--network none`, physically preventing any outgoing connections during the unpickling process.
* **Filesystem Isolation**: The wrapper script mounts only the specific directory containing the target file.  The container has no access to other directories on the host machine.
* **CPU-Only Execution**: The environment is configured to force PyTorch to load models on the CPU, preventing interaction with GPU drivers or CUDA APIs.
* **Data Sanitization**: The conversion script actively discards non-tensor data (such as `params` or optimizer states), ensuring the output file contains only inert weights.
