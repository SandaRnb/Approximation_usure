from collections import defaultdict
from datetime import date, datetime

from models import (
    Machine,
    Production,
    Maintenance,
    Stock,
    Commande,
    Produit,
    Operateur,
    Realiser,
    StockerDans,
    Composer,
)


def _parse_date(value: str) -> date:
    return datetime.strptime(value, "%Y-%m-%d").date()


class Statistics:
    def __init__(
        self,
        machines: list[Machine] | None = None,
        productions: list[Production] | None = None,
        maintenances: list[Maintenance] | None = None,
        stock: list[Stock] | None = None,
        commandes: list[Commande] | None = None,
        produits: list[Produit] | None = None,
        operateurs: list[Operateur] | None = None,
        realisations: list[Realiser] | None = None,
        stocker_dans: list[StockerDans] | None = None,
        compositions: list[Composer] | None = None,
    ):
        self.machines = machines or []
        self.productions = productions or []
        self.maintenances = maintenances or []
        self.stock = stock or []
        self.commandes = commandes or []
        self.produits = produits or []
        self.operateurs = operateurs or []
        self.realisations = realisations or []
        self.stocker_dans = stocker_dans or []
        self.compositions = compositions or []

        self._productions_par_id = {p.id_production: p for p in self.productions}
        self._machines_par_production = self._indexer_machines_par_production()

    def _indexer_machines_par_production(self) -> dict[int, list[int]]:
        index: dict[int, list[int]] = defaultdict(list)
        for realisation in self.realisations:
            index[realisation.id_production].append(realisation.id_machine)
        return dict(index)

    def machines_de_production(self, id_production: int) -> list[int]:
        return self._machines_par_production.get(id_production, [])

    def productions_de_machine(self, id_machine: int) -> list[Production]:
        ids = {
            realisation.id_production
            for realisation in self.realisations
            if realisation.id_machine == id_machine
        }
        return [p for p in self.productions if p.id_production in ids]

    def dates_periode(self) -> tuple[date, date]:
        dates: list[date] = []
        for production in self.productions:
            dates.append(_parse_date(production.date))
        for commande in self.commandes:
            dates.append(_parse_date(commande.date))
        for maintenance in self.maintenances:
            dates.append(_parse_date(maintenance.date))
        if not dates:
            today = date.today()
            return today, today
        return min(dates), max(dates)

    def nb_jours_periode(self) -> int:
        debut, fin = self.dates_periode()
        return max((fin - debut).days, 1)

    def dates_periode_machine(self, id_machine: int) -> tuple[date, date]:
        dates = [_parse_date(production.date) for production in self.productions_de_machine(id_machine)]
        if not dates:
            return self.dates_periode()
        return min(dates), max(dates)

    def nb_jours_machine(self, id_machine: int) -> int:
        debut, fin = self.dates_periode_machine(id_machine)
        return max((fin - debut).days, 1)

    def cadence_journaliere_machine(self, id_machine: int) -> float:
        total = sum(production.quantite_produit for production in self.productions_de_machine(id_machine))
        return total / self.nb_jours_machine(id_machine)

    def production_par_date(self) -> dict[str, int]:
        totaux: dict[str, int] = defaultdict(int)
        for production in self.productions:
            totaux[production.date] += production.quantite_produit
        return dict(sorted(totaux.items()))

    def production_par_mois(self) -> dict[str, int]:
        totaux: dict[str, int] = defaultdict(int)
        for production in self.productions:
            mois = production.date[:7]
            totaux[mois] += production.quantite_produit
        return dict(sorted(totaux.items()))

    def production_par_date_machine(self, id_machine: int) -> dict[str, int]:
        totaux: dict[str, int] = defaultdict(int)
        for production in self.productions_de_machine(id_machine):
            totaux[production.date] += production.quantite_produit
        return dict(sorted(totaux.items()))

    def commandes_par_date(self) -> dict[str, int]:
        dates_commandes = {c.id_commande: c.date for c in self.commandes}
        totaux: dict[str, int] = defaultdict(int)
        for composition in self.compositions:
            totaux[dates_commandes[composition.id_commande]] += composition.quantite
        return dict(sorted(totaux.items()))

    def commandes_par_mois(self) -> dict[str, int]:
        dates_commandes = {c.id_commande: c.date for c in self.commandes}
        totaux: dict[str, int] = defaultdict(int)
        for composition in self.compositions:
            mois = dates_commandes[composition.id_commande][:7]
            totaux[mois] += composition.quantite
        return dict(sorted(totaux.items()))

    def maintenances_par_mois(self) -> dict[str, int]:
        totaux: dict[str, int] = defaultdict(int)
        for maintenance in self.maintenances:
            mois = maintenance.date[:7]
            totaux[mois] += 1
        return dict(sorted(totaux.items()))

    def production_totale_par_machine(self) -> dict[int, int]:
        totaux: dict[int, int] = defaultdict(int)
        for realisation in self.realisations:
            production = self._productions_par_id[realisation.id_production]
            totaux[realisation.id_machine] += production.quantite_produit
        return dict(totaux)

    def production_moyenne_par_machine(self) -> dict[int, float]:
        totaux = self.production_totale_par_machine()
        comptes: dict[int, int] = defaultdict(int)
        for realisation in self.realisations:
            comptes[realisation.id_machine] += 1
        return {
            id_machine: totaux[id_machine] / comptes[id_machine]
            for id_machine in totaux
        }

    def production_par_produit(self) -> dict[int, int]:
        totaux: dict[int, int] = defaultdict(int)
        for production in self.productions:
            totaux[production.id_produit] += production.quantite_produit
        return dict(totaux)

    def maintenances_par_machine(self) -> dict[int, int]:
        totaux: dict[int, int] = defaultdict(int)
        for maintenance in self.maintenances:
            totaux[maintenance.id_machine] += 1
        return dict(totaux)

    def maintenances_par_type(self) -> dict[str, int]:
        totaux: dict[str, int] = defaultdict(int)
        for maintenance in self.maintenances:
            totaux[maintenance.type_intervention] += 1
        return dict(totaux)

    def stock_par_type(self) -> dict[str, int]:
        totaux: dict[str, int] = defaultdict(int)
        for article in self.stock:
            totaux[article.type_article] += article.quantite
        return dict(totaux)

    def stock_par_machine(self, id_machine: int) -> dict[int, int]:
        totaux: dict[int, int] = defaultdict(int)
        for liaison in self.stocker_dans:
            if liaison.id_machine == id_machine:
                totaux[liaison.id_stock] += liaison.quantite_reservee
        return dict(totaux)

    def machines_par_operateur(self) -> dict[int, list[int]]:
        index: dict[int, list[int]] = defaultdict(list)
        for machine in self.machines:
            index[machine.id_operateur].append(machine.id_machine)
        return dict(index)

    def commandes_par_produit(self) -> dict[int, int]:
        totaux: dict[int, int] = defaultdict(int)
        for composition in self.compositions:
            totaux[composition.id_produit] += composition.quantite
        return dict(totaux)

    def ecart_commande_production(self) -> dict[int, int]:
        commandes = self.commandes_par_produit()
        productions = self.production_par_produit()
        ids = set(commandes) | set(productions)
        return {id_produit: commandes.get(id_produit, 0) - productions.get(id_produit, 0) for id_produit in ids}

    def usure_moyenne_par_type_machine(self) -> dict[str, float]:
        totaux: dict[str, float] = defaultdict(float)
        comptes: dict[str, int] = defaultdict(int)
        for machine in self.machines:
            totaux[machine.type_machine] += machine.taux_usure
            comptes[machine.type_machine] += 1
        return {type_machine: totaux[type_machine] / comptes[type_machine] for type_machine in totaux}

    def coefficients_usure_journaliers(self, machine: Machine, reference_jours: float = 10.0) -> tuple[float, float]:
        nb_jours = self.nb_jours_machine(machine.id_machine)
        facteur = reference_jours / nb_jours
        return machine.alpha * facteur, machine.beta * facteur

    def resume_global(self) -> dict:
        return {
            "nb_machines": len(self.machines),
            "nb_productions": len(self.productions),
            "nb_maintenances": len(self.maintenances),
            "nb_realisations": len(self.realisations),
            "nb_compositions": len(self.compositions),
            "production_totale": sum(p.quantite_produit for p in self.productions),
            "commandes_totales": sum(c.quantite for c in self.compositions),
            "stock_total": sum(s.quantite for s in self.stock),
            "usure_moyenne": round(
                sum(m.taux_usure for m in self.machines) / len(self.machines), 4
            ) if self.machines else 0,
        }
