# Use a base image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all necessary files into the container
COPY . .

# Expose the port the app runs on (must be 10002)
EXPOSE 10002

# Run the app
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "10002"]
