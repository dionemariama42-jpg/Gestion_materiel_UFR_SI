from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from emprunts.models import Demande
from materiels.models import Materiel
from utilisateurs.models import Utilisateur

# Vérifier si l'utilisateur est admin
def est_admin(user):
    return user.is_superuser or user.role == 'admin'

from django.utils import timezone
from datetime import date

@login_required
@user_passes_test(est_admin)
def tableau_de_bord(request):
    aujourd_hui = date.today()

    # Statistiques
    total_demandes   = Demande.objects.count()
    en_attente       = Demande.objects.filter(statut='en_attente').count()
    approuvees       = Demande.objects.filter(statut='approuvee').count()
    refusees         = Demande.objects.filter(statut='refusee').count()
    total_materiels  = Materiel.objects.count()
    materiels_dispo  = Materiel.objects.filter(etat='disponible').count()
    total_etudiants  = Utilisateur.objects.filter(role='etudiant').count()
    from django.db.models import Count

    # Stats par type de materiel
    stats_materiels = Materiel.objects.values('nom').annotate(
        total=Count('nom')
    ).order_by('-total')[:10]

    # Demandes en retard
    # (approuvées ou en cours dont la date de fin est dépassée)
    demandes_en_retard = Demande.objects.filter(
        statut__in=['approuvee', 'en_cours'],
        date_fin__lt=aujourd_hui
    ).order_by('date_fin')

    # Dernières demandes
    dernieres_demandes = Demande.objects.order_by('-date_demande')[:5]

    return render(request, 'dashboard/tableau_de_bord.html', {
    'total_demandes':    total_demandes,
    'en_attente':        en_attente,
    'approuvees':        approuvees,
    'refusees':          refusees,
    'total_materiels':   total_materiels,
    'materiels_dispo':   materiels_dispo,
    'total_etudiants':   total_etudiants,
    'dernieres_demandes': dernieres_demandes,
    'demandes_en_retard': demandes_en_retard,
    'aujourd_hui':        aujourd_hui,
    'stats_materiels':   stats_materiels,  # ← ajouter
})
@login_required
@user_passes_test(est_admin)
def liste_demandes(request):
    statut   = request.GET.get('statut', '')
    demandes = Demande.objects.order_by('-date_demande')

    if statut:
        demandes = demandes.filter(statut=statut)

    return render(request, 'dashboard/liste_demandes.html', {
        'demandes': demandes,
        'statut':   statut,
    })

@login_required
@user_passes_test(est_admin)
def valider_demande(request, demande_id):
    demande = get_object_or_404(Demande, pk=demande_id)

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'approuver':
            demande.statut = 'approuvee'
            demande.save()
            for ligne in demande.lignes.all():
                ligne.materiel.etat = 'emprunte'
                ligne.materiel.save()
            # Notifier l'etudiant
            from emprunts.views import envoyer_notification
            envoyer_notification(
                utilisateur=demande.utilisateur,
                type_notif='approbation',
                message=f"Votre demande pour {demande.lignes.first().materiel.nom} a ete approuvee !",
                demande=demande
            )
            messages.success(request, "Demande approuvee !")

        elif action == 'refuser':
            demande.statut = 'refusee'
            demande.motif = request.POST.get('motif_refus', '')
            demande.save()
            # Notifier l'etudiant
            from emprunts.views import envoyer_notification
            envoyer_notification(
                utilisateur=demande.utilisateur,
                type_notif='refus',
                message=f"Votre demande pour {demande.lignes.first().materiel.nom} a ete refusee. Motif : {demande.motif}",
                demande=demande
            )
            messages.warning(request, "Demande refusee.")

            return render(request, 'dashboard/valider_demande.html', {
                'demande': demande
            })
from emprunts.models import Demande, Infraction
from utilisateurs.models import Utilisateur

