import unittest
from film import Film, films_to_json, films_from_json

class TestFilm(unittest.TestCase):
    def test_creation_valide(self):
        film = Film("Inception", "Christopher Nolan", 2010, 8.8)
        self.assertEqual(film.titre, "Inception")
        self.assertEqual(film.realisateur, "Christopher Nolan")
        self.assertEqual(film.annee, 2010)
        self.assertAlmostEqual(film.note, 8.8)

    def test_note_negative(self):
        with self.assertRaises(ValueError):
            Film("X", "Y", 2000, -1)

    def test_note_trop_haute(self):
        with self.assertRaises(ValueError):
            Film("X", "Y", 2000, 11)

    def test_est_classique_true(self):
        film = Film("A", "B", 1999, 5)
        self.assertTrue(film.est_classique())

    def test_est_classique_false(self):
        film = Film("A", "B", 2005, 5)
        self.assertFalse(film.est_classique())

    def test_json(self):
        film = Film("Inception", "Christopher Nolan", 2010, 8.8)
        js = film.to_json()
        film2 = Film.from_json(js)
        self.assertEqual(film, film2)

    def test_comparaison(self):
        f1 = Film("A", "R", 2000, 5)
        f2 = Film("B", "R", 2000, 7)
        f3 = Film("C", "R", 2000, 3)
        self.assertEqual(sorted([f1, f2, f3]), [f3, f1, f2])

    def test_serialisation_liste(self):
        films = [Film("A", "R", 2000, 5), Film("B", "R", 2001, 7)]
        js = films_to_json(films)
        films2 = films_from_json(js)
        self.assertEqual(films, films2)


if __name__ == "__main__":
    unittest.main()
