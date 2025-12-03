# Web Dashboard Overview

## What Was Added

A fully functional web dashboard has been added to visualize and interact with the GTM signals data. This provides a user-friendly interface similar to modern SaaS applications.

## Files Added

1. **`app.py`**: Flask web application server
   - RESTful API endpoints for data access
   - Serves the dashboard HTML
   - Handles data loading from CSV files

2. **`templates/dashboard.html`**: Interactive web dashboard
   - Modern, responsive UI design
   - Interactive charts using Chart.js
   - Searchable tables
   - Real-time statistics

## Dashboard Features

### 1. Statistics Overview
- **Total Companies Hiring**: Count of companies with active hiring signals
- **Total Job Postings**: Sum of all SaaS security job openings
- **High-Value Signals**: Count of Very High + High strength signals
- **Conversation Voices**: Number of active discussants

### 2. Hiring Signals Section
- **Bar Chart**: Top 10 companies by job postings
- **Searchable Table**: Filter companies by name or category
- **Signal Strength Badges**: Color-coded indicators
  - Very High (Green)
  - High (Blue)
  - Medium (Orange)
  - Low (Gray)

### 3. Conversation Signals Section
- **People Tab**:
  - Doughnut chart showing platform distribution
  - Searchable table of influencers
  - Engagement scores and influence ratings
  
- **Publishers Tab**:
  - Bar chart of top publishers by article count
  - Table with article counts and topics
  - Direct links to publisher websites

### 4. Interactive Features
- **Real-time Search**: Filter tables as you type
- **Tab Navigation**: Switch between People and Publishers
- **Refresh Button**: Reload data from CSV files
- **Responsive Design**: Works on all screen sizes

## Design Highlights

- **Modern UI**: Gradient background, card-based layout, smooth animations
- **Color Scheme**: Purple/blue gradient theme (#667eea, #764ba2)
- **Typography**: Clean, readable fonts (system font stack)
- **Charts**: Interactive Chart.js visualizations
- **Accessibility**: Semantic HTML, proper contrast ratios

## API Endpoints

The Flask app provides these REST endpoints:

- `GET /`: Main dashboard page
- `GET /api/hiring`: Hiring signals data + summary statistics
- `GET /api/conversation/people`: People conversation signals
- `GET /api/conversation/publishers`: Publisher conversation signals
- `GET /api/stats`: Overall system statistics

## Usage

```bash
# Start the web server
python app.py

# Access at http://localhost:5000
```

## Deployment Options

The dashboard can be deployed to:

1. **Heroku**: Simple `Procfile` deployment
2. **AWS Elastic Beanstalk**: Python platform
3. **Google Cloud Run**: Container-based
4. **Azure App Service**: Python runtime
5. **Replit**: Direct deployment (as referenced)
6. **Docker**: Containerized deployment

## Data Flow

```
CSV Files (outputs/)
    ↓
Flask App (app.py)
    ↓
API Endpoints (/api/*)
    ↓
Dashboard (dashboard.html)
    ↓
Interactive UI with Charts & Tables
```

## Future Enhancements

Potential improvements:
- Export to Excel/PDF functionality
- Date range filtering
- Historical trend charts
- Email alerts for new high-value signals
- User authentication
- Database backend (instead of CSV)
- Real-time updates via WebSockets

