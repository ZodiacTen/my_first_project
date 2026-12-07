# Dockerfile
# Step 1: Start from an official Python image
FROM python:3.11-slim

# Step 2: Set the working directory inside the container
WORKDIR /app

# Step 3: Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Step 4: Copy your application code
COPY app.py .

# Step 5: Tell Docker which port the app uses
EXPOSE 5000

# Step 6: Command to run when the container starts
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
