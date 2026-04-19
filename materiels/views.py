from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Materiel, Categorie

@login_required
def catalogue(request):
    materiels  = Materiel.objects.filter(etat='disponible')
    categories = Categorie.objects.all()
    return render(request, 'materiels/catalogue.html', {
        'materiels':  materiels,
        'categories': categories,
    })