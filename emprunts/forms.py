from django import forms
from .models import Demande, Emplacement

class DemandeForm(forms.ModelForm):
    date_debut = forms.DateField(
        label="Date de début",
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    date_fin = forms.DateField(
        label="Date de fin",
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        })
    )
    motif = forms.CharField(
        label="Motif de la demande",
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'Pourquoi avez-vous besoin de ce matériel ?'
        })
    )

    class Meta:
        model  = Demande
        fields = ['date_debut', 'date_fin', 'motif']

class EmplacementForm(forms.ModelForm):
    libelle = forms.CharField(
        label="Nom du lieu",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ex: Plateau de Thiès'
        })
    )
    latitude  = forms.FloatField(widget=forms.HiddenInput())
    longitude = forms.FloatField(widget=forms.HiddenInput())
    adresse   = forms.CharField(
        label="Adresse",
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Adresse complète'
        })
    )

    class Meta:
        model  = Emplacement
        fields = ['libelle', 'latitude', 'longitude', 'adresse']