from django.urls import path
from . import views

app_name = 'todos'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Authentication
    path('register/', views.register_view, name='register'),
    
    # Todo URLs
    path('todos/', views.todo_list, name='todo_list'),
    path('todos/create/', views.todo_create, name='todo_create'),
    path('todos/<int:pk>/', views.todo_detail, name='todo_detail'),
    path('todos/<int:pk>/edit/', views.todo_edit, name='todo_edit'),
    path('todos/<int:pk>/delete/', views.todo_delete, name='todo_delete'),
    path('todos/<int:pk>/toggle-status/', views.todo_toggle_status, name='todo_toggle_status'),
    path('todos/<int:pk>/archive/', views.todo_archive, name='todo_archive'),
    path('todos/<int:pk>/unarchive/', views.todo_unarchive, name='todo_unarchive'),
    path('todos/bulk-action/', views.todo_bulk_action, name='todo_bulk_action'),
    
    # Category URLs
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.category_create, name='category_create'),
    path('categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
]
