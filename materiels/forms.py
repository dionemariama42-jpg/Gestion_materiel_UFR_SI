from django import forms
from .models import Materiel, Categorie


class MaterielForm(forms.ModelForm):
    class Meta:
        model = Materiel
        fields = ['nom', 'categorie', 'numero_serie', 'etat', 'photo', 'description', 'date_acquisition']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du matériel'}),
            'categorie': forms.Select(attrs={'class': 'form-select'}),
            'numero_serie': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Numéro de série'}),
            'etat': forms.Select(attrs={'class': 'form-select'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'date_acquisition': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'nom': 'Nom du matériel',
            'categorie': 'Catégorie',
            'numero_serie': 'Numéro de série',
            'etat': 'État',
            'photo': 'Photo',
            'description': 'Description',
            'date_acquisition': 'Date d\'acquisition',
        }