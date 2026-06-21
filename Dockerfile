FROM python:3.10-slim

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set up working directory for the checker tool
WORKDIR /opt/checker

# Copy and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy checker source files
COPY . .

# Make main.py executable and link it to PATH
RUN chmod +x src/main.py && ln -s /opt/checker/src/main.py /usr/local/bin/var-determinism-checker

# Set the default directory for user code mount
WORKDIR /src

# Default entrypoint/command
CMD ["var-determinism-checker", "--help"]
