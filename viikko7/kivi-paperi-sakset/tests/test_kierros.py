import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path


SRC = Path(__file__).parents[1] / "src"
sys.path.insert(0, str(SRC))

from kivipaperisakset import KiviPaperiSakset
from pelifactory import luo_peli
from tuomari import Tuomari


class KierrosTest(unittest.TestCase):
    def test_human_round_updates_existing_scorer(self):
        peli = luo_peli("a")
        tuomari = Tuomari()

        tulos = peli.pelaa_kierros("k", "s", tuomari)

        self.assertIs(tulos, tuomari)
        self.assertEqual(tuomari.ekan_pisteet, 1)
        self.assertEqual(tuomari.tokan_pisteet, 0)

    def test_simple_ai_round_uses_ai_move(self):
        peli = luo_peli("b")
        tuomari = Tuomari()

        peli.pelaa_kierros("k", tuomari=tuomari)

        self.assertIn(peli._viimeisin_siirto, {"k", "p", "s"})
        self.assertEqual(
            tuomari.ekan_pisteet + tuomari.tokan_pisteet + tuomari.tasapelit,
            1,
        )

    def test_improved_ai_round_updates_memory(self):
        peli = luo_peli("c")
        tuomari = Tuomari()

        peli.pelaa_kierros("p", tuomari=tuomari)

        self.assertIn(peli._viimeisin_siirto, {"k", "p", "s"})
        self.assertEqual(
            tuomari.ekan_pisteet + tuomari.tokan_pisteet + tuomari.tasapelit,
            1,
        )

    def test_invalid_move_is_not_scored(self):
        peli = luo_peli("a")
        tuomari = Tuomari()

        tulos = peli.pelaa_kierros("x", "k", tuomari)

        self.assertIsNone(tulos)
        self.assertEqual(tuomari.ekan_pisteet, 0)
        self.assertEqual(tuomari.tokan_pisteet, 0)
        self.assertEqual(tuomari.tasapelit, 0)


class DeterministinenPeli(KiviPaperiSakset):
    def __init__(self, siirrot, toisen_siirto):
        self.siirrot = iter(siirrot)
        self.siirtojen_maara = 0
        self.toisen_siirto = toisen_siirto

    def _ensimmaisen_siirto(self):
        self.siirtojen_maara += 1
        return next(self.siirrot)

    def _toisen_siirto(self, ekan_siirto):
        return self.toisen_siirto


class OttelunPaattyminenTest(unittest.TestCase):
    def test_match_ends_when_either_player_reaches_three_wins_and_leads_by_two(self):
        cases = (
            (["k"] * 3, "s", "Pelitilanne: 3 - 0"),
            (["s"] * 3, "k", "Pelitilanne: 0 - 3"),
        )

        for siirrot, toisen_siirto, lopputulos in cases:
            with self.subTest(lopputulos=lopputulos):
                peli = DeterministinenPeli(siirrot, toisen_siirto)
                tuloste = StringIO()

                with redirect_stdout(tuloste):
                    peli.pelaa()

                self.assertEqual(peli.siirtojen_maara, 3)
                self.assertIn(lopputulos, tuloste.getvalue())

    def test_match_does_not_end_without_three_wins_or_two_win_lead(self):
        cases = (
            (2, 0),
            (3, 2),
            (2, 3),
            (3, 3),
        )

        for ekan_pisteet, tokan_pisteet in cases:
            with self.subTest(ekan_pisteet=ekan_pisteet, tokan_pisteet=tokan_pisteet):
                tuomari = Tuomari()
                tuomari.ekan_pisteet = ekan_pisteet
                tuomari.tokan_pisteet = tokan_pisteet

                self.assertFalse(tuomari.peli_paattynyt)

    def test_match_ends_when_both_thresholds_are_reached(self):
        for ekan_pisteet, tokan_pisteet in (
            (3, 0),
            (0, 3),
            (3, 1),
            (1, 3),
            (4, 2),
            (2, 4),
        ):
            with self.subTest(ekan_pisteet=ekan_pisteet, tokan_pisteet=tokan_pisteet):
                tuomari = Tuomari()
                tuomari.ekan_pisteet = ekan_pisteet
                tuomari.tokan_pisteet = tokan_pisteet

                self.assertTrue(tuomari.peli_paattynyt)


if __name__ == "__main__":
    unittest.main()
