from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Task

# 1. Перегляд списку задач
class TaskListView(ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks' # Під яким ім'ям список буде доступний у шаблоні

# 2. Перегляд однієї задачі в деталях
class TaskDetailView(DetailView):
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'

# 3. Створення нової задачі
class TaskCreateView(CreateView):
    model = Task
    # Вказуємо, які поля з моделі будуть у формі
    fields = ['title', 'description', 'status'] 
    template_name = 'tasks/task_form.html'
    # Куди перенаправити користувача після успішного створення 
    success_url = reverse_lazy('task_list') 