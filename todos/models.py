from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.validators import MinLengthValidator, MaxLengthValidator


class Priority(models.TextChoices):
    """Priority choices for todos"""
    LOW = 'low', 'Low'
    MEDIUM = 'medium', 'Medium'
    HIGH = 'high', 'High'
    URGENT = 'urgent', 'Urgent'


class Status(models.TextChoices):
    """Status choices for todos"""
    PENDING = 'pending', 'Pending'
    IN_PROGRESS = 'in_progress', 'In Progress'
    COMPLETED = 'completed', 'Completed'
    CANCELLED = 'cancelled', 'Cancelled'


class Category(models.Model):
    """Category model for organizing todos"""
    name = models.CharField(
        max_length=100,
        unique=True,
        validators=[
            MinLengthValidator(2),
            MaxLengthValidator(100)
        ]
    )
    color = models.CharField(
        max_length=7,
        default='#007bff',
        help_text='Hex color code for the category'
    )
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Todo(models.Model):
    """Main Todo model"""
    title = models.CharField(
        max_length=200,
        validators=[
            MinLengthValidator(3),
            MaxLengthValidator(200)
        ]
    )
    description = models.TextField(
        blank=True,
        null=True,
        validators=[MaxLengthValidator(1000)]
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='todos'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='todos'
    )
    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )
    status = models.CharField(
        max_length=15,
        choices=Status.choices,
        default=Status.PENDING
    )
    due_date = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_archived = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['due_date']),
            models.Index(fields=['priority']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        """Override save to set completed_at when status changes to completed"""
        if self.status == Status.COMPLETED and not self.completed_at:
            self.completed_at = timezone.now()
        elif self.status != Status.COMPLETED:
            self.completed_at = None
        super().save(*args, **kwargs)

    @property
    def is_overdue(self):
        """Check if todo is overdue"""
        if self.due_date and self.status not in [Status.COMPLETED, Status.CANCELLED]:
            return timezone.now() > self.due_date
        return False

    @property
    def days_until_due(self):
        """Get days until due date"""
        if self.due_date:
            delta = self.due_date - timezone.now()
            return delta.days
        return None


class TodoAttachment(models.Model):
    """Model for file attachments to todos"""
    todo = models.ForeignKey(
        Todo,
        on_delete=models.CASCADE,
        related_name='attachments'
    )
    file = models.FileField(upload_to='todo_attachments/')
    filename = models.CharField(max_length=255)
    file_size = models.PositiveIntegerField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.todo.title} - {self.filename}"

    def save(self, *args, **kwargs):
        """Override save to set filename and file_size"""
        if not self.filename:
            self.filename = self.file.name
        if not self.file_size:
            self.file_size = self.file.size
        super().save(*args, **kwargs)