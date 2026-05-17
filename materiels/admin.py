from django.contrib import admin
from .models import Categorie, Materiel

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['libelle', 'description']

@admin.register(Materiel)
class MaterielAdmin(admin.ModelAdmin):
    list_display  = ['nom', 'categorie', 'numero_serie', 'etat']
    list_filter   = ['etat', 'categorie']
    search_fields = ['nom', 'numero_serie']