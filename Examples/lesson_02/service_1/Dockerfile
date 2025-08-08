# Use the official lightweight Python 3.11 image as the base image
# 'slim' minimizes image size by excluding unnecessary OS packages
FROM python:3.11-slim

# Set the working directory inside the container to /app
# All subsequent paths will be relative to /app
WORKDIR /app

# Copy all files and directories from the current host directory to /app inside the container
COPY . .

# Install Python dependencies listed in requirements.txt
# Ensures the app has all necessary libraries before running
RUN pip install -r requirements.txt

# Set the default command to run the Python script greetings.py when the container starts
CMD ["python", "greetings.py"]
