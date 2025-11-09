# ===============================
# ChatDoc AI Backend Dockerfile
# ===============================

# Use a lightweight Python image
FROM python:3.10-slim

# Install essential build dependencies
RUN apt-get update && apt-get install -y build-essential git wget curl && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy backend code to container
COPY . /app

# Install Python dependencies
COPY requirements-langchain.txt /app/requirements-langchain.txt
RUN pip install --upgrade pip
RUN pip install -r requirements-langchain.txt

# Expose backend port
EXPOSE 8000

# Avoid buffering logs
ENV PYTHONUNBUFFERED=1

# Command to start FastAPI (via Uvicorn)
CMD ["uvicorn", "app_langchain:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]

