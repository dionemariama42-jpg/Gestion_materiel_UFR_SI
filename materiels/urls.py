from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalogue, name='catalogue'),
    path('materiel/<int:pk>/', views.detail_materiel, name='detail_materiel'),
]