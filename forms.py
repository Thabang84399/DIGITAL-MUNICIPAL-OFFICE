from django import forms
from .models import MeterReading, ServiceRequest

class MeterReadingForm(forms.ModelForm):
    class Meta:
        model = MeterReading
        fields = ['reading_value', 'photo', 'gps_latitude', 'gps_longitude']
        widgets = {
            'reading_value': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your meter reading'
            }),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'gps_latitude': forms.HiddenInput(),
            'gps_longitude': forms.HiddenInput(),
        }
    
    def clean_reading_value(self):
        reading = self.cleaned_data.get('reading_value')
        if reading and reading < 0:
            raise forms.ValidationError('Reading cannot be negative.')
        return reading


class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['category', 'description', 'photo', 'location_address']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Please describe the issue in detail...'
            }),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'location_address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter the address or location'
            }),
        }

