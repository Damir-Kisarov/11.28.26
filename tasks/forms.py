from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'due_date', 'timer_minutes']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введіть назву задачі'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Детальний опис...'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateTimeInput(
                attrs={'class': 'form-control', 'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M'
            ),
            'timer_minutes': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'placeholder': 'Наприклад: 25'}),
        }
        labels = {
            'title': 'Заголовок',
            'description': 'Опис',
            'status': 'Статус',
            'due_date': 'Дата та час виконання',
            'timer_minutes': 'Таймер (у хвилинах)',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['due_date'].input_formats = ['%Y-%m-%dT%H:%M']
        self.fields['due_date'].required = False
        self.fields['timer_minutes'].required = False