from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from todos.models import Category, Todo, Priority, Status
from django.utils import timezone
from datetime import timedelta


class Command(BaseCommand):
    help = 'Create sample data for the todo application'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create demo user if it doesn't exist
        user, created = User.objects.get_or_create(
            username='demo',
            defaults={
                'email': 'demo@example.com',
                'first_name': 'Demo',
                'last_name': 'User',
                'is_active': True,
            }
        )
        if created:
            user.set_password('demo123')
            user.save()
            self.stdout.write(self.style.SUCCESS('Created demo user'))
        else:
            self.stdout.write('Demo user already exists')

        # Create categories
        categories_data = [
            {'name': 'Work', 'color': '#007bff', 'description': 'Work-related tasks'},
            {'name': 'Personal', 'color': '#28a745', 'description': 'Personal tasks and errands'},
            {'name': 'Shopping', 'color': '#ffc107', 'description': 'Shopping lists and purchases'},
            {'name': 'Health', 'color': '#dc3545', 'description': 'Health and fitness tasks'},
            {'name': 'Learning', 'color': '#6f42c1', 'description': 'Educational and learning tasks'},
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create sample todos
        todos_data = [
            {
                'title': 'Complete project proposal',
                'description': 'Write and submit the quarterly project proposal for Q1',
                'category': categories[0],  # Work
                'priority': Priority.HIGH,
                'status': Status.IN_PROGRESS,
                'due_date': timezone.now() + timedelta(days=3),
            },
            {
                'title': 'Buy groceries',
                'description': 'Milk, bread, eggs, vegetables for the week',
                'category': categories[2],  # Shopping
                'priority': Priority.MEDIUM,
                'status': Status.PENDING,
                'due_date': timezone.now() + timedelta(days=1),
            },
            {
                'title': 'Schedule dentist appointment',
                'description': 'Call the dentist to schedule a cleaning',
                'category': categories[3],  # Health
                'priority': Priority.MEDIUM,
                'status': Status.PENDING,
                'due_date': timezone.now() + timedelta(days=7),
            },
            {
                'title': 'Learn Django REST Framework',
                'description': 'Complete the Django REST Framework tutorial',
                'category': categories[4],  # Learning
                'priority': Priority.HIGH,
                'status': Status.IN_PROGRESS,
                'due_date': timezone.now() + timedelta(days=14),
            },
            {
                'title': 'Plan weekend trip',
                'description': 'Research destinations and book accommodation',
                'category': categories[1],  # Personal
                'priority': Priority.LOW,
                'status': Status.PENDING,
                'due_date': timezone.now() + timedelta(days=21),
            },
            {
                'title': 'Review team performance',
                'description': 'Conduct quarterly performance reviews with team members',
                'category': categories[0],  # Work
                'priority': Priority.URGENT,
                'status': Status.PENDING,
                'due_date': timezone.now() + timedelta(days=2),
            },
            {
                'title': 'Update resume',
                'description': 'Add recent projects and skills to resume',
                'category': categories[1],  # Personal
                'priority': Priority.MEDIUM,
                'status': Status.COMPLETED,
                'due_date': timezone.now() - timedelta(days=1),
            },
            {
                'title': 'Organize home office',
                'description': 'Clean and organize the home office space',
                'category': categories[1],  # Personal
                'priority': Priority.LOW,
                'status': Status.PENDING,
                'due_date': timezone.now() + timedelta(days=5),
            },
            {
                'title': 'Prepare presentation slides',
                'description': 'Create slides for the client presentation next week',
                'category': categories[0],  # Work
                'priority': Priority.HIGH,
                'status': Status.IN_PROGRESS,
                'due_date': timezone.now() + timedelta(days=4),
            },
            {
                'title': 'Read programming book',
                'description': 'Finish reading Clean Code by Robert Martin',
                'category': categories[4],  # Learning
                'priority': Priority.LOW,
                'status': Status.PENDING,
                'due_date': timezone.now() + timedelta(days=30),
            },
        ]

        for todo_data in todos_data:
            todo, created = Todo.objects.get_or_create(
                title=todo_data['title'],
                user=user,
                defaults=todo_data
            )
            if created:
                self.stdout.write(f'Created todo: {todo.title}')

        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data!')
        )
        self.stdout.write('Demo user credentials:')
        self.stdout.write('Username: demo')
        self.stdout.write('Password: demo123')

