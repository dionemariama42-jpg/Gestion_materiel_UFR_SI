"""
Script d'importation des matériels de l'inventaire UFR SI dans Django.
Copier ce fichier à la racine du projet (même niveau que manage.py)
et lancer avec : python manage.py shell < importer_materiels.py
"""

import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_materiel.settings')

from materiels.models import Categorie, Materiel
from datetime import date

print("=== Importation des matériels UFR SI ===\n")

# ============================================================
# DÉFINITION DES CATÉGORIES ET MATÉRIELS PAR FILIÈRE
# ============================================================

donnees = {

    # ── LABO TOPOGRAPHIE ─────────────────────────────────────
    "Récepteurs GNSS / GPS": {
        "filiere": "Topographie - Géomatique",
        "materiels": [
            {"nom": "GPS différentiel i50 de précision + 2 Batteries extra + accessoires complets", "serie_base": "GPS-i50", "quantite": 4},
            {"nom": "GPS Différentiel i73 + accessoires", "serie_base": "GPS-i73", "quantite": 5},
            {"nom": "Batterie externe pour récepteur GS14", "serie_base": "BAT-GS14", "quantite": 9},
            {"nom": "Embase + Adaptateur d'embase pour antenne GS14", "serie_base": "EMB-GS14", "quantite": 15},
            {"nom": "Chargeur de batterie Leica GKL221 + câble alimentation", "serie_base": "CHG-GKL221", "quantite": 10},
        ]
    },

    "Stations Totales": {
        "filiere": "Topographie - Géomatique",
        "materiels": [
            {"nom": "Station totale non robotisée + 2 batteries extra + accessoires", "serie_base": "ST-NR", "quantite": 8},
            {"nom": "Station Totale CTS-112 R4 + accessoires", "serie_base": "ST-CTS112", "quantite": 7},
            {"nom": "Batterie Interne pour station totale Leica", "serie_base": "BAT-ST", "quantite": 2},
        ]
    },

    "Accessoires Topographiques": {
        "filiere": "Topographie - Géomatique",
        "materiels": [
            {"nom": "Trépied en aluminium", "serie_base": "TRP-AL", "quantite": 42},
            {"nom": "Prisme muni d'un réflecteur pour station totale Leica", "serie_base": "PRS-LC", "quantite": 22},
            {"nom": "Support pour prisme Leica GRT144", "serie_base": "SUP-GRT144", "quantite": 2},
            {"nom": "Canne porte prisme Leica GLS 11", "serie_base": "CAN-GLS11", "quantite": 2},
            {"nom": "Paire de Talkie-Walkie", "serie_base": "TLK-WLK", "quantite": 6},
        ]
    },

    "Niveaux et Altimétrie": {
        "filiere": "Topographie - Géomatique",
        "materiels": [
            {"nom": "Niveau électronique numérique + trépied + mire code barre 4m", "serie_base": "NIV-ELEC", "quantite": 1},
            {"nom": "Niveau optique de précision + mire + trépied", "serie_base": "NIV-OPT", "quantite": 9},
        ]
    },

    # ── LABO GÉOTECHNIQUE ─────────────────────────────────────
    "Appareils de Géotechnique": {
        "filiere": "Géotechnique",
        "materiels": [
            {"nom": "Oedomètre + accessoires", "serie_base": "OED", "quantite": 2},
            {"nom": "Presse CBR et MARCHAL + accessoires", "serie_base": "CBR-PRESS", "quantite": 1},
            {"nom": "Appareil cisaillement + accessoires", "serie_base": "CIS-APP", "quantite": 2},
            {"nom": "Triaxial + accessoires", "serie_base": "TRI-AX", "quantite": 1},
            {"nom": "Perméamètre à charge variable", "serie_base": "PERM-CV", "quantite": 1},
            {"nom": "Appareil de Proctor + accessoires", "serie_base": "PROC-APP", "quantite": 2},
        ]
    },

    "Moules et Accessoires Géotechnique": {
        "filiere": "Géotechnique",
        "materiels": [
            {"nom": "Moule CBR 3 séries x 3", "serie_base": "MLD-CBR", "quantite": 10},
            {"nom": "Cellule odométrique", "serie_base": "CELL-OED", "quantite": 4},
            {"nom": "Pierre poreuse ronde GM", "serie_base": "PIR-POR", "quantite": 5},
            {"nom": "Disque surcharge", "serie_base": "DSQ-SUR", "quantite": 5},
            {"nom": "Plateau de gonflement", "serie_base": "PLT-GON", "quantite": 10},
            {"nom": "Boîte de cisaillement", "serie_base": "BTE-CIS", "quantite": 5},
        ]
    },

    # ── LABO GÉOPHYSIQUE ─────────────────────────────────────
    "Appareils de Géophysique": {
        "filiere": "Géophysique",
        "materiels": [
            {"nom": "Résistivimètre ADEM TERRAMETER LS LULD IMAGING Système", "serie_base": "RES-ADEM", "quantite": 1},
            {"nom": "Radar UNITI ESCAM + accessoires", "serie_base": "RAD-UNI", "quantite": 1},
            {"nom": "Conductivimètre EM31 MK2 with HAND HELD PC + Accessoires", "serie_base": "COND-EM31", "quantite": 1},
            {"nom": "Magnétomètre MN1", "serie_base": "MAG-MN1", "quantite": 1},
            {"nom": "Sismographe à 24 cannons", "serie_base": "SIS-24", "quantite": 1},
        ]
    },

    # ── LABO GÉNIE CIVIL ─────────────────────────────────────
    "Appareils de Génie Civil": {
        "filiere": "Génie Civil",
        "materiels": [
            {"nom": "Presse Bloc 30000KN Footmètre", "serie_base": "PRESS-30K", "quantite": 1},
            {"nom": "Appareil Bille Anneau Manuel Complet", "serie_base": "APP-BA", "quantite": 1},
            {"nom": "Moule Marshall Complet NF/EN/ASTM", "serie_base": "MLD-MAR", "quantite": 9},
            {"nom": "Dame Marshall Manuel", "serie_base": "DAM-MAR", "quantite": 1},
            {"nom": "Viscosimètre Engler", "serie_base": "VIS-ENG", "quantite": 1},
            {"nom": "Pénétromètre à Bitume Manuel Numérique", "serie_base": "PEN-BIT", "quantite": 1},
        ]
    },

    # ── PROCASEF / INFORMATIQUE ─────────────────────────────
    "Matériel Informatique": {
        "filiere": "PROCASEF",
        "materiels": [
            {"nom": "Tablettes Galaxy + accessoires", "serie_base": "TAB-GAL", "quantite": 50},
            {"nom": "Ordinateur Fixe Lenovo + accessoires", "serie_base": "PC-LEN", "quantite": 48},
            {"nom": "Ordinateur Portable HP Core i5", "serie_base": "LAP-HP-I5", "quantite": 4},
            {"nom": "Ordinateur Portable HP OMEM Intel Core i7", "serie_base": "LAP-HP-I7", "quantite": 3},
            {"nom": "Imprimante multi fonctionnel", "serie_base": "IMP-MF", "quantite": 1},
            {"nom": "Antivirus Kaspersky", "serie_base": "ANT-KAS", "quantite": 20},
        ]
    },
}

