from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Utilisateur, DossierEtudiant

@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
    list_display = ['email', 'first_name', 'last_name', 'role', 'est_bloque']
    fieldsets = UserAdmin.fieldsets + (
        ('Infos UFR', {'fields': ('role', 'filiere', 'niveau', 'telephone', 'est_bloque', 'motif_blocage')}),
    )

class DossierEtudiantAdmin(admin.ModelAdmin):
    list_display = ['numero_dossier', 'est_utilise']

admin.site.register(DossierEtudiant, DossierEtudiantAdmin)