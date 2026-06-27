import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
DATA = Path(__file__).resolve().parent.parent / "data"

machines_info = {
    1: {"base": 95, "cap": 120, "products": [1, 2], "operateur": 1, "stock": [1, 4, 7]},
    2: {"base": 70, "cap": 115, "products": [1, 2], "operateur": 1, "stock": [1, 2, 7]},
    3: {"base": 75, "cap": 100, "products": [3], "operateur": 2, "stock": [3, 11]},
    4: {"base": 58, "cap": 90, "products": [4, 1], "operateur": 3, "stock": [5, 6, 12]},
    5: {"base": 92, "cap": 110, "products": [1, 2, 3], "operateur": 4, "stock": [2, 4, 8]},
    6: {"base": 108, "cap": 130, "products": [5], "operateur": 5, "stock": [9, 10, 3]},
}

operateurs_rows = [
    {"id_operateur": 1, "nom": "Jean Dupont", "poste": "Technicien"},
    {"id_operateur": 2, "nom": "Maria Lopez", "poste": "Operateur"},
    {"id_operateur": 3, "nom": "Paul Martin", "poste": "Superviseur"},
    {"id_operateur": 4, "nom": "Sophie Bernard", "poste": "Operateur"},
    {"id_operateur": 5, "nom": "Ahmed Benali", "poste": "Technicien"},
    {"id_operateur": 6, "nom": "Claire Petit", "poste": "Responsable_production"},
]

machines_rows = [
    {
        "id_machine": 1,
        "nom_machine": "Presse_Injecteuse_A",
        "type_machine": "Injection",
        "capacite_production": 120,
        "taux_usure": 0.15,
        "alpha": 0.0025,
        "beta": 0.018,
        "id_operateur": 1,
    },
    {
        "id_machine": 2,
        "nom_machine": "Presse_Injecteuse_B",
        "type_machine": "Injection",
        "capacite_production": 115,
        "taux_usure": 0.28,
        "alpha": 0.0030,
        "beta": 0.022,
        "id_operateur": 1,
    },
    {
        "id_machine": 3,
        "nom_machine": "Coupeuse_Plastique",
        "type_machine": "Coupe",
        "capacite_production": 100,
        "taux_usure": 0.12,
        "alpha": 0.0018,
        "beta": 0.015,
        "id_operateur": 2,
    },
    {
        "id_machine": 4,
        "nom_machine": "Machine_Assemblage",
        "type_machine": "Assemblage",
        "capacite_production": 90,
        "taux_usure": 0.35,
        "alpha": 0.0020,
        "beta": 0.025,
        "id_operateur": 3,
    },
    {
        "id_machine": 5,
        "nom_machine": "Emballeuse",
        "type_machine": "Emballage",
        "capacite_production": 110,
        "taux_usure": 0.08,
        "alpha": 0.0012,
        "beta": 0.010,
        "id_operateur": 4,
    },
    {
        "id_machine": 6,
        "nom_machine": "Extrudeuse_PEHD",
        "type_machine": "Extrusion",
        "capacite_production": 130,
        "taux_usure": 0.22,
        "alpha": 0.0028,
        "beta": 0.020,
        "id_operateur": 5,
    },
]

produits_rows = [
    {"id_produit": 1, "nom_produit": "Bouteille_1L", "type_produit": "Emballage"},
    {"id_produit": 2, "nom_produit": "Bidon_5L", "type_produit": "Contenant"},
    {"id_produit": 3, "nom_produit": "Film_etirable", "type_produit": "Emballage"},
    {"id_produit": 4, "nom_produit": "Bac_stockage", "type_produit": "Contenant"},
    {"id_produit": 5, "nom_produit": "Tuyau_PVC", "type_produit": "Produit_fini"},
]

