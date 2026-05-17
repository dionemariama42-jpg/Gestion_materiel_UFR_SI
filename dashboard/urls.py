from django.urls import path
from . import views

urlpatterns = [
    path('', views.tableau_de_bord, name='tableau_de_bord'),
    path('demandes/', views.liste_demandes, name='liste_demandes'),
    path('demandes/<int:demande_id>/', views.valider_demande, name='valider_demande'),
    path('demandes/<int:demande_id>/infraction/', views.signaler_infraction, name='signaler_infraction'),
    path('demandes/<int:demande_id>/restituer/', views.restituer_demande, name='restituer_demande'),
    path('etudiants/', views.liste_etudiants, name='liste_etudiants'),
    path('etudiants/<int:etudiant_id>/debloquer/', views.debloquer_etudiant, name='debloquer_etudiant'),
    # ✅ Gestion matériels
    path('materiels/', views.liste_materiels, name='liste_materiels'),
    path('materiels/ajouter/', views.ajouter_materiel, name='ajouter_materiel'),
    path('materiels/<int:pk>/modifier/', views.modifier_materiel, name='modifier_materiel'),
    path('materiels/<int:pk>/supprimer/', views.supprimer_materiel, name='supprimer_materiel'),
    path('categories/', views.liste_categories, name='liste_categories'),
    path('categories/ajouter/', views.ajouter_categorie, name='ajouter_categorie'),
    path('categories/<int:pk>/modifier/', views.modifier_categorie, name='modifier_categorie'),
    path('categories/<int:pk>/supprimer/', views.supprimer_categorie, name='supprimer_categorie'),
    path('rapports/', views.rapports, name='rapports'),
    path('rapports/export-excel/', views.export_excel, name='export_excel'),
    path('rapports/export-pdf/', views.export_pdf, name='export_pdf'),
    path('rapports/export-demandes/', views.export_excel_demandes, name='export_excel_demandes'),
    path('rapports/export-etudiants/', views.export_excel_etudiants, name='export_excel_etudiants'),
    path('rapports/export-infractions/', views.export_excel_infractions, name='export_excel_infractions'),
    path('rapports/export-categories/', views.export_excel_categories, name='export_excel_categories'),
    path('rapports/export-bloques/', views.export_excel_bloques, name='export_excel_bloques'),
    path('maintenances/', views.liste_maintenances, name='liste_maintenances'),
    path('maintenances/signaler/', views.signaler_maintenance, name='signaler_maintenance'),
    path('maintenances/<int:pk>/modifier/', views.modifier_maintenance, name='modifier_maintenance'),
] 
