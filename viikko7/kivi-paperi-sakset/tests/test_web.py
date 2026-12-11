import json
import sys
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path


SRC = Path(__file__).parents[1] / "src"
sys.path.insert(0, str(SRC))

import web


class WebApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), web.WebKyselykasittelija)
        cls.server_thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.server_thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.server_thread.join()

    def setUp(self):
        with web.pelit_lukko:
            web.pelit.clear()

    def post(self, path, data):
        request = urllib.request.Request(
            f"{self.base_url}{path}",
            data=json.dumps(data).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request) as response:
                return response.status, json.loads(response.read())
        except urllib.error.HTTPError as error:
            body = error.read()
            error.close()
            return error.code, json.loads(body)

    def aloita_peli(self, pelityyppi):
        status, tila = self.post("/api/peli", {"pelityyppi": pelityyppi})
        self.assertEqual(status, 200)
        return tila["pelitunnus"]

    def test_old_game_is_removed_when_new_game_is_started(self):
        vanha_pelitunnus = self.aloita_peli("b")

        status, tila = self.post(
            "/api/peli",
            {"pelityyppi": "a", "pelitunnus": vanha_pelitunnus},
        )

        self.assertEqual(status, 200)
        self.assertNotIn(vanha_pelitunnus, web.pelit)
        self.assertIn(tila["pelitunnus"], web.pelit)

    def test_expired_game_is_removed_when_games_are_cleaned_up(self):
        pelitunnus = self.aloita_peli("b")
        web.pelit[pelitunnus]["viimeisin_toiminta"] = (
            web.time.monotonic() - web.PELIAIKAKATKAISU_SEKUNTIA
        )

        status, tila = self.post("/api/peli", {"pelityyppi": "a"})

        self.assertEqual(status, 200)
        self.assertNotIn(pelitunnus, web.pelit)
        self.assertIn(tila["pelitunnus"], web.pelit)

    def test_ai_reaching_three_wins_with_two_win_lead_ends_match_and_rejects_more_moves(self):
        pelitunnus = self.aloita_peli("b")
        peli = web.pelit[pelitunnus]
        peli["tuomari"].tokan_pisteet = 2
        peli["peli"]._toisen_siirto = lambda ekan_siirto: "p"

        status, tila = self.post(
            "/api/kierros", {"pelitunnus": pelitunnus, "siirto": "k"}
        )

        self.assertEqual(status, 200)
        self.assertTrue(tila["peli_paattynyt"])
        self.assertEqual(tila["pisteet"]["pelaaja2"], 3)

        status, virhe = self.post(
            "/api/kierros", {"pelitunnus": pelitunnus, "siirto": "s"}
        )

        self.assertEqual(status, 409)
        self.assertEqual(virhe["virhe"], "Peli on päättynyt")
        self.assertEqual(peli["tuomari"].tokan_pisteet, 3)


if __name__ == "__main__":
    unittest.main()
