# Use an official Python runtime as a base image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Install UV for blazing-fast package installation
RUN pip install uv

# Copy the requirements file first (this allows for better layer caching)
COPY requirements.txt .

# Use UV to install dependencies into the system Python
RUN uv pip install --system -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port the app runs on
EXPOSE 8000

# Command to run the application using Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]