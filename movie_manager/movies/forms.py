from django.forms import ModelForm
from django import forms
from .models import MovieInfo

class MovieForm(ModelForm):
    class Meta:
        model=MovieInfo
        fields='__all__' 
        widgets = {
            
            'acters': forms.SelectMultiple(attrs={'size': 5})
        }