@login_required
@user_passes_test(est_admin)
def signaler_infraction(request, demande_id):
    demande  = get_object_or_404(Demande, pk=demande_id)
    etudiant = demande.utilisateur

    if request.method == 'POST':
        type_infraction = request.POST.get('type_infraction')
        description     = request.POST.get('description')

        Infraction.objects.create(
            utilisateur     = etudiant,
            demande         = demande,
            type_infraction = type_infraction,
            description     = description
        )

        etudiant.nombre_infractions += 1

        if etudiant.nombre_infractions >= 3:
            etudiant.est_bloque    = True
            etudiant.motif_blocage = f"Compte bloqué après {etudiant.nombre_infractions} infractions"
            messages.error(request,
                f"Le compte de {etudiant.get_full_name()} est maintenant BLOQUÉ !")
        else:
            restant = 3 - etudiant.nombre_infractions
            messages.warning(request,
                f"Infraction enregistrée ! Il reste {restant} infraction(s) avant le blocage.")

        etudiant.save()
        return redirect('valider_demande', demande_id=demande_id)

    return render(request, 'dashboard/signaler_infraction.html', {
        'demande':  demande,
        'etudiant': etudiant,
    })

@login_required
@user_passes_test(est_admin)
def liste_etudiants(request):
    etudiants = Utilisateur.objects.filter(role='etudiant')
    return render(request, 'dashboard/liste_etudiants.html', {
        'etudiants': etudiants
    })

@login_required
@user_passes_test(est_admin)
def debloquer_etudiant(request, etudiant_id):
    etudiant = get_object_or_404(Utilisateur, pk=etudiant_id)
    if request.method == 'POST':
        etudiant.est_bloque         = False
        etudiant.nombre_infractions = 0
        etudiant.motif_blocage      = ''
        etudiant.save()
        messages.success(request,
            f"Le compte de {etudiant.get_full_name()} a été débloqué !")
        return redirect('liste_etudiants')
    return render(request, 'dashboard/debloquer_etudiant.html', {
        'etudiant': etudiant
    })
@login_required
@user_passes_test(est_admin)
def restituer_demande(request, demande_id):
    demande = get_object_or_404(Demande, pk=demande_id)

    if request.method == 'POST':
        # Changer le statut de la demande
        demande.statut = 'restituee'
        demande.save()

        # Remettre le matériel comme disponible
        for ligne in demande.lignes.all():
            ligne.materiel.etat = 'disponible'
            ligne.materiel.save()

        # Envoyer notification à l'étudiant
        envoyer_notification(
            utilisateur = demande.utilisateur,
            type_notif  = 'rappel',
            message     = f"Restitution du matériel "
                          f"{demande.lignes.first().materiel.nom} "
                          f"confirmée. Merci !",
            demande     = demande
        )

        messages.success(request,
            "Matériel restitué avec succès ! Il est maintenant disponible.")
        return redirect('liste_demandes')

    return render(request, 'dashboard/restituer_demande.html', {
        'demande': demande
    })
from materiels.forms import MaterielForm

@login_required
@user_passes_test(est_admin)
def liste_materiels(request):
    recherche = request.GET.get('q', '')
    etat_filtre = request.GET.get('etat', '')
    
    materiels = Materiel.objects.all().order_by('nom')
    
    if recherche:
        materiels = materiels.filter(nom__icontains=recherche)
    
    if etat_filtre:
        materiels = materiels.filter(etat=etat_filtre)
    
    return render(request, 'dashboard/liste_materiels.html', {
        'materiels': materiels,
        'recherche': recherche,
        'etat_filtre': etat_filtre,
    })

@login_required
@user_passes_test(est_admin)
def ajouter_materiel(request):
    if request.method == 'POST':
        form = MaterielForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Matériel ajouté avec succès !")
            return redirect('liste_materiels')
    else:
        form = MaterielForm()
    return render(request, 'dashboard/form_materiel.html', {
        'form': form,
        'titre': 'Ajouter un matériel'
    })

