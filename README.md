# Django Todo List Application

A modern, full-featured todo list application built with Django and Bootstrap 5, featuring user authentication, category management, priority levels, and a responsive design.

## 🚀 Features

### Core Functionality
- ✅ **User Authentication** - Registration, login, and user management
- ✅ **Todo Management** - Create, read, update, and delete todos
- ✅ **Category System** - Color-coded categories for organization
- ✅ **Priority Levels** - Low, Medium, High, and Urgent priorities
- ✅ **Status Tracking** - Pending, In Progress, Completed, and Cancelled
- ✅ **Due Dates** - Set and track due dates with overdue detection
- ✅ **Search & Filter** - Advanced filtering and search capabilities
- ✅ **Bulk Actions** - Manage multiple todos at once

### User Interface
- 🎨 **Modern Design** - Clean, responsive Bootstrap 5 interface
- 📱 **Mobile Friendly** - Works perfectly on all device sizes
- 🎯 **Intuitive Navigation** - Easy-to-use dashboard and navigation
- 🌈 **Color Coding** - Visual priority and status indicators
- ⚡ **Interactive Elements** - AJAX toggles and real-time updates

### Technical Features
- 🗄️ **Database Support** - SQLite (development) and PostgreSQL (production)
- 🔒 **Security** - CSRF protection, user authentication, input validation
- 📊 **Admin Interface** - Full Django admin panel
- 🚀 **Performance** - Database indexing and optimized queries
- 🐳 **Docker Support** - Easy deployment with Docker Compose

## 📋 Requirements

- Python 3.8+
- Django 4.2+
- PostgreSQL (optional, for production)
- Modern web browser

## 🛠️ Installation

### Option 1: Quick Start (SQLite)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/django-todo-list.git
   cd django-todo-list
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create sample data**
   ```bash
   python manage.py create_sample_data
   ```

6. **Start the server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open http://127.0.0.1:8000 in your browser
   - Login with demo credentials: `demo` / `demo123`

### Option 2: PostgreSQL Setup

1. **Install PostgreSQL** (if not already installed)
   - Windows: Download from [postgresql.org](https://www.postgresql.org/download/)
   - macOS: `brew install postgresql`
   - Ubuntu: `sudo apt-get install postgresql postgresql-contrib`

2. **Run the setup script**
   ```bash
   python setup_postgres.py
   ```

3. **Start the server**
   ```bash
   python manage.py runserver
   ```

### Option 3: Docker Setup

1. **Start PostgreSQL with Docker**
   ```bash
   docker-compose up -d db
   ```

2. **Run the setup script**
   ```bash
   python setup_postgres.py
   ```

3. **Start the application**
   ```bash
   python manage.py runserver
   ```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Database Configuration (for PostgreSQL)
DB_NAME=todolist_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

# Django Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Database Configuration

The application automatically detects PostgreSQL configuration. If no PostgreSQL is configured, it falls back to SQLite for development.

## 📱 Usage

### Dashboard
- View statistics and recent todos
- Quick access to all features
- Overview of overdue items

### Todo Management
- **Create Todos**: Add new tasks with descriptions, categories, and due dates
- **Edit Todos**: Update existing todos
- **Delete Todos**: Remove completed or unnecessary todos
- **Toggle Status**: Mark todos as complete/incomplete
- **Bulk Actions**: Select multiple todos for batch operations

### Category Management
- **Create Categories**: Add color-coded categories
- **Edit Categories**: Update category names and colors
- **Delete Categories**: Remove unused categories

### Filtering and Search
- **Search**: Find todos by title or description
- **Filter by Category**: Show todos from specific categories
- **Filter by Priority**: Filter by priority level
- **Filter by Status**: Show todos by completion status

## 🗄️ Database Models

### Todo Model
- `title` - Todo title (required)
- `description` - Detailed description (optional)
- `user` - Owner of the todo (foreign key)
- `category` - Category assignment (foreign key)
- `priority` - Priority level (choices)
- `status` - Current status (choices)
- `due_date` - Due date and time (optional)
- `completed_at` - Completion timestamp
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp
- `is_archived` - Archive status

### Category Model
- `name` - Category name (unique)
- `color` - Hex color code for display
- `description` - Category description
- `created_at` - Creation timestamp
- `updated_at` - Last update timestamp

## 🚀 Deployment

### Production Deployment

1. **Set up PostgreSQL database**
2. **Configure environment variables**
3. **Install dependencies**
4. **Run migrations**
5. **Collect static files**
6. **Deploy with Gunicorn**

```bash
# Install production dependencies
pip install gunicorn whitenoise

# Collect static files
python manage.py collectstatic

# Run with Gunicorn
gunicorn todolist_project.wsgi:application
```

### Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# Or build individual containers
docker build -t django-todo-list .
docker run -p 8000:8000 django-todo-list
```

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Run with coverage
coverage run --source='.' manage.py test
coverage report
coverage html
```

## 📊 Admin Interface

Access the Django admin panel at `/admin/` with superuser credentials:

```bash
# Create superuser
python manage.py createsuperuser
```

## 🔒 Security Features

- CSRF protection on all forms
- User authentication and authorization
- Input validation and sanitization
- SQL injection prevention
- XSS protection

## 🎨 Customization

### Styling
- Modify `static/css/style.css` for custom styles
- Update Bootstrap theme in templates
- Add custom JavaScript in `static/js/main.js`

### Functionality
- Add new models in `todos/models.py`
- Create new views in `todos/views.py`
- Add new templates in `templates/`

## 📝 API Endpoints

The application provides RESTful URLs:

- `/` - Dashboard
- `/todos/` - Todo list
- `/todos/create/` - Create todo
- `/todos/<id>/` - Todo detail
- `/todos/<id>/edit/` - Edit todo
- `/todos/<id>/delete/` - Delete todo
- `/categories/` - Category list
- `/categories/create/` - Create category
- `/admin/` - Admin interface

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Django framework
- Bootstrap 5 for UI components
- Font Awesome for icons
- PostgreSQL for database support

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/django-todo-list/issues) page
2. Create a new issue with detailed information
3. Check the documentation and troubleshooting guides

## 🎯 Roadmap

- [ ] REST API endpoints
- [ ] Mobile app integration
- [ ] Real-time notifications
- [ ] File attachments
- [ ] Team collaboration features
- [ ] Advanced reporting
- [ ] Theme customization
- [ ] Export/Import functionality

---

**Built with ❤️ using Django and Bootstrap**
