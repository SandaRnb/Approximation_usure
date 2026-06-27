import argparse
from pathlib import Path

import matplotlib.pyplot as plt

from services import DataLoader, Simulator, Statistics
from visualization import Graphs


def main():
    parser = argparse.ArgumentParser(description="Graphiques d'usure des machines")
    parser.add_argument(
        "-s",
        "--save",
        action="store_true",
        help="Sauvegarder les graphiques d'usure dans output/graphs/",
    )
    args = parser.parse_args()

    data = DataLoader().load_all()
    stats = Statistics(**data)
    graphs = Graphs(stats, Simulator())

    machine = data["machines"][0]
    params = graphs._parametres_usure_machine(machine)
    graphs.simulator.pas = params["pas"]
    figures = {
        "approximation_usure": graphs.courbe_approximation_usure(machine),
        "comparaison_usure_machines": graphs.comparer_usure_machines(),
        "production_mensuelle": graphs.production_par_date(),
    }

    if args.save:
        dossier = Path("output/graphs")
        dossier.mkdir(parents=True, exist_ok=True)

        fichiers = {
            dossier / "approximation_usure.png": figures["approximation_usure"],
            dossier / "comparaison_usure_machines.png": figures["comparaison_usure_machines"],
            dossier / "production_mensuelle.png": figures["production_mensuelle"],
        }

        for chemin, figure in fichiers.items():
            graphs.sauvegarder(figure, chemin)
            print(f"Sauvegardé : {chemin}")
            plt.close(figure)
    else:
        plt.show()


if __name__ == "__main__":
    main()
