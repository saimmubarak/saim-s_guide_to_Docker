# Use the official lightweight Python 3.11 image as the base
FROM python:3.11-slim

# Set the working directory inside the container to /app
# All following instructions (RUN, CMD, etc.) will be executed relative to this path
WORKDIR /app

# Copy all files from the current directory (host) into the container's /app directory
COPY . .

# Install all Python dependencies listed in requirements.txt
# These will be cached unless requirements.txt changes
RUN pip install -r requirements.txt

# Set the default command to run the Python application
# When the container starts, it will run: python app.py
CMD ["python", "ask_name.py"]
