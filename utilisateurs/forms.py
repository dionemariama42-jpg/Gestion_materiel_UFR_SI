from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Utilisateur

class InscriptionForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=100,
        label="Prénom",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Votre prénom'
        })
    )
    last_name = forms.CharField(
        max_length=100,
        label="Nom",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Votre nom'
        })
    )
    email = forms.EmailField(
        label="Email universitaire",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'prenom.nom@ufr.edu.sn'
        })
    )
    filiere = forms.CharField(
        max_length=100,
        label="Filière",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ex: Géomatique'
        })
    )
    niveau = forms.CharField(
        max_length=20,
        label="Niveau",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ex: Licence 2'
        })
    )
    telephone = forms.CharField(
        max_length=20,
        label="Téléphone",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ex: 77 000 00 00'
        })
    )
    password1 = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Votre mot de passe'
        })
    )
    password2 = forms.CharField(
        label="Confirmer le mot de passe",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Répétez le mot de passe'
        })
    )

    class Meta:
        model = Utilisateur
        fields = ['first_name', 'last_name', 'email',
                  'filiere', 'niveau', 'telephone',
                  'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = user.email
        user.role = 'etudiant'
        if commit:
            user.save()
        return user