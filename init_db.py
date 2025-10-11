import os
from dotenv import load_dotenv

load_dotenv()

from app.database.db import create_tables
from app.models.post import Post, Like, Comment

def init_database():
    create_tables()

if __name__ == "__main__":
    init_database()