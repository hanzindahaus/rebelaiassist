# Use an official Python runtime as a parent image.
# Using a specific, modern version ensures consistency and performance.
FROM python:3.12-slim

# Set environment variables to improve Python's performance in a container.
# 1. Prevents Python from writing pyc files to disc.
# 2. Ensures Python output is sent straight to the terminal without buffering.
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set the working directory in the container.
WORKDIR /app

# Copy the requirements file and install dependencies.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download the spaCy model. This is the most reliable way to ensure it's
# available in a container environment, as spacy.load() can sometimes
# have trouble finding models installed only as pip packages.
RUN python -m spacy download en_core_web_sm

# Copy the rest of the application code into the container.
COPY . .

# The service listens on the port defined by the `PORT` environment variable.
# Cloud Run automatically sets this variable (default is 8080).
# `exec` is used to replace the shell, so signals are passed to gunicorn.
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 web_app:app