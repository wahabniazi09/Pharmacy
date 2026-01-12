from django import forms
from .models import Medicines

class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicines
        fields = ['name', 'price', 'image', 'description']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Medicine Name'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Price'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Description'
            }),
        }
