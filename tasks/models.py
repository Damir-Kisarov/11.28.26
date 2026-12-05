from django.db import models

class Task(models.Model):
    # Варіанти статусів для таска
    STATUS_CHOICES = [
        ('todo', 'To Do (Заплановано)'),
        ('in_progress', 'In Progress (В процесі)'),
        ('done', 'Done (Виконано)'),
    ]

    
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    description = models.TextField(blank=True, verbose_name="Опис")
    
    # Поле для статусу 
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='todo',
        verbose_name="Статус"
    )
    
   
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата оновлення")

    # Цей метод визначає, як таск буде відображатися в адмінці та консолі
    def __str__(self):
        return self.title