@login_required
@user_passes_test(est_admin)
def modifier_materiel(request, pk):
    materiel = get_object_or_404(Materiel, pk=pk)
    if request.method == 'POST':
        form = MaterielForm(request.POST, request.FILES, instance=materiel)
        if form.is_valid():
            form.save()
            messages.success(request, "Matériel modifié avec succès !")
            return redirect('liste_materiels')
    else:
        form = MaterielForm(instance=materiel)
    return render(request, 'dashboard/form_materiel.html', {
        'form': form,
        'titre': 'Modifier le matériel'
    })

@login_required
@user_passes_test(est_admin)
def supprimer_materiel(request, pk):
    materiel = get_object_or_404(Materiel, pk=pk)
    if request.method == 'POST':
        materiel.delete()
        messages.success(request, "Matériel supprimé !")
        return redirect('liste_materiels')
    return render(request, 'dashboard/supprimer_materiel.html', {
        'materiel': materiel
    })
from materiels.models import Categorie

@login_required
@user_passes_test(est_admin)
def liste_categories(request):
    categories = Categorie.objects.all()
    return render(request, 'dashboard/liste_categories.html', {
        'categories': categories
    })

@login_required
@user_passes_test(est_admin)
def ajouter_categorie(request):
    if request.method == 'POST':
        libelle = request.POST.get('libelle')
        description = request.POST.get('description', '')
        if libelle:
            Categorie.objects.create(libelle=libelle, description=description)
            messages.success(request, "Categorie ajoutee !")
            return redirect('liste_categories')
    return render(request, 'dashboard/form_categorie.html', {'titre': 'Ajouter'})

@login_required
@user_passes_test(est_admin)
def modifier_categorie(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    if request.method == 'POST':
        categorie.libelle = request.POST.get('libelle')
        categorie.description = request.POST.get('description', '')
        categorie.save()
        messages.success(request, "Categorie modifiee !")
        return redirect('liste_categories')
    return render(request, 'dashboard/form_categorie.html', {
        'titre': 'Modifier',
        'categorie': categorie
    })

@login_required
@user_passes_test(est_admin)
def supprimer_categorie(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    if request.method == 'POST':
        categorie.delete()
        messages.success(request, "Categorie supprimee !")
        return redirect('liste_categories')
    return render(request, 'dashboard/supprimer_categorie.html', {
        'categorie': categorie
    })
from django.http import HttpResponse
import openpyxl
from openpyxl.styles import Font, PatternFill
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

@login_required
@user_passes_test(est_admin)
def rapports(request):
    return render(request, 'dashboard/rapports.html', {
        'total_materiels': Materiel.objects.count(),
        'total_demandes': Demande.objects.count(),
        'total_etudiants': Utilisateur.objects.filter(role='etudiant').count(),
    })

@login_required
@user_passes_test(est_admin)
def export_excel(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Inventaire materiels"

    # En-tetes
    headers = ['Nom', 'Categorie', 'N Serie', 'Etat', 'Date acquisition']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill(fill_type='solid', fgColor='1e3a8a')

    # Donnees
    for row, m in enumerate(Materiel.objects.all().order_by('nom'), 2):
        ws.cell(row=row, column=1, value=m.nom)
        ws.cell(row=row, column=2, value=str(m.categorie))
        ws.cell(row=row, column=3, value=m.numero_serie)
        ws.cell(row=row, column=4, value=m.etat)
        ws.cell(row=row, column=5, value=str(m.date_acquisition))

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="inventaire_materiels.xlsx"'
    wb.save(response)
    return response

@login_required
@user_passes_test(est_admin)
def export_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="rapport_materiels.pdf"'

    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("Rapport Inventaire Materiels - UFR SI", styles['Title']))
    elements.append(Spacer(1, 20))

    data = [['Nom', 'Categorie', 'N Serie', 'Etat']]
    for m in Materiel.objects.all().order_by('nom'):
        data.append([m.nom[:40], str(m.categorie), m.numero_serie, m.etat])

    table = Table(data, colWidths=[200, 100, 100, 80])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1e3a8a')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f0f7ff')]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
    ]))
    elements.append(table)
    doc.build(elements)
    return response
