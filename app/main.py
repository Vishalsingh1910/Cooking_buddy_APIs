"""Main Flask application factory"""
from flask import Flask
from flask_cors import CORS
from app.config import config
from app.api.recipe_routes import recipe_bp
from app.api.post_routes import post_bp
from app.database.db import create_tables
import os

def create_app(config_name=None):
    """Application factory pattern"""
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'default')
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Enable CORS
    CORS(app)
    
    # Initialize database tables
    with app.app_context():
        create_tables()
    
    # Register blueprints
    app.register_blueprint(recipe_bp)
    app.register_blueprint(post_bp)
    
    # Health check endpoint
    @app.route('/health')
    def health_check():
        return {"status": "healthy", "message": "API is running"}
    
    # Root endpoint with API documentation
    @app.route('/')
    def root():
        return {
            "message": "Welcome to the Recipe & Post API",
            "endpoints": {
                "health": "/health",
                "recipe_generation": "/api/recipe/generate",
                "posts": {
                    "create": "POST /api/posts/",
                    "list": "GET /api/posts/",
                    "get": "GET /api/posts/{id}",
                    "delete": "DELETE /api/posts/{id}",
                    "like": "POST /api/posts/{id}/like",
                    "comment": "POST /api/posts/{id}/comment"
                }
            }
        }
    
    return app