class Produit:
    def __init__(self, id_produit: int, nom_produit: str, type_produit: str):
        self.id_produit = id_produit
        self.nom_produit = nom_produit
        self.type_produit = type_produit

    @classmethod
    def from_dict(cls, data: dict) -> "Produit":
        return cls(
            id_produit=int(data["id_produit"]),
            nom_produit=str(data["nom_produit"]),
            type_produit=str(data["type_produit"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_produit": self.id_produit,
            "nom_produit": self.nom_produit,
            "type_produit": self.type_produit,
        }

    def __str__(self) -> str:
        return f"Produit({self.id_produit}, {self.nom_produit})"
