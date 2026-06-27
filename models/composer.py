class Composer:
    def __init__(self, id_ligne: int, id_commande: int, id_produit: int, quantite: int):
        self.id_ligne = id_ligne
        self.id_commande = id_commande
        self.id_produit = id_produit
        self.quantite = quantite

    @classmethod
    def from_dict(cls, data: dict) -> "Composer":
        return cls(
            id_ligne=int(data["id_ligne"]),
            id_commande=int(data["id_commande"]),
            id_produit=int(data["id_produit"]),
            quantite=int(data["quantite"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_ligne": self.id_ligne,
            "id_commande": self.id_commande,
            "id_produit": self.id_produit,
            "quantite": self.quantite,
        }

    def __str__(self) -> str:
        return (
            f"Composer({self.id_ligne}, commande={self.id_commande}, "
            f"produit={self.id_produit}, qte={self.quantite})"
        )
