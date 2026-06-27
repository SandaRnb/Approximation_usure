projet_usine_plastique/

│
├── venv/                     # environnement virtuel (NE PAS TOUCHER)
│
├── data/                    # fichiers CSV
│   ├── machines.csv
│   ├── production.csv
│   ├── maintenance.csv
│   ├── stock.csv
│   ├── operateurs.csv
│   ├── produits.csv
│   └── commandes.csv
│
├── models/                 # objets métier (POO)
│   ├── machine.py
│   ├── production.py
│   ├── maintenance.py
│   ├── stock.py
│   ├── operateur.py
│   ├── produit.py
│   └── commande.py
│
├── algorithms/            # calcul scientifique
│   ├── euler.py
│   ├── rungekutta.py
│
├── services/              # logique de traitement
│   ├── data_loader.py     # lecture CSV
│   ├── simulator.py       # simulation usure machine
│   └── statistics.py     # calculs et analyses
│
├── visualization/         # graphiques
│   ├── graphs.py
│
├── ui/                    # interface graphique
│   ├── dashboard.py
│   ├── simulation_page.py
│   ├── machine_page.py
│   └── production_page.py
│
├── main.py                # point d’entrée du projet
│
└── requirements.txt      # dépendances