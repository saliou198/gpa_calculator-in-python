# Use an official lightweight Python runtime as a parent image
FROM python:3.12-slim

# Set environment variables to optimize Python behavior inside the container
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DISPLAY=:0

# Install tkinter (required for GUI mode) and X11 dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    python3-tk \
    x11-apps \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory inside the container
WORKDIR /app

# Copy application code
COPY main.py gpa_calculator.py ./
COPY gradeDefault.txt grade.txt french_grade.txt ./

# Default to CLI mode; override with: docker run -e MODE=gui ...
CMD ["python", "main.py"]