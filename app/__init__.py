from flask import Flask
from flask_login import LoginManager
from config import config
from app.models import db

login_manager = LoginManager()

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    # Register blueprints
    from app.routes import auth, jobs, user
    app.register_blueprint(auth.auth_bp)
    app.register_blueprint(jobs.jobs_bp)
    app.register_blueprint(user.user_bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    # User loader for flask-login
    from app.models import User
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    return app
