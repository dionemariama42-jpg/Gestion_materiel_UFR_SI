from django.db import models

class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.nom
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"

class Materiel(models.Model):
    designation = models.CharField(max_length=255, verbose_name="Désignation")
    categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Catégorie")
    quantite = models.IntegerField(default=0, verbose_name="Quantité")
    etat = models.CharField(max_length=100, blank=True, verbose_name="État (neuf, panne, défectueux...)")
    laboratoire = models.CharField(max_length=100, blank=True, verbose_name="Laboratoire d'affectation")
    annee_acquisition = models.CharField(max_length=10, blank=True, verbose_name="Année d'acquisition")
    photo = models.ImageField(upload_to='materiels/', blank=True, null=True, verbose_name="Photo")
    
    def __str__(self):
        return self.designation
    
    class Meta:
        verbose_name = "Matériel"
        verbose_name_plural = "Matériels"