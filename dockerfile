# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /usr/src/app

# Install the 'shred' command and other system dependencies
# `shred` is part of the `coreutils` package on most Linux distros
# Update package lists
RUN apt-get update

# Install coreutils and clean up
RUN apt-get install -y coreutils && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application source code to the container
COPY . .

# Set the default command to run the main script
CMD [ "python", "./main.py" ]