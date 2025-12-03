# Quick Start Guide

## 1. Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Generate Sample Data

```bash
python generate_sample_data.py
```

This creates sample data files in the `outputs/` directory:
- `hiring_signals.csv` (1,000 companies)
- `conversation_signals_people.csv` (500 people)
- `conversation_signals_publishers.csv` (10 publishers)

## 3. Launch Web Dashboard

```bash
python app.py
```

The dashboard will be available at: **http://localhost:5000**

## 4. View the Dashboard

Open your browser and navigate to `http://localhost:5000` to see:

- **Statistics Cards**: Overview of companies, jobs, and signals
- **Hiring Signals Table**: Searchable list of top companies hiring
- **Conversation Signals**: People and publishers discussing SaaS security
- **Interactive Charts**: Visual representation of the data
- **Real-time Search**: Filter companies, people, and publishers

## Features

✅ **Interactive Dashboard**: Beautiful, modern UI with charts and tables
✅ **Real-time Search**: Filter data by company name, topics, etc.
✅ **Signal Strength Indicators**: Color-coded badges (Very High, High, Medium, Low)
✅ **Responsive Design**: Works on desktop, tablet, and mobile
✅ **Auto-refresh**: Click the refresh button to reload data

## For Production Use

1. **Run Data Collection**: Execute `python main.py` weekly to collect real data
2. **Deploy Dashboard**: The Flask app can be deployed to:
   - Heroku
   - AWS Elastic Beanstalk
   - Google Cloud Run
   - Azure App Service
   - Or any Python hosting service

## Weekly Automation

Set up a cron job or scheduled task to run `python main.py` weekly:

```bash
# Add to crontab (runs every Monday at 9 AM)
0 9 * * 1 cd /path/to/saas_security_gtm_tracker && python main.py
```

The dashboard will automatically display the latest data from the CSV files.

