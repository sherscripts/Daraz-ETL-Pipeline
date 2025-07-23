# Use the exact image version from your docker-compose.yaml
FROM apache/airflow:2.7.2

USER root

# Install system packages: Git + Chrome + dependencies
RUN apt-get update && apt-get install -y git wget gnupg2 curl unzip \
 && wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | apt-key add - \
 && echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google-chrome.list \
 && apt-get update && apt-get install -y google-chrome-stable \
 && apt-get clean && rm -rf /var/lib/apt/lists/*

USER airflow

# Install Python packages
RUN pip install \
    selenium \
    webdriver-manager \
    pandas \
    beautifulsoup4 \
    dbt-core \
    dbt-postgres
