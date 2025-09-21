# PostgreSQL Setup Guide for Todo List Application

This guide will help you configure the Django Todo List application to use PostgreSQL instead of SQLite.

## Prerequisites

1. **PostgreSQL Installation**
   - Download and install PostgreSQL from [https://www.postgresql.org/download/](https://www.postgresql.org/download/)
   - For Windows: Download the installer from the official website
   - For macOS: Use Homebrew: `brew install postgresql`
   - For Ubuntu/Debian: `sudo apt-get install postgresql postgresql-contrib`

2. **Python Dependencies**
   - Install the required Python packages: `pip install -r requirements.txt`

## Step 1: Install PostgreSQL

### Windows
1. Download PostgreSQL installer from the official website
2. Run the installer and follow the setup wizard
3. Remember the password you set for the `postgres` user
4. Make sure PostgreSQL service is running

### macOS
```bash
# Install PostgreSQL using Homebrew
brew install postgresql

# Start PostgreSQL service
brew services start postgresql

# Create a database user (optional)
createuser -s postgres
```

### Ubuntu/Debian
```bash
# Install PostgreSQL
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib

# Start PostgreSQL service
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Switch to postgres user and create a database
sudo -u postgres psql
```

## Step 2: Create Database and User

### Option A: Using psql command line
```sql
-- Connect to PostgreSQL as superuser
psql -U postgres

-- Create database
CREATE DATABASE todolist_db;

-- Create user (optional - you can use postgres user)
CREATE USER todolist_user WITH PASSWORD 'your_secure_password';

-- Grant privileges
GRANT ALL PRIVILEGES ON DATABASE todolist_db TO todolist_user;

-- Exit psql
\q
```

### Option B: Using pgAdmin (GUI)
1. Open pgAdmin
2. Connect to your PostgreSQL server
3. Right-click on "Databases" → "Create" → "Database"
4. Name: `todolist_db`
5. Click "Save"

## Step 3: Configure Environment Variables

Create a `.env` file in your project root directory:

```env
# Database Configuration
DB_NAME=todolist_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432

# Django Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

**Important:** Replace `your_postgres_password` with your actual PostgreSQL password.

## Step 4: Install Python Dependencies

```bash
# Install the updated requirements
pip install -r requirements.txt
```

## Step 5: Run Migrations

```bash
# Create and apply migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Create sample data
python manage.py create_sample_data
```

## Step 6: Start the Application

```bash
python manage.py runserver
```

## Database Configuration Options

### Development (Local PostgreSQL)
```env
DB_NAME=todolist_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### Production (Cloud PostgreSQL - Heroku, AWS RDS, etc.)
```env
DB_NAME=your_production_db
DB_USER=your_production_user
DB_PASSWORD=your_secure_production_password
DB_HOST=your-db-host.amazonaws.com
DB_PORT=5432
```

### Docker PostgreSQL
```env
DB_NAME=todolist_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432
```

## Troubleshooting

### Common Issues

1. **Connection Refused**
   - Make sure PostgreSQL service is running
   - Check if the port 5432 is not blocked
   - Verify the host and port in your `.env` file

2. **Authentication Failed**
   - Double-check your username and password
   - Make sure the user has proper privileges on the database

3. **Database Does Not Exist**
   - Create the database using the SQL commands above
   - Check the database name in your `.env` file

4. **Permission Denied**
   - Grant proper privileges to your user
   - Make sure the user can connect to the database

### Useful PostgreSQL Commands

```sql
-- List all databases
\l

-- Connect to a database
\c database_name

-- List all tables
\dt

-- Describe a table
\d table_name

-- Exit psql
\q
```

## Performance Considerations

### For Production
1. **Connection Pooling**: Consider using pgbouncer for connection pooling
2. **Indexing**: The application already includes database indexes for performance
3. **Backup**: Set up regular database backups
4. **Monitoring**: Monitor database performance and query execution

### Database Indexes (Already Included)
- User and status index for todos
- Due date index for todos
- Priority index for todos

## Security Best Practices

1. **Environment Variables**: Never commit `.env` files to version control
2. **Strong Passwords**: Use strong, unique passwords for database users
3. **Network Security**: Restrict database access to specific IP addresses
4. **SSL**: Use SSL connections in production
5. **Regular Updates**: Keep PostgreSQL updated to the latest version

## Migration from SQLite to PostgreSQL

If you already have data in SQLite and want to migrate:

1. **Export data from SQLite**:
   ```bash
   python manage.py dumpdata --natural-foreign --natural-primary > data.json
   ```

2. **Switch to PostgreSQL** (configure `.env` file)

3. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

4. **Load data into PostgreSQL**:
   ```bash
   python manage.py loaddata data.json
   ```

## Support

If you encounter any issues:
1. Check the PostgreSQL logs
2. Verify your `.env` configuration
3. Ensure all dependencies are installed
4. Check Django logs for specific error messages

The application will automatically detect if PostgreSQL is configured and use it, otherwise it will fall back to SQLite for development.
