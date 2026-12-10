# Start from an official Python image
FROM python:3.10-slim

# Install the libraries the script needs (pinned in requirements.txt)
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Add the script
COPY salary_summary.py .

# Data is read from and written to /data (shared with your folder using -v)
WORKDIR /data
CMD ["python", "/app/salary_summary.py"]
