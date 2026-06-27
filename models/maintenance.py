class Maintenance:
    def __init__(
        self,
        id_maintenance: int,
        id_machine: int,
        date: str,
        type_intervention: str,
    ):
        self.id_maintenance = id_maintenance
        self.id_machine = id_machine
        self.date = date
        self.type_intervention = type_intervention

    @classmethod
    def from_dict(cls, data: dict) -> "Maintenance":
        return cls(
            id_maintenance=int(data["id_maintenance"]),
            id_machine=int(data["id_machine"]),
            date=str(data["date"]),
            type_intervention=str(data["type_intervention"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_maintenance": self.id_maintenance,
            "id_machine": self.id_machine,
            "date": self.date,
            "type_intervention": self.type_intervention,
        }

    def __str__(self) -> str:
        return (
            f"Maintenance({self.id_maintenance}, machine={self.id_machine}, "
            f"{self.type_intervention})"
        )
