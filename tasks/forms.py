from django import forms
from .models import Task, SiteImage


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'due_date', 'timer_minutes', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введіть назву задачі'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Детальний опис...'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateTimeInput(
                attrs={'class': 'form-control', 'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M'
            ),
            'timer_minutes': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'placeholder': 'Наприклад: 25'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Заголовок',
            'description': 'Опис',
            'status': 'Статус',
            'due_date': 'Дата та час виконання',
            'timer_minutes': 'Таймер (у хвилинах)',
            'image': 'Картинка до задачі',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['due_date'].input_formats = ['%Y-%m-%dT%H:%M']
        self.fields['due_date'].required = False
        self.fields['timer_minutes'].required = False


class SiteImageForm(forms.ModelForm):
    class Meta:
        model = SiteImage
        fields = ['title', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Підпис до картинки (необов’язково)'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Підпис',
            'image': 'Виберіть картинку',
        }