@login_required
@user_passes_test(est_admin)
def rapports(request):
    from emprunts.models import Infraction
    return render(request, 'dashboard/rapports.html', {
        'total_materiels': Materiel.objects.count(),
        'total_demandes': Demande.objects.count(),
        'total_etudiants': Utilisateur.objects.filter(role='etudiant').count(),
        'total_infractions': Infraction.objects.count(),
        'total_categories': Categorie.objects.count(),
        'demandes_attente': Demande.objects.filter(statut='en_attente').count(),
        'demandes_approuvees': Demande.objects.filter(statut='approuvee').count(),
        'etudiants_bloques': Utilisateur.objects.filter(est_bloque=True).count(),
    })

@login_required
@user_passes_test(est_admin)
def export_excel_demandes(request):
    statut = request.GET.get('statut', '')
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Demandes"
    headers = ['ID', 'Étudiant', 'Matériel', 'Date demande', 'Date début', 'Date fin', 'Statut']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill(fill_type='solid', fgColor='7c3aed')
    demandes = Demande.objects.all().order_by('-date_demande')
    if statut:
        demandes = demandes.filter(statut=statut)
    for row, d in enumerate(demandes, 2):
        materiel = d.lignes.first().materiel.nom if d.lignes.first() else '—'
        ws.cell(row=row, column=1, value=d.pk)
        ws.cell(row=row, column=2, value=d.utilisateur.get_full_name())
        ws.cell(row=row, column=3, value=materiel)
        ws.cell(row=row, column=4, value=str(d.date_demande.date()))
        ws.cell(row=row, column=5, value=str(d.date_debut))
        ws.cell(row=row, column=6, value=str(d.date_fin))
        ws.cell(row=row, column=7, value=d.statut)
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="demandes.xlsx"'
    wb.save(response)
    return response

