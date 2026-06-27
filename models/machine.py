from algorithms.Rungekutta import RungeKutta


class Machine:
    def __init__(
        self,
        id_machine: int,
        nom_machine: str,
        type_machine: str,
        capacite_production: float,
        taux_usure: float,
        alpha: float,
        beta: float,
        id_operateur: int,
    ):
        self.id_machine = id_machine
        self.nom_machine = nom_machine
        self.type_machine = type_machine
        self.capacite_production = capacite_production
        self.taux_usure = taux_usure
        self.alpha = alpha
        self.beta = beta
        self.id_operateur = id_operateur

    @classmethod
    def from_dict(cls, data: dict) -> "Machine":
        return cls(
            id_machine=int(data["id_machine"]),
            nom_machine=str(data["nom_machine"]),
            type_machine=str(data["type_machine"]),
            capacite_production=float(data["capacite_production"]),
            taux_usure=float(data["taux_usure"]),
            alpha=float(data["alpha"]),
            beta=float(data["beta"]),
            id_operateur=int(data["id_operateur"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_machine": self.id_machine,
            "nom_machine": self.nom_machine,
            "type_machine": self.type_machine,
            "capacite_production": self.capacite_production,
            "taux_usure": self.taux_usure,
            "alpha": self.alpha,
            "beta": self.beta,
            "id_operateur": self.id_operateur,
        }

    def simuler_usure(self, temps_final: float, pas: float = 0.5, cadence: float | None = None) -> float:
        cadence_actuelle = cadence if cadence is not None else self.capacite_production
        simulateur = RungeKutta(0, temps_final, pas, self.alpha, self.beta)
        return simulateur.calculer_usure(self.taux_usure, cadence_actuelle)

    def __str__(self) -> str:
        return (
            f"Machine({self.id_machine}, {self.nom_machine}, "
            f"usure={self.taux_usure:.2f})"
        )
