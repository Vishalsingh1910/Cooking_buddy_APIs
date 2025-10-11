import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import sys
import getpass

def setup_database():
    """Setup database, user, and permissions"""
    
    DB_NAME = "cookingbuddy"
    DB_USER = "cookinguser"
    DB_PASSWORD = "mycookingbuddy"
    
    try:
        postgres_user = input("Enter PostgreSQL superuser name (default: postgres): ").strip() or "postgres"
        postgres_password = getpass.getpass("Enter PostgreSQL superuser password: ")
        
        print("Connecting to PostgreSQL as superuser...")
        
        try:
            conn = psycopg2.connect(
                host="localhost",
                port="5432",
                user=postgres_user,
                password=postgres_password
            )
            print(f"Connected successfully as {postgres_user}")
        except psycopg2.OperationalError as e:
            print(f"Failed to connect: {e}")
            print("\nTroubleshooting tips:")
            print("1. Make sure PostgreSQL is running")
            print("2. Check if the username and password are correct")
            print("3. Verify PostgreSQL is listening on localhost:5432")
            return False
        
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        # Check if database exists
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,))
        if not cursor.fetchone():
            print(f"Creating database '{DB_NAME}'...")
            cursor.execute(f'CREATE DATABASE "{DB_NAME}"')
            print("Database created successfully!")
        else:
            print(f"Database '{DB_NAME}' already exists.")
        
        # Check if user exists
        cursor.execute("SELECT 1 FROM pg_roles WHERE rolname = %s", (DB_USER,))
        if not cursor.fetchone():
            print(f"Creating user '{DB_USER}'...")
            cursor.execute(f"CREATE ROLE {DB_USER} LOGIN PASSWORD %s", (DB_PASSWORD,))
            print("User created successfully!")
        else:
            print(f"User '{DB_USER}' already exists.")
        
        # Grant privileges
        print("Granting privileges...")
        cursor.execute(f'GRANT ALL PRIVILEGES ON DATABASE "{DB_NAME}" TO {DB_USER}')
        
        cursor.close()
        conn.close()
        
        # Connect to the specific database to grant schema privileges
        print(f"Connecting to '{DB_NAME}' database to set schema permissions...")
        conn = psycopg2.connect(
            host="localhost",
            port="5432",
            database=DB_NAME,
            user="postgres"  # Use the working superuser
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        # Grant schema privileges
        cursor.execute(f"GRANT USAGE ON SCHEMA public TO {DB_USER}")
        cursor.execute(f"GRANT CREATE ON SCHEMA public TO {DB_USER}")
        cursor.execute(f"GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO {DB_USER}")
        cursor.execute(f"GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO {DB_USER}")
        
        # Set default privileges for future objects
        cursor.execute(f"ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO {DB_USER}")
        cursor.execute(f"ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO {DB_USER}")
        
        cursor.close()
        conn.close()
        
        print("Database setup completed successfully!")
        print(f"Database: {DB_NAME}")
        print(f"User: {DB_USER}")
        print(f"Connection string: postgresql://{DB_USER}:{DB_PASSWORD}@localhost:5432/{DB_NAME}")
        
        return True
        
    except Exception as e:
        print(f"Error setting up database: {e}")
        return False

if __name__ == "__main__":
    if setup_database():
        print("\nNow you can run: python init_db.py")
    else:
        print("\nPlease check your PostgreSQL installation and try again.")
        sys.exit(1)