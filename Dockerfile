FROM python:3.9-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements file first for layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project directory into the container
COPY . .

# Set default command ensuring metrics.json, run.log are generated
# Outputs are naturally directed to stdout for Docker logs/print 
CMD ["python", "run.py", "--input", "data.csv", "--config", "config.yaml", "--output", "metrics.json", "--log-file", "run.log"]
