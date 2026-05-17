from django.db import models
from django.conf import settings
from materiels.models import Materiel

class Club(models.Model):
    nom           = models.CharField(max_length=200)
    description   = models.TextField(blank=True)
    responsable   = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='clubs_geres'
    )
    membres       = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='clubs',
        blank=True
    )
    date_creation = models.DateField(auto_now_add=True)
    photo         = models.ImageField(upload_to='clubs/', blank=True)

    def __str__(self):
        return self.nom

class Demande(models.Model):
    STATUTS = [
        ('en_attente', 'En attente'),
        ('approuvee',  'Approuvée'),
        ('refusee',    'Refusée'),
        ('en_cours',   'En cours'),
        ('restituee',  'Restituée'),
    ]
    utilisateur  = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    club         = models.ForeignKey(
        Club,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    date_demande = models.DateTimeField(auto_now_add=True)
    date_debut   = models.DateField()
    date_fin     = models.DateField()
    statut       = models.CharField(
        max_length=20,
        choices=STATUTS,
        default='en_attente'
    )
    motif        = models.TextField(blank=True)

    def __str__(self):
        if self.club:
            return f"Demande #{self.pk} - Club {self.club.nom}"
        return f"Demande #{self.pk} - {self.utilisateur}"

class LigneDemande(models.Model):
    demande  = models.ForeignKey(
        Demande,
        on_delete=models.CASCADE,
        related_name='lignes'
    )
    materiel = models.ForeignKey(Materiel, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)

class Emplacement(models.Model):
    demande   = models.OneToOneField(Demande, on_delete=models.CASCADE)
    libelle   = models.CharField(max_length=200)
    latitude  = models.FloatField()
    longitude = models.FloatField()
    adresse   = models.TextField(blank=True)

class Infraction(models.Model):
    TYPES = [
        ('cache',  'Matériel caché'),
        ('perdu',  'Matériel perdu'),
        ('abime',  'Matériel abîmé'),
        ('retard', 'Retard de restitution'),
    ]
    utilisateur     = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='infractions'
    )
    demande         = models.ForeignKey(
        Demande,
        on_delete=models.SET_NULL,
        null=True
    )
    type_infraction = models.CharField(
        max_length=20,
        choices=TYPES,
        default='cache'
    )
    description     = models.TextField()
    date            = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Infraction {self.type_infraction} - {self.utilisateur}"

class Notification(models.Model):
    TYPES = [
        ('approbation', 'Demande approuvée'),
        ('refus',       'Demande refusée'),
        ('rappel',      'Rappel de restitution'),
        ('retard',      'Retard de restitution'),
        ('infraction',  'Infraction signalée'),
    ]
    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    type_notif  = models.CharField(max_length=20, choices=TYPES)
    message     = models.TextField()
    lu          = models.BooleanField(default=False)
    date        = models.DateTimeField(auto_now_add=True)
    demande     = models.ForeignKey(
        Demande,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Notif {self.type_notif} → {self.utilisateur}"

    class Meta:
        ordering = ['-date']