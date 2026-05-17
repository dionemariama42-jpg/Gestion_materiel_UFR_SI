import os
import sys
import django
from datetime import date
import xlrd

sys.path.append(r'C:\Users\SIMPLON\Desktop\TOUS LE S DOCS\gestion_materiel_ufr')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_materiel.settings')
django.setup()

from materiels.models import Categorie, Materiel

fichier_excel = r'C:\Users\SIMPLON\Desktop\TOUS LE S DOCS\License 2\Developpement Web\INVENTAIRE MATERIEL UFR_SI 2023.xls'

print("📂 Lecture du fichier Excel...")
print("=" * 60)

wb = xlrd.open_workbook(fichier_excel)
total_materiels = 0
numero_serie = 1000

par_categorie = {
    'Géotechnique': [],
    'Géophysique': [],
    'Topographie': [],
    'Génie Civil': [],
    'Mobilier & Informatique': []
}

for sheet in wb.sheets():
    nom_onglet = sheet.name
    print(f"\n📁 Onglet : {nom_onglet}")
    
    if 'geotec' in nom_onglet.lower():
        categorie_nom = 'Géotechnique'
    elif 'geophys' in nom_onglet.lower():
        categorie_nom = 'Géophysique'
    elif 'topo' in nom_onglet.lower():
        categorie_nom = 'Topographie'
    elif 'genie' in nom_onglet.lower() or 'civil' in nom_onglet.lower():
        categorie_nom = 'Génie Civil'
    else:
        categorie_nom = 'Mobilier & Informatique'
    
    categorie, _ = Categorie.objects.get_or_create(libelle=categorie_nom)
    compteur = 0
    
    # Parcourir toutes les lignes
    for row_idx in range(sheet.nrows):
        row = sheet.row(row_idx)
        
        # La désignation est à la colonne 4 (colonne D)
        if len(row) > 4 and row[4].value:
            designation = str(row[4].value).strip()
            
            # Ignorer les en-têtes et lignes vides
            if len(designation) > 3 and not designation.startswith('N°') and not designation.startswith('DESIGNATION'):
                
                # Chercher la quantité (colonne 6 ou 7)
                quantite = 1
                if len(row) > 6 and row[6].value and isinstance(row[6].value, (int, float)):
                    quantite = int(row[6].value)
                elif len(row) > 7 and row[7].value and isinstance(row[7].value, (int, float)):
                    quantite = int(row[7].value)
                
                # Créer les exemplaires
                for i in range(quantite):
                    num_serie = f"{categorie_nom[:3].upper()}-{numero_serie:04d}"
                    numero_serie += 1
                    
                    materiel, created = Materiel.objects.get_or_create(
                        numero_serie=num_serie,
                        defaults={
                            "nom": designation,
                            "categorie": categorie,
                            "etat": "disponible",
                            "description": f"Provenance : {nom_onglet}",
                            "date_acquisition": date(2023, 1, 1),
                        }
                    )
                    if created:
                        compteur += 1
                        total_materiels += 1
                
                if quantite > 0:
                    print(f"   ✅ {designation} x{quantite}")
    
    print(f"   → {compteur} matériel(s) importé(s)")

print("\n" + "=" * 60)
print(f"🎉 TOTAL : {total_materiels} matériel(s) ajouté(s)")