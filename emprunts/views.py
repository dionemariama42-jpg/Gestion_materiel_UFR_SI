from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Demande, LigneDemande, Emplacement
from .forms import DemandeForm, EmplacementForm
from materiels.models import Materiel
def envoyer_notification(utilisateur, type_notif, message, demande=None):
    Notification.objects.create(
        utilisateur=utilisateur,
        type_notif=type_notif,
        message=message,
        demande=demande
    )
@login_required
def faire_demande(request, materiel_id):
    materiel = get_object_or_404(Materiel, pk=materiel_id)

    if request.user.est_bloque:
        messages.error(request, f"Votre compte est bloque !")
        return redirect('catalogue')

    if request.method == 'POST':
        demande_form = DemandeForm(request.POST)
        emplacement_form = EmplacementForm(request.POST)

        if demande_form.is_valid() and emplacement_form.is_valid():
            demande = demande_form.save(commit=False)
            demande.utilisateur = request.user
            demande.save()

            LigneDemande.objects.create(
                demande=demande,
                materiel=materiel,
                quantite=1
            )

            emplacement = emplacement_form.save(commit=False)
            emplacement.demande = demande
            emplacement.save()

            # Notifier tous les admins
            from utilisateurs.models import Utilisateur
            admins = Utilisateur.objects.filter(role='admin') | \
                     Utilisateur.objects.filter(is_superuser=True)
            for admin in admins.distinct():
                envoyer_notification(
                    utilisateur=admin,
                    type_notif='approbation',
                    message=f"Nouvelle demande de {request.user.get_full_name()} pour {materiel.nom}",
                    demande=demande
                )

            messages.success(request, "Demande soumise avec succes !")
            return redirect('mes_demandes')
    else:
        demande_form = DemandeForm()
        emplacement_form = EmplacementForm()

    return render(request, 'emprunts/formulaire.html', {
        'materiel': materiel,
        'demande_form': demande_form,
        'emplacement_form': emplacement_form,
    })
@login_required
def mes_demandes(request):
    demandes = Demande.objects.filter(
        utilisateur=request.user
    ).order_by('-date_demande')
    return render(request, 'emprunts/mes_demandes.html', {
        'demandes': demandes
    })
@login_required
def detail_demande(request, demande_id):
    demande = get_object_or_404(
        Demande,
        pk=demande_id,
        utilisateur=request.user
    )
    return render(request, 'emprunts/detail_demande.html', {
        'demande': demande
    })
from .models import Demande, LigneDemande, Emplacement, Club

@login_required
def liste_clubs(request):
    clubs = Club.objects.all()
    return render(request, 'emprunts/clubs.html', {
        'clubs': clubs
    })

@login_required
def rejoindre_club(request, club_id):
    club = get_object_or_404(Club, pk=club_id)
    if request.user in club.membres.all():
        club.membres.remove(request.user)
        messages.info(request, f"Vous avez quitté le club {club.nom}")
    else:
        club.membres.add(request.user)
        messages.success(request, f"Vous avez rejoint le club {club.nom} !")
    return redirect('liste_clubs')

@login_required
def faire_demande_club(request, club_id):
    club      = get_object_or_404(Club, pk=club_id)
    materiels = Materiel.objects.filter(etat='disponible')

    if request.method == 'POST':
        demande_form     = DemandeForm(request.POST)
        emplacement_form = EmplacementForm(request.POST)
        materiel_id      = request.POST.get('materiel_id')
        materiel         = get_object_or_404(Materiel, pk=materiel_id)

        if demande_form.is_valid() and emplacement_form.is_valid():
            demande             = demande_form.save(commit=False)
            demande.utilisateur = request.user
            demande.club        = club
            demande.save()

            LigneDemande.objects.create(
                demande  = demande,
                materiel = materiel,
                quantite = 1
            )

            emplacement         = emplacement_form.save(commit=False)
            emplacement.demande = demande
            emplacement.save()

            messages.success(request,
                f"Demande soumise au nom du club {club.nom} !")
            return redirect('mes_demandes')
    else:
        demande_form     = DemandeForm()
        emplacement_form = EmplacementForm()

    return render(request, 'emprunts/formulaire_club.html', {
        'club':             club,
        'materiels':        materiels,
        'demande_form':     demande_form,
        'emplacement_form': emplacement_form,
    })
from .models import Demande, LigneDemande, Emplacement, Club, Notification

@login_required
def mes_notifications(request):
    notifications = Notification.objects.filter(
        utilisateur=request.user
    )
    notifications.filter(lu=False).update(lu=True)
    return render(request, 'emprunts/notifications.html', {
        'notifications': notifications
    })
from django.http import HttpResponse

def index(request):

    return HttpResponse("Page materials OK")
from materiels.models import Materiel
from emprunts.models import Notification

@login_required
def signaler_panne_etudiant(request):
    materiels = Materiel.objects.all().order_by('nom')
    if request.method == 'POST':
        materiel_id = request.POST.get('materiel_id')
        description = request.POST.get('description')
        materiel = get_object_or_404(Materiel, pk=materiel_id)

        # Creer une notification pour l'admin
        from utilisateurs.models import Utilisateur
        admins = Utilisateur.objects.filter(role='admin')
        for admin in admins:
            Notification.objects.create(
                utilisateur=admin,
                type_notif='infraction',
                message=f"Panne signalee par {request.user.get_full_name()} sur {materiel.nom} : {description}",
            )

        messages.success(request, "Panne signalee avec succes ! L'admin a ete notifie.")
        return redirect('catalogue')

    return render(request, 'emprunts/signaler_panne.html', {
        'materiels': materiels
    })