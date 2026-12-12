from django.contrib import admin
from .models import Task

# Налаштування текстів адмінки
admin.site.site_header = "Панель керування Task Manager"
admin.site.site_title = "Task Manager Admin"
admin.site.index_title = "Ласкаво просимо до керування задачами"

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # Колонки в таблиці
    list_display = ('title', 'status', 'owner', 'created_at')
    
    # Дозволяємо редагувати статус прямо зі списку!
    list_editable = ('status',) 
    
    # Фільтри збоку
    list_filter = ('status', 'owner', 'created_at')
    
    # Пошук
    search_fields = ('title', 'description')
    
    # Календар зверху для навігації по датах
    date_hierarchy = 'created_at'
    
    # Сортування за замовчуванням (нові зверху)
    ordering = ('-created_at',)

    # Додаємо дію (Action) для масової зміни статусу
    actions = ['mark_as_done']

    @admin.action(description="Позначити вибрані задачі як 'Виконано'")
    def mark_as_done(self, request, queryset):
        queryset.update(status='done')

    # Підключаємо наш CSS
    class Media:
        css = {
            'all': ('admin/custom_admin.css',)
        }