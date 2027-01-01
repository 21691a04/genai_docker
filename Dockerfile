# Start with official Python 3.10 Linux image (matches your laptop)
FROM python:3.10-slim

# Set working folder inside the container
WORKDIR /app

# Copy package list first and install packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your FastAPI app into the container
COPY main.py .

# Document the port FastAPI listens on
EXPOSE 8000

# Command that runs when the container starts
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]