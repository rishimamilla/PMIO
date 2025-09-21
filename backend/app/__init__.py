"""
PM Internship Scheme AI/ML Matchmaking System - Flask Application
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import os

# Initialize extensions
db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()
bcrypt = Bcrypt()
cors = CORS()
limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

def create_app():
    """Create and configure the Flask application"""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL', 
        'postgresql://pmis_user:pmis_password@localhost:5432/pmis_matchmaking'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'jwt-secret-string')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = False  # Tokens don't expire for demo
    
    # Initialize extensions with app
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    bcrypt.init_app(app)
    cors.init_app(app)
    limiter.init_app(app)
    
    # Register blueprints
    from app.auth.routes import auth_bp
    from app.candidates.routes import candidates_bp
    from app.companies.routes import companies_bp
    from app.internships.routes import internships_bp
    from app.applications.routes import applications_bp
    from app.matching.routes import matching_bp
    from app.admin.routes import admin_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(candidates_bp, url_prefix='/api/candidates')
    app.register_blueprint(companies_bp, url_prefix='/api/companies')
    app.register_blueprint(internships_bp, url_prefix='/api/internships')
    app.register_blueprint(applications_bp, url_prefix='/api/applications')
    app.register_blueprint(matching_bp, url_prefix='/api/matching')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    
    # Health check endpoint
    @app.route('/api/health')
    def health_check():
        return {'status': 'healthy', 'message': 'PMIS Matchmaking System is running'}
    
    # Root endpoint
    @app.route('/')
    def root():
        return {
            'message': 'PM Internship Scheme AI/ML Matchmaking System',
            'version': '1.0.0',
            'status': 'running'
        }
    
    return app