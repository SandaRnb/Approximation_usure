class Operateur:
    def __init__(self, id_operateur: int, nom: str, poste: str):
        self.id_operateur = id_operateur
        self.nom = nom
        self.poste = poste

    @classmethod
    def from_dict(cls, data: dict) -> "Operateur":
        return cls(
            id_operateur=int(data["id_operateur"]),
            nom=str(data["nom"]),
            poste=str(data["poste"]),
        )

    def to_dict(self) -> dict:
        return {
            "id_operateur": self.id_operateur,
            "nom": self.nom,
            "poste": self.poste,
        }

    def __str__(self) -> str:
        return f"Operateur({self.id_operateur}, {self.nom}, {self.poste})"
