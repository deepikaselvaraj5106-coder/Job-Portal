import os
from flask import render_template
from app import create_app, db
from app.models import Job

# Create application
app = create_app(os.getenv('FLASK_ENV', 'development'))

@app.route('/')
def index():
    """Home page"""
    # Get recent jobs
    recent_jobs = Job.query.filter_by(is_active=True, is_filled=False).order_by(
        Job.created_at.desc()
    ).limit(6).all()
    
    return render_template('index.html', recent_jobs=recent_jobs)

@app.shell_context_processor
def make_shell_context():
    """Make database objects available in flask shell"""
    return {'db': db}

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
