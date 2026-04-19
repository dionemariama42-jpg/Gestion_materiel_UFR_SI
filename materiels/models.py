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