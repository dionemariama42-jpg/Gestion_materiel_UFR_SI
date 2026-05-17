from django.db import models

class Categorie(models.Model):
    libelle     = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.libelle

class Materiel(models.Model):
    ETATS = [
        ('disponible',  'Disponible'),
        ('emprunte',    'Emprunté'),
        ('maintenance', 'En maintenance'),
    ]
    nom              = models.CharField(max_length=200)
    categorie        = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True)
    numero_serie     = models.CharField(max_length=100, unique=True)
    etat             = models.CharField(max_length=20, choices=ETATS, default='disponible')
    photo            = models.ImageField(upload_to='materiels/', blank=True)
    description      = models.TextField()
    date_acquisition = models.DateField()

    def __str__(self):
        return self.nom


class Maintenance(models.Model):
    TYPES = [
        ('panne',      'Panne'),
        ('reparation', 'Réparation'),
        ('revision',   'Révision périodique'),
        ('nettoyage',  'Nettoyage'),
    ]
    STATUTS = [
        ('signale',     'Signalé'),
        ('en_cours',    'En cours de réparation'),
        ('repare',      'Réparé'),
        ('irreparable', 'Irréparable'),
    ]
    materiel         = models.ForeignKey(Materiel, on_delete=models.CASCADE, related_name='maintenances')
    type_maintenance = models.CharField(max_length=20, choices=TYPES, default='panne')
    statut           = models.CharField(max_length=20, choices=STATUTS, default='signale')
    description      = models.TextField()
    signale_par      = models.ForeignKey(
        'utilisateurs.Utilisateur',
        on_delete=models.SET_NULL,
        null=True,
        related_name='maintenances_signalees'
    )
    date_signalement = models.DateTimeField(auto_now_add=True)
    date_reparation  = models.DateTimeField(null=True, blank=True)
    cout_reparation  = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    technicien       = models.CharField(max_length=100, blank=True)
    notes            = models.TextField(blank=True)

    def __str__(self):
        return f"{self.materiel.nom} - {self.type_maintenance} ({self.statut})"

    class Meta:
        ordering = ['-date_signalement']