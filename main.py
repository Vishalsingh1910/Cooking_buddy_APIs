#!/usr/bin/env python3
"""
Main entry point for the Recipe & Post API
Run with: python main.py
Set environment variable: GEMINI_API_KEY="YOUR_API_KEY_HERE"
"""

from app.main import create_app
from app.config import Config
import os

# Create the Flask app
app = create_app()

if __name__ == "__main__":
    # Run the application
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )
