FROM python:3.11-slim

# Install minimal dependencies
# We specify the CPU URL to avoid downloading 3GB of CUDA libs
RUN pip install --no-cache-dir torch safetensors numpy packaging --extra-index-url https://download.pytorch.org/whl/cpu

WORKDIR /app
COPY convert.py .

# strict entrypoint
ENTRYPOINT ["python", "convert.py"]
