class Stock:
    def __init__(
        self,
        id_stock: int,
        nom_article: str,
        type_article: str,
        quantite: int,
    ):
        self.id_stock = id_stock
        self.nom_article = nom_article
        self.type_article = type_article
        self.quantite = quantite

    @classmethod
    def from_dict(cls, data: dict) -> "Stock":
        return cls(
            id_stock=int(data["id_stock"]),
            nom_article=str(data["nom_article"]),
            type_article=str(data["type_article"]),
            quantite=int(data["quantite"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_stock": self.id_stock,
            "nom_article": self.nom_article,
            "type_article": self.type_article,
            "quantite": self.quantite,
        }

    def est_disponible(self, quantite_demandee: int) -> bool:
        return self.quantite >= quantite_demandee

    def retirer(self, quantite: int) -> None:
        if quantite > self.quantite:
            raise ValueError(f"Stock insuffisant pour {self.nom_article}")
        self.quantite -= quantite

    def __str__(self) -> str:
        return f"Stock({self.id_stock}, {self.nom_article}, qte={self.quantite})"
