class Commande:
    def __init__(self, id_commande: int, date: str):
        self.id_commande = id_commande
        self.date = date

    @classmethod
    def from_dict(cls, data: dict) -> "Commande":
        return cls(
            id_commande=int(data["id_commande"]),
            date=str(data["date"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_commande": self.id_commande,
            "date": self.date,
        }

    def __str__(self) -> str:
        return f"Commande({self.id_commande}, date={self.date})"
