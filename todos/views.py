from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import Todo, Category, Status, Priority
from .forms import TodoForm, CategoryForm, TodoFilterForm, TodoBulkActionForm, UserRegistrationForm
import json


def register_view(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('todos:todo_list')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def todo_list(request):
    """Main todo list view with filtering and pagination"""
    todos = Todo.objects.filter(user=request.user, is_archived=False)
    
    # Apply filters
    filter_form = TodoFilterForm(request.GET)
    if filter_form.is_valid():
        search = filter_form.cleaned_data.get('search')
        category = filter_form.cleaned_data.get('category')
        priority = filter_form.cleaned_data.get('priority')
        status = filter_form.cleaned_data.get('status')
        show_archived = filter_form.cleaned_data.get('show_archived')
        
        if search:
            todos = todos.filter(
                Q(title__icontains=search) | Q(description__icontains=search)
            )
        
        if category:
            todos = todos.filter(category=category)
        
        if priority:
            todos = todos.filter(priority=priority)
        
        if status:
            todos = todos.filter(status=status)
        
        if show_archived:
            todos = Todo.objects.filter(user=request.user, is_archived=True)
    
    # Pagination
    paginator = Paginator(todos, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get statistics
    stats = {
        'total': Todo.objects.filter(user=request.user, is_archived=False).count(),
        'completed': Todo.objects.filter(user=request.user, status=Status.COMPLETED, is_archived=False).count(),
        'pending': Todo.objects.filter(user=request.user, status=Status.PENDING, is_archived=False).count(),
        'in_progress': Todo.objects.filter(user=request.user, status=Status.IN_PROGRESS, is_archived=False).count(),
        'overdue': Todo.objects.filter(
            user=request.user,
            due_date__lt=timezone.now(),
            status__in=[Status.PENDING, Status.IN_PROGRESS],
            is_archived=False
        ).count(),
    }
    
    context = {
        'page_obj': page_obj,
        'filter_form': filter_form,
        'stats': stats,
        'categories': Category.objects.all(),
    }
    
    return render(request, 'todos/todo_list.html', context)


@login_required
def todo_detail(request, pk):
    """Detail view for a single todo"""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    return render(request, 'todos/todo_detail.html', {'todo': todo})


@login_required
def todo_create(request):
    """Create a new todo"""
    if request.method == 'POST':
        form = TodoForm(request.POST, user=request.user)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user
            todo.save()
            messages.success(request, 'Todo created successfully!')
            return redirect('todos:todo_detail', pk=todo.pk)
    else:
        form = TodoForm(user=request.user)
    
    return render(request, 'todos/todo_form.html', {
        'form': form,
        'title': 'Create Todo'
    })


@login_required
def todo_edit(request, pk):
    """Edit an existing todo"""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Todo updated successfully!')
            return redirect('todos:todo_detail', pk=todo.pk)
    else:
        form = TodoForm(instance=todo, user=request.user)
    
    return render(request, 'todos/todo_form.html', {
        'form': form,
        'title': 'Edit Todo',
        'todo': todo
    })


@login_required
def todo_delete(request, pk):
    """Delete a todo"""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    
    if request.method == 'POST':
        todo.delete()
        messages.success(request, 'Todo deleted successfully!')
        return redirect('todos:todo_list')
    
    return render(request, 'todos/todo_confirm_delete.html', {'todo': todo})


@login_required
def todo_toggle_status(request, pk):
    """Toggle todo status between pending and completed"""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    
    if todo.status == Status.COMPLETED:
        todo.status = Status.PENDING
        todo.completed_at = None
    else:
        todo.status = Status.COMPLETED
        todo.completed_at = timezone.now()
    
    todo.save()
    
    if request.headers.get('Accept') == 'application/json':
        return JsonResponse({
            'status': todo.status,
            'completed_at': todo.completed_at.isoformat() if todo.completed_at else None
        })
    
    return redirect('todos:todo_list')


@login_required
def todo_archive(request, pk):
    """Archive a todo"""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    todo.is_archived = True
    todo.save()
    messages.success(request, 'Todo archived successfully!')
    return redirect('todos:todo_list')


@login_required
def todo_unarchive(request, pk):
    """Unarchive a todo"""
    todo = get_object_or_404(Todo, pk=pk, user=request.user)
    todo.is_archived = False
    todo.save()
    messages.success(request, 'Todo unarchived successfully!')
    return redirect('todos:todo_list')


@login_required
def category_list(request):
    """List all categories"""
    categories = Category.objects.annotate(todo_count=Count('todos'))
    return render(request, 'todos/category_list.html', {'categories': categories})


@login_required
def category_create(request):
    """Create a new category"""
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created successfully!')
            return redirect('todos:category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'todos/category_form.html', {
        'form': form,
        'title': 'Create Category'
    })


@login_required
def category_edit(request, pk):
    """Edit an existing category"""
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('todos:category_list')
    else:
        form = CategoryForm(instance=category)
    
    return render(request, 'todos/category_form.html', {
        'form': form,
        'title': 'Edit Category',
        'category': category
    })


@login_required
def category_delete(request, pk):
    """Delete a category"""
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted successfully!')
        return redirect('todos:category_list')
    
    return render(request, 'todos/category_confirm_delete.html', {'category': category})


@login_required
@require_http_methods(["POST"])
def todo_bulk_action(request):
    """Handle bulk actions on todos"""
    form = TodoBulkActionForm(request.POST)
    
    if form.is_valid():
        action = form.cleaned_data['action']
        todo_ids = json.loads(form.cleaned_data['todo_ids'])
        
        todos = Todo.objects.filter(pk__in=todo_ids, user=request.user)
        
        if action == 'mark_completed':
            todos.update(status=Status.COMPLETED, completed_at=timezone.now())
            messages.success(request, f'{todos.count()} todos marked as completed!')
        elif action == 'mark_pending':
            todos.update(status=Status.PENDING, completed_at=None)
            messages.success(request, f'{todos.count()} todos marked as pending!')
        elif action == 'mark_in_progress':
            todos.update(status=Status.IN_PROGRESS, completed_at=None)
            messages.success(request, f'{todos.count()} todos marked as in progress!')
        elif action == 'archive':
            todos.update(is_archived=True)
            messages.success(request, f'{todos.count()} todos archived!')
        elif action == 'unarchive':
            todos.update(is_archived=False)
            messages.success(request, f'{todos.count()} todos unarchived!')
        elif action == 'delete':
            count = todos.count()
            todos.delete()
            messages.success(request, f'{count} todos deleted!')
    
    return redirect('todos:todo_list')


@login_required
def dashboard(request):
    """Dashboard view with statistics and recent todos"""
    user_todos = Todo.objects.filter(user=request.user, is_archived=False)
    
    # Statistics
    stats = {
        'total': user_todos.count(),
        'completed': user_todos.filter(status=Status.COMPLETED).count(),
        'pending': user_todos.filter(status=Status.PENDING).count(),
        'in_progress': user_todos.filter(status=Status.IN_PROGRESS).count(),
        'overdue': user_todos.filter(
            due_date__lt=timezone.now(),
            status__in=[Status.PENDING, Status.IN_PROGRESS]
        ).count(),
    }
    
    # Recent todos
    recent_todos = user_todos.order_by('-created_at')[:5]
    
    # Overdue todos
    overdue_todos = user_todos.filter(
        due_date__lt=timezone.now(),
        status__in=[Status.PENDING, Status.IN_PROGRESS]
    ).order_by('due_date')[:5]
    
    # Category distribution
    category_stats = Category.objects.annotate(
        todo_count=Count('todos', filter=Q(todos__user=request.user, todos__is_archived=False))
    ).filter(todo_count__gt=0).order_by('-todo_count')[:5]
    
    context = {
        'stats': stats,
        'recent_todos': recent_todos,
        'overdue_todos': overdue_todos,
        'category_stats': category_stats,
    }
    
    return render(request, 'todos/dashboard.html', context)