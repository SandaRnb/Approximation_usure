from datetime import date, datetime, timedelta
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

from models import Machine
from services.simulator import Simulator
from services.statistics import Statistics


class Graphs:
    def __init__(self, statistics: Statistics, simulator: Simulator | None = None):
        self.statistics = statistics
        self.simulator = simulator or Simulator()

    def _nom_machine(self, id_machine: int) -> str:
        for machine in self.statistics.machines:
            if machine.id_machine == id_machine:
                return machine.nom_machine
        return f"Machine {id_machine}"

    def _nom_produit(self, id_produit: int) -> str:
        for produit in self.statistics.produits:
            if produit.id_produit == id_produit:
                return produit.nom_produit
        return f"Produit {id_produit}"

    def _dates_depuis_jours(self, jours: list[float], date_debut: date) -> list[datetime]:
        return [datetime.combine(date_debut + timedelta(days=int(round(j))), datetime.min.time()) for j in jours]

    def _cles_en_dates(self, cles: list[str]) -> list[datetime]:
        return [datetime.strptime(cle, "%Y-%m-%d") for cle in cles]

    def _cles_mois_en_dates(self, cles: list[str]) -> list[datetime]:
        return [datetime.strptime(f"{cle}-01", "%Y-%m-%d") for cle in cles]

    def _config_axe_dates(self, fig, ax, rotation: int = 30):
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
        ax.xaxis.set_major_locator(mdates.MonthLocator())
        ax.set_xlabel("Date")
        fig.autofmt_xdate(rotation=rotation)

    def _parametres_usure_machine(self, machine: Machine) -> dict:
        date_debut, date_fin = self.statistics.dates_periode_machine(machine.id_machine)
        nb_jours = self.statistics.nb_jours_machine(machine.id_machine)
        cadence = self.statistics.cadence_journaliere_machine(machine.id_machine)
        alpha, beta = self.statistics.coefficients_usure_journaliers(machine)
        pas = max(1.0, round(nb_jours / 15, 1))
        return {
            "date_debut": date_debut,
            "date_fin": date_fin,
            "nb_jours": nb_jours,
            "cadence": cadence,
            "alpha": alpha,
            "beta": beta,
            "pas": pas,
        }

    def courbe_usure(self, machine: Machine, cadence: float | None = None):
        return self.courbe_approximation_usure(machine, cadence)

    def courbe_approximation_usure(
        self,
        machine: Machine,
        cadence: float | None = None,
    ):
        params = self._parametres_usure_machine(machine)
        cadence_actuelle = cadence if cadence is not None else params["cadence"]
        pas_initial = self.simulator.pas
        self.simulator.pas = params["pas"]

        temps_rk, usures_rk = self.simulator.simuler_evolution_usure(
            machine,
            params["nb_jours"],
            cadence_actuelle,
            params["alpha"],
            params["beta"],
        )
        temps_exact, usures_exact = self.simulator.evolution_usure_exacte(
            machine,
            params["nb_jours"],
            cadence_actuelle,
            alpha=params["alpha"],
            beta=params["beta"],
        )
        self.simulator.pas = pas_initial

        dates_exact = self._dates_depuis_jours(temps_exact, params["date_debut"])
        dates_rk = self._dates_depuis_jours(temps_rk, params["date_debut"])

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(
            dates_exact,
            usures_exact,
            linewidth=2,
            color="steelblue",
            label="Solution exacte",
        )
        ax.plot(
            dates_rk,
            usures_rk,
            marker="o",
            linestyle="--",
            linewidth=2,
            color="crimson",
            label=f"Approximation Runge-Kutta (pas = {params['pas']:.0f} j)",
        )
        ax.set_title(
            f"Évolution de l'usure — {machine.nom_machine}\n"
            f"Période : {params['date_debut']} → {params['date_fin']} "
            f"({params['nb_jours']} j) | cadence = {cadence_actuelle:.1f} pièces/j\n"
            f"dU/dt = {params['alpha']:.6f}×cadence + {params['beta']:.6f}×U"
        )
        ax.set_ylabel("Taux d'usure")
        self._config_axe_dates(fig, ax)
        ax.legend()
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        return fig

    def production_par_machine(self):
        data = self.statistics.production_totale_par_machine()
        labels = [self._nom_machine(id_machine) for id_machine in data]
        values = list(data.values())

        fig, ax = plt.subplots(figsize=(9, 5))
        ax.bar(labels, values, color="steelblue")
        debut, fin = self.statistics.dates_periode()
        ax.set_title(f"Production totale par machine ({debut} → {fin})")
        ax.set_xlabel("Machine")
        ax.set_ylabel("Quantité produite (pièces)")
        ax.tick_params(axis="x", rotation=30)
        fig.tight_layout()
        return fig

    def production_par_date(self):
        data = self.statistics.production_par_mois()
        dates = self._cles_mois_en_dates(list(data.keys()))
        values = list(data.values())

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(dates, values, marker="o", linewidth=2, color="darkorange")
        debut, fin = self.statistics.dates_periode()
        ax.set_title(f"Production mensuelle ({debut} → {fin})")
        ax.set_ylabel("Quantité produite (pièces)")
        self._config_axe_dates(fig, ax, rotation=45)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        return fig

    def commandes_par_date(self):
        data = self.statistics.commandes_par_mois()
        dates = self._cles_mois_en_dates(list(data.keys()))
        values = list(data.values())

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(dates, values, marker="s", linewidth=2, color="royalblue")
        debut, fin = self.statistics.dates_periode()
        ax.set_title(f"Commandes mensuelles ({debut} → {fin})")
        ax.set_ylabel("Quantité commandée (pièces)")
        self._config_axe_dates(fig, ax, rotation=45)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        return fig

    def maintenances_par_type(self):
        data = self.statistics.maintenances_par_type()
        labels = list(data.keys())
        values = list(data.values())

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.bar(labels, values, color="seagreen")
        debut, fin = self.statistics.dates_periode()
        ax.set_title(f"Maintenances par type ({debut} → {fin})")
        ax.set_xlabel("Type d'intervention")
        ax.set_ylabel("Nombre d'interventions")
        ax.tick_params(axis="x", rotation=20)
        fig.tight_layout()
        return fig

    def maintenances_par_mois(self):
        data = self.statistics.maintenances_par_mois()
        dates = self._cles_mois_en_dates(list(data.keys()))
        values = list(data.values())

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.bar(dates, values, width=20, color="seagreen", align="center")
        debut, fin = self.statistics.dates_periode()
        ax.set_title(f"Maintenances par mois ({debut} → {fin})")
        ax.set_ylabel("Nombre d'interventions")
        self._config_axe_dates(fig, ax, rotation=45)
        ax.grid(True, alpha=0.3, axis="y")
        fig.tight_layout()
        return fig

    def stock_par_type(self):
        data = self.statistics.stock_par_type()
        labels = list(data.keys())
        values = list(data.values())

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
        ax.set_title("Répartition du stock par type d'article")
        fig.tight_layout()
        return fig

    def comparer_usure_machines(self, machines: list[Machine] | None = None):
        machines = machines or self.statistics.machines
        debut, fin = self.statistics.dates_periode()
        nb_jours = self.statistics.nb_jours_periode()

        cadences = {
            machine.id_machine: self.statistics.cadence_journaliere_machine(machine.id_machine)
            for machine in machines
        }
        coefficients = {
            machine.id_machine: self.statistics.coefficients_usure_journaliers(machine)
            for machine in machines
        }
        resultats = self.simulator.comparer_machines(
            machines,
            nb_jours,
            cadences,
            coefficients,
        )
        labels = list(resultats.keys())
        values = list(resultats.values())

        fig, ax = plt.subplots(figsize=(9, 5))
        ax.bar(labels, values, color="indianred")
        ax.set_title(
            f"Usure simulée au {fin}\n"
            f"Période des données : {debut} → {fin} ({nb_jours} jours)"
        )
        ax.set_xlabel("Machine")
        ax.set_ylabel("Taux d'usure projeté")
        ax.tick_params(axis="x", rotation=30)
        fig.tight_layout()
        return fig

    def ecart_commande_production(self):
        data = self.statistics.ecart_commande_production()
        labels = [self._nom_produit(id_produit) for id_produit in data]
        values = list(data.values())

        fig, ax = plt.subplots(figsize=(9, 5))
        colors = ["crimson" if value > 0 else "mediumseagreen" for value in values]
        ax.bar(labels, values, color=colors)
        ax.axhline(0, color="black", linewidth=0.8)
        debut, fin = self.statistics.dates_periode()
        ax.set_title(f"Écart commandes - production par produit ({debut} → {fin})")
        ax.set_xlabel("Produit")
        ax.set_ylabel("Écart en pièces (positif = commande > production)")
        ax.tick_params(axis="x", rotation=30)
        fig.tight_layout()
        return fig

    def sauvegarder(self, fig, chemin: str | Path):
        fig.savefig(chemin, dpi=150, bbox_inches="tight")

    def afficher(self, fig):
        plt.show()
