from django.db import models
from .models import Task
from django.forms import forms


class TaskForm(forms.Form):
    class Meta():
        model = Task
        fields = ['title','description']
