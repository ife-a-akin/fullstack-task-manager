from django import forms
from .models import Task

class MyForm(forms.Form):
    name = forms.CharField(max_length=9)
    email = forms.EmailField()
    age = forms.IntegerField(min_value=0)

class MyTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'status']