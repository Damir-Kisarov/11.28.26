from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Task(models.Model):
    STATUS_CHOICES = [
        ('todo', 'To Do (Заплановано)'),
        ('in_progress', 'In Progress (В процесі)'),
        ('done', 'Done (Виконано)'),
    ]

    title = models.CharField(max_length=200, verbose_name="Заголовок")
    description = models.TextField(blank=True, verbose_name="Опис")
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='todo',
        verbose_name="Статус"
    )
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Власник")
    
    # Нові поля
    due_date = models.DateTimeField(null=True, blank=True, verbose_name="Дата виконання")
    timer_minutes = models.PositiveIntegerField(null=True, blank=True, verbose_name="Таймер (хвилин)")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата оновлення")

    @property
    def is_overdue(self):
        if self.due_date and self.status != 'done' and self.due_date < timezone.now():
            return True
        return False

    def __str__(self):
        return self.title