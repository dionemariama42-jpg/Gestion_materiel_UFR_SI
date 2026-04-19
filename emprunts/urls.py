from django.urls import path
from . import views

urlpatterns = [
    path('mes-demandes/', views.mes_demandes, name='mes_demandes'),
]