stock_rows = [
    {"id_stock": 1, "nom_article": "Vis_injection", "type_article": "Mecanique", "quantite": 250},
    {"id_stock": 2, "nom_article": "Courroie_transmission", "type_article": "Mecanique", "quantite": 45},
    {"id_stock": 3, "nom_article": "Filtre_hydraulique", "type_article": "Hydraulique", "quantite": 30},
    {"id_stock": 4, "nom_article": "Joint_torique", "type_article": "Hydraulique", "quantite": 180},
    {"id_stock": 5, "nom_article": "Resistance_chauffante", "type_article": "Electrique", "quantite": 60},
    {"id_stock": 6, "nom_article": "Moteur_step", "type_article": "Mecanique", "quantite": 12},
    {"id_stock": 7, "nom_article": "Lubrifiant_industriel", "type_article": "Consommable", "quantite": 85},
    {"id_stock": 8, "nom_article": "Granules_PVC", "type_article": "Matiere_premiere", "quantite": 500},
    {"id_stock": 9, "nom_article": "Granules_PEHD", "type_article": "Matiere_premiere", "quantite": 400},
    {"id_stock": 10, "nom_article": "Additifs_Plastique", "type_article": "Matiere_premiere", "quantite": 200},
    {"id_stock": 11, "nom_article": "Roulement_6205", "type_article": "Mecanique", "quantite": 38},
    {"id_stock": 12, "nom_article": "Capteur_temperature", "type_article": "Electrique", "quantite": 22},
]

start = date(2026, 1, 1)
end = date(2026, 6, 30)

rows_prod = []
rows_realiser = []
id_prod = 1
id_real = 1
d = start
while d <= end:
    month_factor = 0.85 + (d.month - 1) * 0.06
    seasonal = 1.0 + 0.08 * ((d.month - 1) % 3 - 1)
    weekend_factor = 0.55 if d.weekday() >= 5 else 1.0

    for mid, info in machines_info.items():
        if random.random() < (0.35 if d.weekday() >= 5 else 0.12):
            continue
        if random.random() < 0.08:
            continue

        pid = random.choice(info["products"])
        noise = random.uniform(-0.12, 0.12)
        qty = int(info["base"] * month_factor * seasonal * weekend_factor * (1 + noise))
        qty = max(25, min(info["cap"], qty))

        rows_prod.append(
            {
                "id_production": id_prod,
                "id_produit": pid,
                "date": d.isoformat(),
                "quantite_produit": qty,
            }
        )
        rows_realiser.append(
            {"id_realisation": id_real, "id_production": id_prod, "id_machine": mid}
        )
        id_real += 1

        if random.random() < 0.12:
            aide = random.choice([m for m in machines_info if m != mid])
            rows_realiser.append(
                {"id_realisation": id_real, "id_production": id_prod, "id_machine": aide}
            )
            id_real += 1

        id_prod += 1
    d += timedelta(days=1)

rows_cmd = []
rows_comp = []
id_cmd = 1
id_ligne = 1
d = start
while d <= end:
    if d.weekday() == 0 and random.random() < 0.7:
        rows_cmd.append({"id_commande": id_cmd, "date": d.isoformat()})
        nb_lignes = random.randint(1, 3)
        produits_choisis = random.sample([1, 2, 3, 4, 5], k=nb_lignes)
        for pid in produits_choisis:
            base = {1: 480, 2: 280, 3: 380, 4: 180, 5: 580}[pid]
            month_boost = 1.0 + (d.month - 1) * 0.09
            peak = 1.25 if d.day <= 7 else (1.15 if 20 <= d.day <= 28 else 1.0)
            qty = int(base * month_boost * peak * random.uniform(0.9, 1.1) / nb_lignes)
            rows_comp.append(
                {
                    "id_ligne": id_ligne,
                    "id_commande": id_cmd,
                    "id_produit": pid,
                    "quantite": qty,
                }
            )
            id_ligne += 1
        id_cmd += 1
    d += timedelta(days=1)

types = ["inspection", "nettoyage", "revision", "reparation", "remplacement_piece"]
rows_maint = []
id_maint = 1
for mid in range(1, 7):
    d = start + timedelta(days=random.randint(0, 10))
    while d <= end:
        interval = random.randint(18, 32)
        d += timedelta(days=interval)
        if d > end:
            break
        rows_maint.append(
            {
                "id_maintenance": id_maint,
                "id_machine": mid,
                "date": d.isoformat(),
                "type_intervention": random.choice(types),
            }
        )
        id_maint += 1

rows_maint.sort(key=lambda r: r["date"])
for i, r in enumerate(rows_maint, 1):
    r["id_maintenance"] = i

rows_stocker = []
id_liaison = 1
for mid, info in machines_info.items():
    for sid in info["stock"]:
        rows_stocker.append(
            {
                "id_liaison": id_liaison,
                "id_machine": mid,
                "id_stock": sid,
                "quantite_reservee": random.randint(5, 40),
            }
        )
        id_liaison += 1


