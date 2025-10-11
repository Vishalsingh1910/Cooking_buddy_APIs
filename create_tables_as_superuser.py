import os
import getpass
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

load_dotenv()

from app.models.post import Post, Like, Comment
from app.database.db import Base

def create_tables_with_superuser():
    """Create tables using PostgreSQL superuser"""
    
    print("Creating tables with superuser privileges...")
    print("=" * 50)
    
    # Get superuser credentials
    postgres_user = input("Enter PostgreSQL superuser name (default: postgres): ").strip() or "postgres"
    postgres_password = getpass.getpass("Enter PostgreSQL superuser password: ")
    
    # Create superuser connection string
    superuser_url = f"postgresql://{postgres_user}:{postgres_password}@localhost:5432/cookingbuddy"
    
    try:
        # Create engine with superuser
        engine = create_engine(superuser_url)
        
        # Test connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version()"))
            print(f"Connected to: {result.fetchone()[0]}")
        
        # Create all tables
        print("Creating tables...")
        Base.metadata.create_all(bind=engine)
        
        # Grant permissions to cookinguser
        print("Granting permissions to cookinguser...")
        with engine.connect() as conn:
            conn.execute(text("GRANT USAGE ON SCHEMA public TO cookinguser"))
            conn.execute(text("GRANT CREATE ON SCHEMA public TO cookinguser"))
            conn.execute(text("GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO cookinguser"))
            conn.execute(text("GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO cookinguser"))
            conn.execute(text("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO cookinguser"))
            conn.execute(text("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO cookinguser"))
            conn.commit()
        
        print("✅ Tables created successfully!")
        print("✅ Permissions granted to cookinguser!")
        
        # Test with regular user
        print("Testing connection with cookinguser...")
        regular_url = os.getenv("DATABASE_URL")
        test_engine = create_engine(regular_url)
        
        with test_engine.connect() as conn:
            result = conn.execute(text("SELECT COUNT(*) FROM posts"))
            print(f"✅ cookinguser can access tables! Posts count: {result.fetchone()[0]}")
        
        print("\n🎉 Database setup completed successfully!")
        print("You can now run your application with: python main.py")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure PostgreSQL is running")
        print("2. Verify the superuser credentials")
        print("3. Ensure the 'cookingbuddy' database exists")
        print("4. Check if 'cookinguser' exists")

if __name__ == "__main__":
    create_tables_with_superuser()