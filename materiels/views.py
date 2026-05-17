from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, Q
from .models import Materiel, Categorie

@login_required
def catalogue(request):
    recherche = request.GET.get('q', '')
    etat_filtre = request.GET.get('etat', '')

    materiels = Materiel.objects.all()

    # Filtres
    if recherche:
        materiels = materiels.filter(
            Q(nom__icontains=recherche) |
            Q(categorie__libelle__icontains=recherche) |
            Q(description__icontains=recherche) |
            Q(numero_serie__icontains=recherche)
        )
    if etat_filtre:
        materiels = materiels.filter(etat=etat_filtre)

    # Pagination : 12 matériels par page
    paginator = Paginator(materiels, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'materiels/catalogue.html', {
        'materiels': page_obj,
        'page_obj': page_obj,
        'categories': Categorie.objects.all(),
        'recherche': recherche,
        'etat_filtre': etat_filtre,
        'total_materiels': Materiel.objects.count(),
        'disponibles': Materiel.objects.filter(etat='disponible').count(),
        'empruntes': Materiel.objects.filter(etat='emprunte').count(),
        'maintenance': Materiel.objects.filter(etat='maintenance').count(),
    })

@login_required
def detail_materiel(request, pk):
    materiel = get_object_or_404(Materiel, pk=pk)
    return render(request, 'materiels/detail.html', {
        'materiel': materiel
    })