# ============================================================
# IMPORTATION DANS LA BASE DE DONNÉES
# ============================================================

total_categories = 0
total_materiels  = 0
numero_serie     = 1000

for nom_categorie, data in donnees.items():
    # Créer ou récupérer la catégorie
    cat, created = Categorie.objects.get_or_create(
        libelle=nom_categorie,
        defaults={
            "description": f"Matériels du laboratoire - Filière {data['filiere']}"
        }
    )
    if created:
        total_categories += 1
        print(f"✅ Catégorie créée : {nom_categorie}")
    else:
        print(f"↩️  Catégorie existante : {nom_categorie}")

    # Créer les matériels
    for item in data["materiels"]:
        quantite = item["quantite"]
        for i in range(1, quantite + 1):
            num_serie = f"{item['serie_base']}-{numero_serie:04d}"
            numero_serie += 1

            # Vérifier si ce matériel existe déjà
            existe = Materiel.objects.filter(numero_serie=num_serie).exists()
            if not existe:
                Materiel.objects.create(
                    nom             = item["nom"],
                    categorie       = cat,
                    numero_serie    = num_serie,
                    etat            = "disponible",
                    description     = f"{item['nom']} - {data['filiere']} - Exemplaire {i}/{quantite}",
                    date_acquisition= date(2023, 1, 1),
                )
                total_materiels += 1

    print(f"   → {len(data['materiels'])} types de matériels importés")

print(f"\n{'='*50}")
print(f"✅ Importation terminée !")
print(f"   📁 Catégories créées : {total_categories}")
print(f"   🔭 Matériels créés   : {total_materiels}")
print(f"{'='*50}")