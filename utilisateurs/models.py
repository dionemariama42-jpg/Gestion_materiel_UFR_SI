from django.contrib.auth.models import AbstractUser
from django.db import models

class Utilisateur(AbstractUser):
    ROLES = [
        ('etudiant',   'Étudiant'),
        ('enseignant', 'Enseignant'),
        ('admin',      'Administrateur'),
    ]
    role      = models.CharField(max_length=20, choices=ROLES, default='etudiant')
    filiere   = models.CharField(max_length=100, blank=True)
    niveau    = models.CharField(max_length=20,  blank=True)
    telephone = models.CharField(max_length=20,  blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"