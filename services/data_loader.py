from pathlib import Path

import pandas as pd

from models import (
    Machine,
    Production,
    Maintenance,
    Stock,
    Operateur,
    Produit,
    Commande,
    Realiser,
    StockerDans,
    Composer,
)


class DataLoader:
    def __init__(self, data_dir: str | Path = "data"):
        self.data_dir = Path(data_dir)

    def _read_csv(self, filename: str) -> pd.DataFrame:
        return pd.read_csv(self.data_dir / filename)

    def load_machines(self) -> list[Machine]:
        return [Machine.from_dict(row) for row in self._read_csv("machines.csv").to_dict("records")]

    def load_stock(self) -> list[Stock]:
        return [Stock.from_dict(row) for row in self._read_csv("stock.csv").to_dict("records")]

    def load_produits(self) -> list[Produit]:
        return [Produit.from_dict(row) for row in self._read_csv("produits.csv").to_dict("records")]

    def load_operateurs(self) -> list[Operateur]:
        return [Operateur.from_dict(row) for row in self._read_csv("operateurs.csv").to_dict("records")]

    def load_productions(self) -> list[Production]:
        return [Production.from_dict(row) for row in self._read_csv("production.csv").to_dict("records")]

    def load_maintenances(self) -> list[Maintenance]:
        return [Maintenance.from_dict(row) for row in self._read_csv("maintenance.csv").to_dict("records")]

    def load_commandes(self) -> list[Commande]:
        return [Commande.from_dict(row) for row in self._read_csv("commandes.csv").to_dict("records")]

    def load_realisations(self) -> list[Realiser]:
        return [Realiser.from_dict(row) for row in self._read_csv("realiser.csv").to_dict("records")]

    def load_stocker_dans(self) -> list[StockerDans]:
        return [StockerDans.from_dict(row) for row in self._read_csv("stocker_dans.csv").to_dict("records")]

    def load_compositions(self) -> list[Composer]:
        return [Composer.from_dict(row) for row in self._read_csv("composer.csv").to_dict("records")]

    def load_all(self) -> dict:
        return {
            "machines": self.load_machines(),
            "stock": self.load_stock(),
            "produits": self.load_produits(),
            "operateurs": self.load_operateurs(),
            "productions": self.load_productions(),
            "maintenances": self.load_maintenances(),
            "commandes": self.load_commandes(),
            "realisations": self.load_realisations(),
            "stocker_dans": self.load_stocker_dans(),
            "compositions": self.load_compositions(),
        }

    def get_machine_by_id(self, id_machine: int) -> Machine | None:
        for machine in self.load_machines():
            if machine.id_machine == id_machine:
                return machine
        return None
