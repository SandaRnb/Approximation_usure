class Production:
    def __init__(
        self,
        id_production: int,
        id_produit: int,
        date: str,
        quantite_produit: int,
    ):
        self.id_production = id_production
        self.id_produit = id_produit
        self.date = date
        self.quantite_produit = quantite_produit

    @classmethod
    def from_dict(cls, data: dict) -> "Production":
        return cls(
            id_production=int(data["id_production"]),
            id_produit=int(data["id_produit"]),
            date=str(data["date"]),
            quantite_produit=int(data["quantite_produit"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_production": self.id_production,
            "id_produit": self.id_produit,
            "date": self.date,
            "quantite_produit": self.quantite_produit,
        }

    def __str__(self) -> str:
        return (
            f"Production({self.id_production}, produit={self.id_produit}, "
            f"qte={self.quantite_produit})"
        )
