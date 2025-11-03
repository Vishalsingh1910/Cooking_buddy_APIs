"""Application configuration"""
import os
from typing import Optional

class Config:
    """Base configuration class"""
    GEMINI_API_KEY: Optional[str] = os.environ.get("GEMINI_API_KEY")
    DEBUG: bool = os.environ.get("DEBUG", "False").lower() == "true"
    HOST: str = os.environ.get("HOST", "0.0.0.0")
    PORT: int = int(os.environ.get("PORT", 5000))

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False

# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}