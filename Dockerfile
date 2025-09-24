FROM ubuntu:latest

RUN apt-get update && apt-get install -y python3

WORKDIR /app

CMD ["python3", "/app/bind_mount/ishappy.py"]

# docker build -t happy-number .
# docker run -v C:\Users\msi\Desktop\openSource\SWE_2021_41_2025_2_week_4\bind_mount:/app/bind_mount happy-number
