# Use Python 3.11 as the base
FROM python:3.11-slim

# 1. Install System Security Tools (Nmap, FFUF, SQLMap)
RUN apt-get update && apt-get install -y \
    nmap \
    ffuf \
    sqlmap \
    curl \
    libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 \
    libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 \
    libgbm1 libasound2 \
    && rm -rf /var/lib/apt/lists/*

# 2. Set working directory
WORKDIR /app

# 3. Install Python requirements
# Make sure you have a requirements.txt file in the same folder!
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Install Playwright browsers for the Ghost Engine
RUN playwright install chromium
RUN playwright install-deps chromium

# 5. Copy the rest of your project code
COPY . .

# Default command
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]