def verifier_mcd():
    id_operateurs = {row["id_operateur"] for row in operateurs_rows}
    id_machines = {row["id_machine"] for row in machines_rows}
    id_produits = {row["id_produit"] for row in produits_rows}
    id_stock = {row["id_stock"] for row in stock_rows}
    id_productions = {row["id_production"] for row in rows_prod}
    id_commandes = {row["id_commande"] for row in rows_cmd}

    erreurs = []
    if {row["id_operateur"] for row in machines_rows} - id_operateurs:
        erreurs.append("Une machine reference un operateur inexistant.")
    if id_machines - {row["id_machine"] for row in rows_realiser}:
        erreurs.append("Chaque machine doit participer a au moins une production.")
    if {row["id_production"] for row in rows_realiser} - id_productions:
        erreurs.append("REALISER reference une production inexistante.")
    if {row["id_machine"] for row in rows_realiser} - id_machines:
        erreurs.append("REALISER reference une machine inexistante.")
    if id_machines - {row["id_machine"] for row in rows_maint}:
        erreurs.append("Chaque machine doit avoir au moins une maintenance.")
    if {row["id_machine"] for row in rows_maint} - id_machines:
        erreurs.append("MAINTENANCE reference une machine inexistante.")
    if {row["id_machine"] for row in rows_stocker} - id_machines:
        erreurs.append("STOCKER_DANS reference une machine inexistante.")
    if {row["id_stock"] for row in rows_stocker} - id_stock:
        erreurs.append("STOCKER_DANS reference un article de stock inexistant.")
    if {row["id_produit"] for row in rows_prod} - id_produits:
        erreurs.append("PRODUCTION reference un produit inexistant.")
    if id_commandes - {row["id_commande"] for row in rows_comp}:
        erreurs.append("Chaque commande doit contenir au moins un produit.")
    if {row["id_commande"] for row in rows_comp} - id_commandes:
        erreurs.append("COMPOSER reference une commande inexistante.")
    if {row["id_produit"] for row in rows_comp} - id_produits:
        erreurs.append("COMPOSER reference un produit inexistant.")

    if erreurs:
        raise ValueError("\n".join(erreurs))


verifier_mcd()

with open(DATA / "operateurs.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id_operateur", "nom", "poste"])
    w.writeheader()
    w.writerows(operateurs_rows)

with open(DATA / "machines.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(
        f,
        fieldnames=[
            "id_machine",
            "nom_machine",
            "type_machine",
            "capacite_production",
            "taux_usure",
            "alpha",
            "beta",
            "id_operateur",
        ],
    )
    w.writeheader()
    w.writerows(machines_rows)

with open(DATA / "produits.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id_produit", "nom_produit", "type_produit"])
    w.writeheader()
    w.writerows(produits_rows)

with open(DATA / "production.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(
        f, fieldnames=["id_production", "id_produit", "date", "quantite_produit"]
    )
    w.writeheader()
    w.writerows(rows_prod)

with open(DATA / "realiser.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id_realisation", "id_production", "id_machine"])
    w.writeheader()
    w.writerows(rows_realiser)

with open(DATA / "commandes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id_commande", "date"])
    w.writeheader()
    w.writerows(rows_cmd)

with open(DATA / "composer.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id_ligne", "id_commande", "id_produit", "quantite"])
    w.writeheader()
    w.writerows(rows_comp)

with open(DATA / "maintenance.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(
        f, fieldnames=["id_maintenance", "id_machine", "date", "type_intervention"]
    )
    w.writeheader()
    w.writerows(rows_maint)

with open(DATA / "stock.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id_stock", "nom_article", "type_article", "quantite"])
    w.writeheader()
    w.writerows(stock_rows)

with open(DATA / "stocker_dans.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(
        f, fieldnames=["id_liaison", "id_machine", "id_stock", "quantite_reservee"]
    )
    w.writeheader()
    w.writerows(rows_stocker)

print(f"production: {len(rows_prod)} | realiser: {len(rows_realiser)}")
print(f"commandes: {len(rows_cmd)} | composer: {len(rows_comp)}")
print(f"maintenances: {len(rows_maint)} | stocker_dans: {len(rows_stocker)}")
print(f"periode: {start} -> {end}")
