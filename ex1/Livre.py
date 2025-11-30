from dataclasses import dataclass, asdict, field
import json

@dataclass(frozen=True, slots=True, order=True)
class Livre:
    titre: str = field(compare=False)
    auteur: str = field(compare=False)
    annee: int = field(compare=False)
    prix: float = field(compare=True)

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> "Livre":
        return Livre(
            titre=self.titre,
            auteur=self.auteur,
            annee=self.annee,
            prix=prix_reduit,
        )

    @staticmethod
    def from_json(data: str) -> "Livre":
        d = json.loads(data)
        return Livre(**d)


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    livre_promo = livre.promo(5.90)
    print(livre_promo.to_json())

    json_str = livre.to_json()
    livre_charge = Livre.from_json(json_str)
    print(livre_charge)

    livres = [
        Livre("Livre A", "Auteur A", 2000, 15.0),
        Livre("Livre B", "Auteur B", 2010, 9.0),
        Livre("Livre C", "Auteur C", 1990, 20.0),
    ]
    print(sorted(livres))
