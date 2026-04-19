from django.db import models
from django.conf import settings
from materiels.models import Materiel

class Demande(models.Model):
    STATUTS = [
        ('en_attente', 'En attente'),
        ('approuvee',  'Approuvée'),
        ('refusee',    'Refusée'),
        ('en_cours',   'En cours'),
        ('restituee',  'Restituée'),
    ]
    utilisateur  = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date_demande = models.DateTimeField(auto_now_add=True)
    date_debut   = models.DateField()
    date_fin     = models.DateField()
    statut       = models.CharField(max_length=20, choices=STATUTS, default='en_attente')
    motif        = models.TextField(blank=True)

    def __str__(self):
        return f"Demande #{self.pk} - {self.utilisateur}"

class LigneDemande(models.Model):
    demande  = models.ForeignKey(Demande, on_delete=models.CASCADE, related_name='lignes')
    materiel = models.ForeignKey(Materiel, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)

class Emplacement(models.Model):
    demande   = models.OneToOneField(Demande, on_delete=models.CASCADE)
    libelle   = models.CharField(max_length=200)
    latitude  = models.FloatField()
    longitude = models.FloatField()
    adresse   = models.TextField(blank=True)