# Use official lightweight Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy the server code
COPY server.py .

# Expose port the server listens on
EXPOSE 65432

# Run the server
CMD ["python", "server.py"]
