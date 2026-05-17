from django.contrib import admin
from .models import Demande, Club, Infraction

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display      = ['nom', 'responsable', 'date_creation']
    search_fields     = ['nom']
    filter_horizontal = ['membres']

@admin.register(Demande)
class DemandeAdmin(admin.ModelAdmin):
    list_display  = ['pk', 'utilisateur', 'statut', 'date_demande']
    list_filter   = ['statut']
    search_fields = ['utilisateur__first_name', 'utilisateur__last_name']

@admin.register(Infraction)
class InfractionAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'type_infraction', 'date']