@login_required
@user_passes_test(est_admin)
def export_excel_etudiants(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Étudiants"
    headers = ['Nom', 'Prénom', 'Email', 'Filière', 'Niveau', 'Téléphone', 'Infractions', 'Bloqué']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill(fill_type='solid', fgColor='0f766e')
    for row, e in enumerate(Utilisateur.objects.filter(role='etudiant'), 2):
        ws.cell(row=row, column=1, value=e.last_name)
        ws.cell(row=row, column=2, value=e.first_name)
        ws.cell(row=row, column=3, value=e.email)
        ws.cell(row=row, column=4, value=e.filiere)
        ws.cell(row=row, column=5, value=e.niveau)
        ws.cell(row=row, column=6, value=e.telephone)
        ws.cell(row=row, column=7, value=e.nombre_infractions)
        ws.cell(row=row, column=8, value='Oui' if e.est_bloque else 'Non')
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="etudiants.xlsx"'
    wb.save(response)
    return response

@login_required
@user_passes_test(est_admin)
def export_excel_infractions(request):
    from emprunts.models import Infraction
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Infractions"
    headers = ['Étudiant', 'Type', 'Description', 'Date', 'Demande']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill(fill_type='solid', fgColor='dc2626')
    for row, i in enumerate(Infraction.objects.all().order_by('-date'), 2):
        ws.cell(row=row, column=1, value=i.utilisateur.get_full_name())
        ws.cell(row=row, column=2, value=i.type_infraction)
        ws.cell(row=row, column=3, value=i.description)
        ws.cell(row=row, column=4, value=str(i.date.date()))
        ws.cell(row=row, column=5, value=i.demande.pk if i.demande else '—')
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="infractions.xlsx"'
    wb.save(response)
    return response

@login_required
@user_passes_test(est_admin)
def export_excel_categories(request):
    from django.db.models import Count
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Catégories"
    headers = ['Catégorie', 'Description', 'Nombre de matériels']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill(fill_type='solid', fgColor='1e3a8a')
    for row, c in enumerate(Categorie.objects.annotate(nb=Count('materiel')), 2):
        ws.cell(row=row, column=1, value=c.libelle)
        ws.cell(row=row, column=2, value=c.description)
        ws.cell(row=row, column=3, value=c.nb)
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="categories.xlsx"'
    wb.save(response)
    return response

@login_required
@user_passes_test(est_admin)
def export_excel_bloques(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Comptes bloqués"
    headers = ['Nom', 'Prénom', 'Email', 'Infractions', 'Motif blocage']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True, color='FFFFFF')
        cell.fill = PatternFill(fill_type='solid', fgColor='991b1b')
    for row, e in enumerate(Utilisateur.objects.filter(est_bloque=True), 2):
        ws.cell(row=row, column=1, value=e.last_name)
        ws.cell(row=row, column=2, value=e.first_name)
        ws.cell(row=row, column=3, value=e.email)
        ws.cell(row=row, column=4, value=e.nombre_infractions)
        ws.cell(row=row, column=5, value=e.motif_blocage)
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="comptes_bloques.xlsx"'
    wb.save(response)
    return response
from materiels.models import Materiel, Categorie, Maintenance

@login_required
@user_passes_test(est_admin)
def liste_maintenances(request):
    statut = request.GET.get('statut', '')
    maintenances = Maintenance.objects.all()
    if statut:
        maintenances = maintenances.filter(statut=statut)
    return render(request, 'dashboard/liste_maintenances.html', {
        'maintenances': maintenances,
        'statut': statut,
        'total': Maintenance.objects.count(),
        'signales': Maintenance.objects.filter(statut='signale').count(),
        'en_cours': Maintenance.objects.filter(statut='en_cours').count(),
        'repares': Maintenance.objects.filter(statut='repare').count(),
    })

@login_required
@user_passes_test(est_admin)
def signaler_maintenance(request):
    if request.method == 'POST':
        materiel_id = request.POST.get('materiel')
        materiel = get_object_or_404(Materiel, pk=materiel_id)
        Maintenance.objects.create(
            materiel=materiel,
            type_maintenance=request.POST.get('type_maintenance'),
            description=request.POST.get('description'),
            signale_par=request.user,
            technicien=request.POST.get('technicien', ''),
        )
        materiel.etat = 'maintenance'
        materiel.save()
        messages.success(request, f"Maintenance signalée pour {materiel.nom} !")
        return redirect('liste_maintenances')
    materiels = Materiel.objects.all().order_by('nom')
    return render(request, 'dashboard/form_maintenance.html', {
        'materiels': materiels,
        'titre': 'Signaler une panne'
    })

@login_required
@user_passes_test(est_admin)
def modifier_maintenance(request, pk):
    from django.utils import timezone
    maintenance = get_object_or_404(Maintenance, pk=pk)
    if request.method == 'POST':
        maintenance.statut = request.POST.get('statut')
        maintenance.technicien = request.POST.get('technicien', '')
        maintenance.cout_reparation = request.POST.get('cout_reparation', 0)
        maintenance.notes = request.POST.get('notes', '')
        if maintenance.statut == 'repare':
            maintenance.date_reparation = timezone.now()
            maintenance.materiel.etat = 'disponible'
            maintenance.materiel.save()
        elif maintenance.statut == 'irreparable':
            maintenance.materiel.etat = 'maintenance'
            maintenance.materiel.save()
        maintenance.save()
        messages.success(request, "Maintenance mise à jour !")
        return redirect('liste_maintenances')
    return render(request, 'dashboard/modifier_maintenance.html', {
        'maintenance': maintenance
    })