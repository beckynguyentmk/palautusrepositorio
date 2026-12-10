import sys
import unittest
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


if __name__ == "__main__":
    unittest.main()
