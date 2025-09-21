# Quick Start with PostgreSQL

## Option 1: Using Docker (Recommended)

### Prerequisites
- Docker and Docker Compose installed

### Steps
1. **Start PostgreSQL with Docker**:
   ```bash
   docker-compose up -d db
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the setup script**:
   ```bash
   python setup_postgres.py
   ```

4. **Start the application**:
   ```bash
   python manage.py runserver
   ```

## Option 2: Local PostgreSQL Installation

### Prerequisites
- PostgreSQL installed locally
- Python 3.8+ installed

### Steps
1. **Install PostgreSQL** (if not already installed):
   - Windows: Download from [postgresql.org](https://www.postgresql.org/download/)
   - macOS: `brew install postgresql`
   - Ubuntu: `sudo apt-get install postgresql postgresql-contrib`

2. **Start PostgreSQL service**:
   - Windows: Start PostgreSQL service from Services
   - macOS: `brew services start postgresql`
   - Ubuntu: `sudo systemctl start postgresql`

3. **Create database**:
   ```bash
   # Connect to PostgreSQL
   psql -U postgres
   
   # Create database
   CREATE DATABASE todolist_db;
   
   # Exit
   \q
   ```

4. **Run the setup script**:
   ```bash
   python setup_postgres.py
   ```

5. **Start the application**:
   ```bash
   python manage.py runserver
   ```

## Option 3: Manual Configuration

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Create .env file**:
   ```env
   DB_NAME=todolist_db
   DB_USER=postgres
   DB_PASSWORD=your_postgres_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

3. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py create_sample_data
   ```

4. **Start the application**:
   ```bash
   python manage.py runserver
   ```

## Access the Application

- **URL**: http://127.0.0.1:8000
- **Demo User**: demo / demo123
- **Admin User**: admin / admin123

## Troubleshooting

### Common Issues

1. **"psycopg2 not found"**:
   ```bash
   pip install psycopg2-binary
   ```

2. **"Connection refused"**:
   - Make sure PostgreSQL is running
   - Check if port 5432 is available

3. **"Authentication failed"**:
   - Check username and password in .env file
   - Make sure the user has proper privileges

4. **"Database does not exist"**:
   - Create the database manually or run the setup script

### Useful Commands

```bash
# Check PostgreSQL status
pg_ctl status

# Connect to PostgreSQL
psql -U postgres

# List databases
psql -U postgres -c "\l"

# Drop and recreate database
psql -U postgres -c "DROP DATABASE IF EXISTS todolist_db;"
psql -U postgres -c "CREATE DATABASE todolist_db;"
```

## Production Deployment

For production, consider:

1. **Environment Variables**: Use proper environment variable management
2. **Database Security**: Use strong passwords and SSL connections
3. **Connection Pooling**: Implement connection pooling for better performance
4. **Backup Strategy**: Set up regular database backups
5. **Monitoring**: Monitor database performance and health

## Support

If you encounter issues:
1. Check the PostgreSQL logs
2. Verify your .env configuration
3. Ensure all dependencies are installed
4. Check Django logs for specific error messages

The application will automatically detect PostgreSQL configuration and use it, otherwise it will fall back to SQLite for development.
