# 1. Use official Python base image
FROM python:3.11-slim

# 2. Set the working directory inside container
WORKDIR /app

# 3. Copy local files to container's /app
COPY . .

# Install dependencies
RUN pip install -r requirements.txt

# 4. Default command to run
CMD ["python", "hello_docker.py"]
