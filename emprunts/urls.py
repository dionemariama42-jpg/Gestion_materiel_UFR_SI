from django.urls import path
from . import views

urlpatterns = [
    path('demande/<int:materiel_id>/', views.faire_demande, name='faire_demande'),
    path('mes-demandes/', views.mes_demandes, name='mes_demandes'),
    path('demande/detail/<int:demande_id>/', views.detail_demande, name='detail_demande'),
    path('clubs/', views.liste_clubs, name='liste_clubs'),
    path('clubs/<int:club_id>/rejoindre/', views.rejoindre_club, name='rejoindre_club'),
    path('clubs/<int:club_id>/demande/', views.faire_demande_club, name='faire_demande_club'),
    path('notifications/', views.mes_notifications, name='mes_notifications'),
    path('signaler-panne/', views.signaler_panne_etudiant, name='signaler_panne_etudiant'),
]