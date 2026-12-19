from django.contrib import admin
from .models import Task, SiteImage

admin.site.site_header = "Панель керування Task Manager"
admin.site.site_title = "Task Manager Admin"
admin.site.index_title = "Ласкаво просимо до керування задачами"


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'owner', 'due_date', 'timer_minutes', 'created_at')
    list_editable = ('status',)
    list_filter = ('status', 'owner', 'due_date')
    search_fields = ('title', 'description')
    date_hierarchy = 'due_date'
    ordering = ('-created_at',)
    actions = ['mark_as_done']

    @admin.action(description="Позначити вибрані задачі як 'Виконано'")
    def mark_as_done(self, request, queryset):
        queryset.update(status='done')

    class Media:
        css = {
            'all': ('admin/custom_admin.css',)
        }


@admin.register(SiteImage)
class SiteImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'pos_x', 'pos_y', 'rotation', 'scale', 'z_index', 'uploaded_at')
    list_filter = ('owner', 'uploaded_at')