"""
Flask Web Application for SaaS Security GTM Tracker Dashboard
"""

from flask import Flask, render_template, jsonify
import pandas as pd
import os
from datetime import datetime
from config import OUTPUT_DIR

app = Flask(__name__)

def load_data():
    """Load data from CSV files"""
    data = {}
    
    # Load hiring signals
    hiring_path = os.path.join(OUTPUT_DIR, "hiring_signals.csv")
    if os.path.exists(hiring_path):
        data['hiring'] = pd.read_csv(hiring_path)
    else:
        data['hiring'] = pd.DataFrame()
    
    # Load conversation signals - people
    people_path = os.path.join(OUTPUT_DIR, "conversation_signals_people.csv")
    if os.path.exists(people_path):
        data['people'] = pd.read_csv(people_path)
    else:
        data['people'] = pd.DataFrame()
    
    # Load conversation signals - publishers
    publishers_path = os.path.join(OUTPUT_DIR, "conversation_signals_publishers.csv")
    if os.path.exists(publishers_path):
        data['publishers'] = pd.read_csv(publishers_path)
    else:
        data['publishers'] = pd.DataFrame()
    
    return data

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/hiring')
def api_hiring():
    """API endpoint for hiring signals"""
    data = load_data()
    hiring_df = data['hiring']
    
    if hiring_df.empty:
        return jsonify({'data': [], 'summary': {}})
    
    # Convert to dict for JSON
    records = hiring_df.to_dict('records')
    
    # Calculate summary statistics
    summary = {
        'total_companies': len(hiring_df),
        'total_jobs': int(hiring_df['Total Jobs'].sum()) if 'Total Jobs' in hiring_df.columns else 0,
        'very_high_signals': len(hiring_df[hiring_df['Signal Strength'] == 'Very High']) if 'Signal Strength' in hiring_df.columns else 0,
        'high_signals': len(hiring_df[hiring_df['Signal Strength'] == 'High']) if 'Signal Strength' in hiring_df.columns else 0,
        'top_10_companies': records[:10]
    }
    
    return jsonify({'data': records, 'summary': summary})

@app.route('/api/conversation/people')
def api_conversation_people():
    """API endpoint for conversation signals - people"""
    data = load_data()
    people_df = data['people']
    
    if people_df.empty:
        return jsonify({'data': [], 'summary': {}})
    
    records = people_df.to_dict('records')
    
    summary = {
        'total_people': len(people_df),
        'total_engagement': int(people_df['Engagement Score'].sum()) if 'Engagement Score' in people_df.columns else 0,
        'platforms': people_df['Platform'].value_counts().to_dict() if 'Platform' in people_df.columns else {},
        'top_10_people': records[:10]
    }
    
    return jsonify({'data': records, 'summary': summary})

@app.route('/api/conversation/publishers')
def api_conversation_publishers():
    """API endpoint for conversation signals - publishers"""
    data = load_data()
    publishers_df = data['publishers']
    
    if publishers_df.empty:
        return jsonify({'data': [], 'summary': {}})
    
    records = publishers_df.to_dict('records')
    
    summary = {
        'total_publishers': len(publishers_df),
        'total_articles': int(publishers_df['Number of Articles'].sum()) if 'Number of Articles' in publishers_df.columns else 0,
        'top_publishers': records[:5]
    }
    
    return jsonify({'data': records, 'summary': summary})

@app.route('/api/stats')
def api_stats():
    """API endpoint for overall statistics"""
    data = load_data()
    
    stats = {
        'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'hiring_companies': len(data['hiring']) if not data['hiring'].empty else 0,
        'conversation_people': len(data['people']) if not data['people'].empty else 0,
        'publishers': len(data['publishers']) if not data['publishers'].empty else 0
    }
    
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

