class Realiser:
    def __init__(self, id_realisation: int, id_production: int, id_machine: int):
        self.id_realisation = id_realisation
        self.id_production = id_production
        self.id_machine = id_machine

    @classmethod
    def from_dict(cls, data: dict) -> "Realiser":
        return cls(
            id_realisation=int(data["id_realisation"]),
            id_production=int(data["id_production"]),
            id_machine=int(data["id_machine"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_realisation": self.id_realisation,
            "id_production": self.id_production,
            "id_machine": self.id_machine,
        }

    def __str__(self) -> str:
        return (
            f"Realiser({self.id_realisation}, production={self.id_production}, "
            f"machine={self.id_machine})"
        )
