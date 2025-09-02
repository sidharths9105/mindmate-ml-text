# Use a standard, slim Python base image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file first to leverage Docker's layer caching
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy your application code and the saved model into the container
COPY . .

# Expose the port that the Flask app will run on
EXPOSE 8080

# The command to run the application using Gunicorn, a production-ready web server
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]

