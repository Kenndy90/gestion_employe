from django import forms
from .models import Employe

class employeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = ['nom','email', 'poste', 'salaire']
        widgets = {
            'nom': forms.TextInput(attrs={'placeholder': 'Nom de l\'employé'}),        
            'email': forms.EmailInput(attrs={'placeholder': 'Email de l\'employé'}),
            'poste': forms.TextInput(attrs={'placeholder': 'Poste de l\'employé'}),  
            'salaire': forms.NumberInput(attrs={'placeholder': 'Salaire de l\'employé'}),
        }