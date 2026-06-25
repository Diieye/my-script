# ============================================================
# SCRIPT 01 – Fondamentaux Python
# Cours   : Python Bootcamp (Udemy)
# Auteur  : Mohamadou
# Date    : Juin 2026
# ============================================================
# Ce script couvre : variables, listes, boucles, fonctions,
# dictionnaires et manipulation de fichiers texte.
# ============================================================

# --- 1. Variables et types de données ---
nom_pays    = "Sénégal"
superficie  = 196_722        # km²
population  = 17_800_000
est_cotier  = True

print(f"Pays       : {nom_pays}")
print(f"Superficie : {superficie:,} km²")
print(f"Population : {population:,} habitants")
print(f"Côtier     : {est_cotier}")

# --- 2. Listes et boucles ---
regions = ["Dakar", "Thiès", "Saint-Louis", "Ziguinchor", "Tambacounda"]
print("\n--- Régions du Sénégal ---")
for i, region in enumerate(regions, start=1):
    print(f"  {i}. {region}")

# Compréhension de liste : régions dont le nom fait plus de 5 lettres
longues = [r for r in regions if len(r) > 5]
print(f"\nRégions (>5 lettres) : {longues}")

# --- 3. Dictionnaires ---
donnees_regions = {
    "Dakar"       : {"superficie_km2": 550,    "population": 3_700_000},
    "Thiès"       : {"superficie_km2": 6_601,  "population": 2_000_000},
    "Saint-Louis" : {"superficie_km2": 19_034, "population": 1_100_000},
}

print("\n--- Densité de population par région ---")
for region, info in donnees_regions.items():
    densite = info["population"] / info["superficie_km2"]
    print(f"  {region:15s} : {densite:.1f} hab/km²")

# --- 4. Fonctions ---
def classer_densite(densite: float) -> str:
    """Retourne une catégorie de densité de population."""
    if densite > 1000:
        return "Très dense"
    elif densite > 100:
        return "Dense"
    elif densite > 10:
        return "Modérée"
    else:
        return "Faible"

print("\n--- Classification des densités ---")
for region, info in donnees_regions.items():
    densite = info["population"] / info["superficie_km2"]
    classe  = classer_densite(densite)
    print(f"  {region:15s} : {classe}")

# --- 5. Écriture d'un fichier CSV simple ---
import csv, os

os.makedirs("output", exist_ok=True)
fichier_csv = "output/regions_senegal.csv"

with open(fichier_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["region", "superficie_km2", "population", "densite"])
    writer.writeheader()
    for region, info in donnees_regions.items():
        densite = round(info["population"] / info["superficie_km2"], 2)
        writer.writerow({
            "region"        : region,
            "superficie_km2": info["superficie_km2"],
            "population"    : info["population"],
            "densite"       : densite,
        })

print(f"\n Fichier exporté : {fichier_csv}")
