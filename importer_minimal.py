import os
import sys
import django

# Ajouter le chemin du projet
sys.path.append(r'C:\Users\SIMPLON\Desktop\TOUS LE S DOCS\gestion_materiel_ufr')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_materiel.settings')
django.setup()

from materiels.models import Categorie, Materiel
from datetime import date

print("📦 Import en cours...")

donnees = {
    "Géotechnique": {
        "materiels": [
            {"nom": "Oedomètre + accessoires", "qte": 2},
            {"nom": "Presse CBR", "qte": 1},
        ]
    },
    "Topographie": {
        "materiels": [
            {"nom": "Station totale", "qte": 8},
            {"nom": "GPS différentiel", "qte": 4},
        ]
    },
}

compteur = 0
numero = 1000

for cat_nom, cat_data in donnees.items():
    categorie, _ = Categorie.objects.get_or_create(libelle=cat_nom)
    for item in cat_data["materiels"]:
        for i in range(item["qte"]):
            num_serie = f"{cat_nom[:3].upper()}-{numero}"
            numero += 1
            materiel, created = Materiel.objects.get_or_create(
                numero_serie=num_serie,
                defaults={
                    "nom": item["nom"],
                    "categorie": categorie,
                    "etat": "disponible",
                    "description": f"{item['nom']} - Ex n°{i+1}/{item['qte']}",
                    "date_acquisition": date(2023, 1, 1),
                }
            )
            if created:
                compteur += 1
                print(f"✅ {item['nom']} - {num_serie}")

print(f"\n🎉 {compteur} matériel(s) ajouté(s)")