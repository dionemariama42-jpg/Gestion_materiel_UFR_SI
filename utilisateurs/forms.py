from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Utilisateur, DossierEtudiant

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
    numero_carte = forms.CharField(
    max_length=50,
    label="Numero de carte etudiant",
    required=False,
    widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Ex: CE-2024-001'
    })
    )
    carte_identite = forms.ImageField(
    label="Carte d'identite (photo)",
    required=False,
    widget=forms.FileInput(attrs={
        'class': 'form-control',
        'accept': 'image/*'
    })
    )
    numero_dossier = forms.CharField(
        max_length=50,
        label="Numéro de dossier",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ex: 2024-GEO-001'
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
          'numero_carte', 'carte_identite',
          'numero_dossier', 'password1', 'password2']

    def clean_numero_dossier(self):
        numero = self.cleaned_data.get('numero_dossier')
        try:
            dossier = DossierEtudiant.objects.get(numero_dossier=numero)
            if dossier.est_utilise:
                raise forms.ValidationError("Ce numéro de dossier est déjà utilisé.")
        except DossierEtudiant.DoesNotExist:
            raise forms.ValidationError("Numéro de dossier invalide. Contactez l'administration.")
        return numero

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = user.email
        user.role = 'etudiant'
        user.numero_carte = self.cleaned_data.get('numero_carte', '')
        if commit:
            user.save()
        return user