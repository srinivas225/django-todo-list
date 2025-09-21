#!/usr/bin/env python
"""
PostgreSQL Setup Script for Todo List Application
This script helps you set up PostgreSQL for the Django application.
"""

import os
import subprocess
import sys
from pathlib import Path

def create_env_file():
    """Create .env file with PostgreSQL configuration"""
    env_content = """# Database Configuration
DB_NAME=todolist_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Django Configuration
SECRET_KEY=django-insecure-qhoro%&rmdv0rab@_ip^=ck_w@v+z7bj25z!tmy%wj6^8h5i8h
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
"""
    
    env_file = Path('.env')
    if not env_file.exists():
        with open(env_file, 'w') as f:
            f.write(env_content)
        print("✅ Created .env file with PostgreSQL configuration")
        print("📝 Please update the DB_PASSWORD in .env file with your PostgreSQL password")
    else:
        print("⚠️  .env file already exists")

def check_postgres_connection():
    """Check if PostgreSQL is accessible"""
    try:
        import psycopg2
        from decouple import config
        
        # Try to connect to PostgreSQL
        conn = psycopg2.connect(
            host=config('DB_HOST', default='localhost'),
            port=config('DB_PORT', default='5432'),
            user=config('DB_USER', default='postgres'),
            password=config('DB_PASSWORD', default='postgres'),
            database='postgres'  # Connect to default postgres database first
        )
        conn.close()
        print("✅ PostgreSQL connection successful")
        return True
    except ImportError:
        print("❌ psycopg2 not installed. Run: pip install psycopg2-binary")
        return False
    except Exception as e:
        print(f"❌ PostgreSQL connection failed: {e}")
        print("📋 Please ensure PostgreSQL is running and credentials are correct")
        return False

def create_database():
    """Create the todolist database"""
    try:
        import psycopg2
        from decouple import config
        
        # Connect to PostgreSQL
        conn = psycopg2.connect(
            host=config('DB_HOST', default='localhost'),
            port=config('DB_PORT', default='5432'),
            user=config('DB_USER', default='postgres'),
            password=config('DB_PASSWORD', default='postgres'),
            database='postgres'
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        # Check if database exists
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (config('DB_NAME', default='todolist_db'),))
        if cursor.fetchone():
            print("✅ Database already exists")
        else:
            # Create database
            cursor.execute(f"CREATE DATABASE {config('DB_NAME', default='todolist_db')}")
            print("✅ Database created successfully")
        
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Database creation failed: {e}")
        return False

def run_migrations():
    """Run Django migrations"""
    try:
        print("🔄 Running Django migrations...")
        subprocess.run([sys.executable, 'manage.py', 'makemigrations'], check=True)
        subprocess.run([sys.executable, 'manage.py', 'migrate'], check=True)
        print("✅ Migrations completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Migration failed: {e}")
        return False

def create_sample_data():
    """Create sample data"""
    try:
        print("🔄 Creating sample data...")
        subprocess.run([sys.executable, 'manage.py', 'create_sample_data'], check=True)
        print("✅ Sample data created successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Sample data creation failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 PostgreSQL Setup for Todo List Application")
    print("=" * 50)
    
    # Step 1: Create .env file
    print("\n📝 Step 1: Creating .env file...")
    create_env_file()
    
    # Step 2: Check PostgreSQL connection
    print("\n🔌 Step 2: Checking PostgreSQL connection...")
    if not check_postgres_connection():
        print("\n❌ Setup failed. Please check PostgreSQL installation and configuration.")
        return False
    
    # Step 3: Create database
    print("\n🗄️  Step 3: Creating database...")
    if not create_database():
        print("\n❌ Setup failed. Could not create database.")
        return False
    
    # Step 4: Run migrations
    print("\n🔄 Step 4: Running migrations...")
    if not run_migrations():
        print("\n❌ Setup failed. Could not run migrations.")
        return False
    
    # Step 5: Create sample data
    print("\n📊 Step 5: Creating sample data...")
    create_sample_data()  # This is optional, so we don't fail if it doesn't work
    
    print("\n🎉 PostgreSQL setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Update the DB_PASSWORD in .env file with your actual PostgreSQL password")
    print("2. Run: python manage.py runserver")
    print("3. Visit: http://127.0.0.1:8000")
    print("\n🔑 Demo credentials:")
    print("Username: demo")
    print("Password: demo123")
    
    return True

if __name__ == "__main__":
    main()
