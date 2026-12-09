
# Use an official lightweight Python image
FROM python:3.11-slim

#prevent python from buffering stdout/stderr (helps logs show up in windows terminal)
ENV PYTHONUNBUFFERED=1

#Copy and install dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

#Copy the Flask application
COPY . .

# Expose the Flask port
EXPOSE 5000

# Run the Flask application
CMD ["python", "tvshow.py"]
