from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Demande

@login_required
def mes_demandes(request):
    demandes = Demande.objects.filter(
        utilisateur=request.user
    ).order_by('-date_demande')
    return render(request, 'emprunts/mes_demandes.html', {
        'demandes': demandes
    })