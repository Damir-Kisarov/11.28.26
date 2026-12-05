from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Task

class TaskListView(ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'

class TaskDetailView(DetailView):
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'

class TaskCreateView(CreateView):
    model = Task
    fields = ['title', 'description', 'status'] # Поля для форми
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task-list') # Перенаправлення після створення