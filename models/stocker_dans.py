class StockerDans:
    def __init__(
        self,
        id_liaison: int,
        id_machine: int,
        id_stock: int,
        quantite_reservee: int,
    ):
        self.id_liaison = id_liaison
        self.id_machine = id_machine
        self.id_stock = id_stock
        self.quantite_reservee = quantite_reservee

    @classmethod
    def from_dict(cls, data: dict) -> "StockerDans":
        return cls(
            id_liaison=int(data["id_liaison"]),
            id_machine=int(data["id_machine"]),
            id_stock=int(data["id_stock"]),
            quantite_reservee=int(data["quantite_reservee"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_liaison": self.id_liaison,
            "id_machine": self.id_machine,
            "id_stock": self.id_stock,
            "quantite_reservee": self.quantite_reservee,
        }

    def __str__(self) -> str:
        return (
            f"StockerDans({self.id_liaison}, machine={self.id_machine}, "
            f"stock={self.id_stock}, qte={self.quantite_reservee})"
        )
