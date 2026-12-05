from django.contrib import admin
from .models import Task

# Створюємо клас для налаштування вигляду в адмінці 
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'created_at') 
    list_filter = ('status',) # Фільтр збоку


admin.site.register(Task, TaskAdmin)