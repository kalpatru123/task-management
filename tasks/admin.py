from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'priority', 'due_date', 'is_complete', 'created_at')
    list_filter = ('priority', 'is_complete', 'due_date')
    search_fields = ('title', 'description')
    list_editable = ('priority', 'due_date', 'is_complete')

# Register your models here.
