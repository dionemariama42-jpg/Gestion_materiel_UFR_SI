from django.urls import path
from . import views

app_name = 'chatbot'

urlpatterns = [
    path('', views.chat_page, name='chat_page'),
    path('connexion/', views.connexion_view, name='connexion'),
    path('envoyer/', views.envoyer_message, name='envoyer_message'),
    path('effacer/', views.effacer_conversation, name='effacer_conversation'),
    path('accueil/', views.accueil_view, name='accueil'),
    path('', views.accueil, name='accueil'),
]


