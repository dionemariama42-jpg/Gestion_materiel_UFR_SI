from django.contrib.auth.models import AbstractUser
from django.db import models

class Utilisateur(AbstractUser):
    ROLES = [
        ('etudiant',   'Étudiant'),
        ('enseignant', 'Enseignant'),
        ('admin',      'Administrateur'),
        
    ]
    role               = models.CharField(max_length=20, choices=ROLES, default='etudiant')
    filiere            = models.CharField(max_length=100, blank=True)
    niveau             = models.CharField(max_length=20,  blank=True)
    telephone          = models.CharField(max_length=20,  blank=True)
    nombre_infractions = models.IntegerField(default=0)
    est_bloque         = models.BooleanField(default=False)
    motif_blocage      = models.TextField(blank=True)
    carte_identite = models.ImageField(upload_to='cartes_identite/', blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def peut_emprunter(self):
        return not self.est_bloque


class DossierEtudiant(models.Model):
    numero_dossier = models.CharField(max_length=50, unique=True)
    est_utilise    = models.BooleanField(default=False)

    def __str__(self):
        return self.numero_dossier
    numero_carte = models.CharField(max_length=50, blank=True)