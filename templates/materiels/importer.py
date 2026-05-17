# importer.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_material.settings')
django.setup()

from materials.models import Material
from django.contrib.auth.models import User

def importer_materiels():
    print("=" * 50)
    print("📥 IMPORTATION DU MATERIEL UFR SI")
    print("=" * 50)
    
    # Liste des matériels de l'inventaire
    materiels_a_ajouter = [
        # === LABO TOPOGRAPHIE ===
        {"designation": "Station totale Leica TS07", "labo": "Topo", "quantite": 8},
        {"designation": "Station totale CTS-112 R4", "labo": "Topo", "quantite": 7},
        {"designation": "GPS différentiel i50", "labo": "Topo", "quantite": 4},
        {"designation": "GPS différentiel i73", "labo": "Topo", "quantite": 5},
        {"designation": "Récepteur GNSS GS14", "labo": "Topo", "quantite": 6},
        {"designation": "Niveau électronique numérique", "labo": "Topo", "quantite": 1},
        {"designation": "Niveau optique de précision", "labo": "Topo", "quantite": 9},
        {"designation": "Trépied en aluminium", "labo": "Topo", "quantite": 42},
        {"designation": "Prisme avec réflecteur Leica", "labo": "Topo", "quantite": 22},
        {"designation": "Canne porte prisme", "labo": "Topo", "quantite": 10},
        {"designation": "Mire télescopique 4m", "labo": "Topo", "quantite": 9},
        {"designation": "Garmin MAPS 65S GPS", "labo": "Topo", "quantite": 20},
        
        # === LABO GEOTECHNIQUE ===
        {"designation": "Œdomètre + accessoires", "labo": "Geotec", "quantite": 2},
        {"designation": "Presse CBR + accessoires", "labo": "Geotec", "quantite": 1},
        {"designation": "Appareil cisaillement", "labo": "Geotec", "quantite": 2},
        {"designation": "Moule CBR", "labo": "Geotec", "quantite": 10},
        {"designation": "Moule Proctor", "labo": "Geotec", "quantite": 2},
        {"designation": "Balance électronique précision", "labo": "Geotec", "quantite": 3},
        {"designation": "Étuve de séchage", "labo": "Geotec", "quantite": 2},
        {"designation": "Tamis série complète", "labo": "Geotec", "quantite": 30},
        
        # === LABO GEOPHYSIQUE ===
        {"designation": "Résistivimètre ADEM Terrameter", "labo": "Geophysique", "quantite": 1},
        {"designation": "Radar UNITI E-SCAN", "labo": "Geophysique", "quantite": 1},
        {"designation": "Conductivimètre EM31 MK2", "labo": "Geophysique", "quantite": 1},
        {"designation": "Magnétomètre MN1", "labo": "Geophysique", "quantite": 1},
        {"designation": "Sismographe 24 canaux", "labo": "Geophysique", "quantite": 1},
        
        # === LABO GENIE CIVIL ===
        {"designation": "Presse bloc 30000KN", "labo": "Genie-Civil", "quantite": 1},
        {"designation": "Appareil bille anneau", "labo": "Genie-Civil", "quantite": 1},
        {"designation": "Moule Marshall", "labo": "Genie-Civil", "quantite": 9},
        {"designation": "Viscomètre Engler", "labo": "Genie-Civil", "quantite": 1},
        {"designation": "Pénétromètre à bitume", "labo": "Genie-Civil", "quantite": 1},
        {"designation": "Cône d'Abrams", "labo": "Genie-Civil", "quantite": 4},
    ]
    
    compteur = 0
    for item in materiels_a_ajouter:
        # Vérifier si le matériel existe déjà
        if not Material.objects.filter(designation=item["designation"]).exists():
            try:
                material = Material.objects.create(
                    designation=item["designation"],
                    description=f"Matériel de {item['labo']} - UFR Sciences de l'Ingénieur",
                    quantite=item["quantite"],
                    quantite_disponible=item["quantite"],
                    statut="disponible"
                )
                compteur += 1
                print(f"✅ Ajouté: {item['designation']} (x{item['quantite']})")
            except Exception as e:
                print(f"❌ Erreur: {item['designation']} - {e}")
        else:
            print(f"⏭️ Déjà existant: {item['designation']}")
    
    print("\n" + "=" * 50)
    print(f"📊 IMPORTATION TERMINEE !")
    print(f"   ➜ {compteur} nouveaux matériels ajoutés")
    print(f"   ➜ Total dans la base: {Material.objects.count()}")
    print("=" * 50)

if __name__ == "__main__":
    importer_materiels()