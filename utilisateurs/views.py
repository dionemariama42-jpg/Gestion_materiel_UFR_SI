from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth import get_user_model  # ✅ Ajouter cette ligne
from django.contrib import messages
from .forms import InscriptionForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from emprunts.models import Demande, Notification
from .models import Utilisateur

def connexion(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Essayer avec email comme username
        user = authenticate(request, username=email, password=password)
        
        # Si echec, chercher par email dans la base
        if not user:
            User = get_user_model()
            try:
                user_obj = User.objects.get(email=email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                pass
        
        if user:
            login(request, user)
            if user.is_superuser or user.role == 'admin':
                return redirect('tableau_de_bord')
            else:
                return redirect('catalogue')
        else:
            messages.error(request, 'Email ou mot de passe incorrect.')
    return render(request, 'utilisateurs/connexion.html')

def inscription(request):
    if request.method == 'POST':
        prenom = request.POST.get('first_name')
        nom = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password1')
        password2 = request.POST.get('password2')
        filiere = request.POST.get('filiere')
        niveau = request.POST.get('niveau')
        telephone = request.POST.get('telephone')
        numero_carte = request.POST.get('numero_carte', '')
        carte_identite = request.FILES.get('carte_identite')

        if password != password2:
            messages.error(request, 'Les mots de passe ne correspondent pas.')
            return redirect('inscription')

        if Utilisateur.objects.filter(email=email).exists():
            messages.error(request, 'Cet email est deja utilise.')
            return redirect('inscription')

        user = Utilisateur.objects.create_user(
            username=email, email=email,
            password=password, first_name=prenom,
            last_name=nom, filiere=filiere,
            niveau=niveau, telephone=telephone,
            numero_carte=numero_carte
        )
        if carte_identite:
            user.carte_identite = carte_identite
            user.save()

        login(request, user)
        return redirect('accueil')

    return render(request, 'utilisateurs/inscription.html')
def deconnexion(request):
    logout(request)
    return redirect('connexion')

@login_required
def accueil_etudiant(request):
    emprunts = Demande.objects.filter(utilisateur=request.user)
    context = {
        'emprunts_en_cours': emprunts.filter(statut='en_cours').count(),
        'demandes_attente': emprunts.filter(statut='en_attente').count(),
        'total_emprunts': emprunts.count(),
        'retards': emprunts.filter(statut='retard').count(),
        'emprunts_recents': emprunts.order_by('-date_demande')[:3],
        'notifications': Notification.objects.filter(utilisateur=request.user)[:3],
        'notifs_non_lues': Notification.objects.filter(utilisateur=request.user, lue=False).count(),
    }
    return render(request, 'utilisateurs/accueil.html', context)
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def profil(request):
    from emprunts.models import Demande
    emprunts_recents = Demande.objects.filter(
        utilisateur=request.user
    ).order_by('-date_demande')[:5]
    
    total_emprunts = Demande.objects.filter(utilisateur=request.user).count()
    emprunts_en_cours = Demande.objects.filter(
        utilisateur=request.user, 
        statut='en_cours'
    ).count()

    return render(request, 'utilisateurs/profil.html', {
        'emprunts_recents': emprunts_recents,
        'total_emprunts': total_emprunts,
        'emprunts_en_cours': emprunts_en_cours,
    })
@login_required
def profil(request):
    from emprunts.models import Demande, Infraction

    emprunts_recents = Demande.objects.filter(
        utilisateur=request.user
    ).order_by('-date_demande')[:5]

    total_emprunts = Demande.objects.filter(
        utilisateur=request.user
    ).count()

    emprunts_en_cours = Demande.objects.filter(
        utilisateur=request.user,
        statut='en_cours'
    ).count()

    infractions = Infraction.objects.filter(
        utilisateur=request.user
    ).order_by('-date')[:3]

    return render(request, 'utilisateurs/profil.html', {
        'emprunts_recents': emprunts_recents,
        'total_emprunts': total_emprunts,
        'emprunts_en_cours': emprunts_en_cours,
        'infractions': infractions,
    })