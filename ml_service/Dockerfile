FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create models directory
RUN mkdir -p models

# Copy application code
COPY . .

# Expose port
EXPOSE 6000

# Run the application
CMD ["gunicorn", "--bind", "0.0.0.0:6000", "--workers", "2", "--timeout", "120", "app:app"]
