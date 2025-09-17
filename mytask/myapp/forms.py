from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = '__all__'
        widgets = {
            'due_date_start': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'due_date_end': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
