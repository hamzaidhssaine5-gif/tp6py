from dataclasses import dataclass, asdict, field
import json

@dataclass(frozen=True, slots=True, order=True)
class Film:
    titre: str = field(compare=False)
    realisateur: str = field(compare=False)
    annee: int = field(compare=False)
    note: float = field(compare=True)

    def __post_init__(self):
        if not (0.0 <= float(self.note) <= 10.0):
            raise ValueError("La note doit être comprise entre 0 et 10.")

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self) -> bool:
        return self.annee < 2000

    @classmethod
    def from_json(cls, data: str) -> "Film":
        d = json.loads(data)
        return cls(**d)


def films_to_json(films: list["Film"]) -> str:
    return json.dumps([asdict(f) for f in films], ensure_ascii=False)


def films_from_json(data: str) -> list["Film"]:
    raw = json.loads(data)
    return [Film(**item) for item in raw]


if __name__ == "__main__":
    f = Film("Inception", "Christopher Nolan", 2010, 8.8)
    print(f.to_json())
    print(f.est_classique())

    favoris = [
        Film("The Matrix", "Wachowski", 1999, 9.0),
        Film("The Dark Knight", "Christopher Nolan", 2008, 9.1),
    ]
    js = films_to_json(favoris)
    print(js)
    print(films_from_json(js))
