# Kasparro: AI-Powered App & D2C Insights Platform

Kasparro is a Python-based CLI tool for **Mobile App Intelligence** and **D2C (Direct-to-Consumer) Analytics**. It enables users to ingest, merge, and analyze app store data, generate AI insights, and calculate D2C funnel metrics.

---

## Features

### Mobile App Intelligence
- Ingest Kaggle datasets for apps and reviews
- Merge and clean app & review data
- Fetch App Store data by app name using RapidAPI
- Generate AI-powered insights (e.g., sentiment analysis)

### D2C Analytics
- Load D2C datasets from Excel
- Calculate funnel metrics (CAC, ROAS, retention)
- Generate creatives via Gemini API (Google Generative AI)

---

## Creating Virtual Enviourment

python -m venv .venv
.venv\Scripts\activate     

##  Install dependencies

pip install -r requirements.txt

## Download TextBlob corpora
python -m textblob.download_corpora


### Usage

The CLI exposes multiple commands:

Mobile App Intelligence


1. Ingest Kaggle datasets

python src/cli.py ingest

2. Merge datasets

python src/cli.py merge


3. Fetch App Store data
python src/cli.py appstore <APP_NAME>
eg. python src/cli.py appstore instagram


4. Generate insights
python src/cli.py insights


D2C Analytics
1. Load D2C dataset
python src/cli.py d2c_load

2. Calculate funnel metrics
python src/cli.py d2c_insights

3. Generate creatives
python src/cli.py d2c_creatives
