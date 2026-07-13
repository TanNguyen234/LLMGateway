FROM python:3.11-slim

WORKDIR /app

# Install system dependencies if any are needed (none required for LiteLLM usually)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt litellm[proxy]

# Copy configuration
COPY config.yaml .

# Expose port
EXPOSE 8000

# Run LiteLLM proxy
CMD ["litellm", "--config", "config.yaml", "--port", "8000"]
