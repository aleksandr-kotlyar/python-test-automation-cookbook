FROM python:3.15-slim
ENV SE_CHROMEDRIVER=/usr/bin/chromedriver
COPY requirements.txt /app/requirements.txt
WORKDIR /app
RUN apt-get update && apt-get -y install --no-install-recommends \
    chromium \
    chromium-driver \
    gcc \
    libc-dev \
    && rm -rf /var/lib/apt/lists/* \
    && pip3 install --no-cache-dir -r requirements.txt
