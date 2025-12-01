from django import forms
from .models import Appointment
from django.contrib.auth.forms import AuthenticationForm


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['date', 'time', 'description']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class CustomLoginForm(AuthenticationForm):
    error_messages = {
        'invalid_login': "Invalid username or password. Please try again.",
        'inactive': "This account is not active.",
    }
