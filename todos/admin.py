from django.contrib import admin
from django.utils.html import format_html
from .models import Todo, Category, TodoAttachment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'color_display', 'todo_count', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    def color_display(self, obj):
        return format_html(
            '<span style="color: {}; font-weight: bold;">●</span> {}',
            obj.color,
            obj.color
        )
    color_display.short_description = 'Color'
    
    def todo_count(self, obj):
        return obj.todos.count()
    todo_count.short_description = 'Todo Count'


class TodoAttachmentInline(admin.TabularInline):
    model = TodoAttachment
    extra = 0
    readonly_fields = ['filename', 'file_size', 'uploaded_at']


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = [
        'title', 'user', 'category', 'priority', 'status', 
        'due_date', 'is_overdue_display', 'created_at'
    ]
    list_filter = [
        'status', 'priority', 'category', 'is_archived', 
        'created_at', 'due_date'
    ]
    search_fields = ['title', 'description', 'user__username']
    readonly_fields = ['created_at', 'updated_at', 'completed_at']
    list_editable = ['status', 'priority']
    inlines = [TodoAttachmentInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'user', 'category')
        }),
        ('Status & Priority', {
            'fields': ('status', 'priority', 'is_archived')
        }),
        ('Dates', {
            'fields': ('due_date', 'completed_at', 'created_at', 'updated_at')
        }),
    )
    
    def is_overdue_display(self, obj):
        if obj.is_overdue:
            return format_html('<span style="color: red; font-weight: bold;">OVERDUE</span>')
        return '-'
    is_overdue_display.short_description = 'Overdue'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'category')


@admin.register(TodoAttachment)
class TodoAttachmentAdmin(admin.ModelAdmin):
    list_display = ['filename', 'todo', 'file_size', 'uploaded_at']
    list_filter = ['uploaded_at']
    search_fields = ['filename', 'todo__title']
    readonly_fields = ['file_size', 'uploaded_at']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('todo')