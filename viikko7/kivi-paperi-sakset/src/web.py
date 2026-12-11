import json
import secrets
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from pelifactory import luo_peli
from tuomari import Tuomari


STATIC_DIR = Path(__file__).parent / "static"
pelit = {}
pelit_lukko = threading.Lock()
PELITYYPIT = {"a", "b", "c"}
SIIROT = {"k", "p", "s"}
PELIAIKAKATKAISU_SEKUNTIA = 60 * 60


def siivoa_pelit(nyt=None):
    if nyt is None:
        nyt = time.monotonic()

    vanhentuneet = [
        pelitunnus
        for pelitunnus, tila in pelit.items()
        if nyt - tila["viimeisin_toiminta"] >= PELIAIKAKATKAISU_SEKUNTIA
    ]
    for pelitunnus in vanhentuneet:
        pelit.pop(pelitunnus, None)


def pelaa_kierros(pelityyppi, peli, tuomari, ekan_siirto, tokan_siirto=None):
    if pelityyppi == "a":
        return peli.pelaa_kierros(ekan_siirto, tokan_siirto, tuomari)

    return peli.pelaa_kierros(ekan_siirto, tuomari=tuomari)


def pelitila(pelitunnus):
    peli = pelit[pelitunnus]
    tuomari = peli["tuomari"]
    return {
        "pelitunnus": pelitunnus,
        "pelityyppi": peli["pelityyppi"],
        "odottaa_toka_siirtoa": peli["odottaa_toka_siirtoa"],
        "pisteet": {
            "pelaaja1": tuomari.ekan_pisteet,
            "pelaaja2": tuomari.tokan_pisteet,
            "tasapelit": tuomari.tasapelit,
        },
        "peli_paattynyt": tuomari.peli_paattynyt,
        "viimeisin": peli["viimeisin"],
    }


class WebKyselykasittelija(BaseHTTPRequestHandler):
    def _vastaa(self, status, data, content_type="application/json"):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _lue_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length == 0:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_GET(self):
        polku = urlparse(self.path).path
        if polku == "/":
            polku = "/index.html"

        tiedosto = (STATIC_DIR / polku.lstrip("/")).resolve()
        if STATIC_DIR.resolve() not in tiedosto.parents or not tiedosto.is_file():
            self._vastaa(404, {"virhe": "Sivua ei löytynyt"})
            return

        content_type = "text/html"
        if tiedosto.suffix == ".css":
            content_type = "text/css"
        elif tiedosto.suffix == ".js":
            content_type = "text/javascript"

        body = tiedosto.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        polku = urlparse(self.path).path

        if polku == "/api/peli":
            data = self._lue_json()
            pelityyppi = data.get("pelityyppi")
            vanha_pelitunnus = data.get("pelitunnus")
            if pelityyppi not in PELITYYPIT:
                self._vastaa(400, {"virhe": "Tuntematon pelityyppi"})
                return

            peli = luo_peli(pelityyppi)
            pelitunnus = secrets.token_urlsafe(16)
            with pelit_lukko:
                siivoa_pelit()
                if vanha_pelitunnus:
                    pelit.pop(vanha_pelitunnus, None)
                pelit[pelitunnus] = {
                    "pelityyppi": pelityyppi,
                    "peli": peli,
                    "tuomari": Tuomari(),
                    "odottaa_toka_siirtoa": False,
                    "eka_siirto": None,
                    "viimeisin": None,
                    "viimeisin_toiminta": time.monotonic(),
                }

            self._vastaa(200, pelitila(pelitunnus))
            return

        if polku == "/api/kierros":
            data = self._lue_json()
            pelitunnus = data.get("pelitunnus")
            siirto = data.get("siirto")

            if siirto not in SIIROT:
                self._vastaa(400, {"virhe": "Siirto on oltava k, p tai s"})
                return

            with pelit_lukko:
                siivoa_pelit()
                if pelitunnus not in pelit:
                    self._vastaa(404, {"virhe": "Peliä ei löytynyt"})
                    return

                tila = pelit[pelitunnus]
                tila["viimeisin_toiminta"] = time.monotonic()

                if tila["tuomari"].peli_paattynyt:
                    self._vastaa(409, {"virhe": "Peli on päättynyt"})
                    return

                if tila["pelityyppi"] == "a":
                    if not tila["odottaa_toka_siirtoa"]:
                        tila["eka_siirto"] = siirto
                        tila["odottaa_toka_siirtoa"] = True
                        self._vastaa(200, pelitila(pelitunnus))
                        return

                    tuomari = pelaa_kierros(
                        "a",
                        tila["peli"],
                        tila["tuomari"],
                        tila["eka_siirto"],
                        siirto,
                    )
                    if tuomari is not None:
                        tila["viimeisin"] = {
                            "pelaaja1": tila["eka_siirto"],
                            "pelaaja2": siirto,
                        }
                    tila["eka_siirto"] = None
                    tila["odottaa_toka_siirtoa"] = False
                else:
                    tuomari = pelaa_kierros(
                        tila["pelityyppi"],
                        tila["peli"],
                        tila["tuomari"],
                        siirto,
                    )
                    if tuomari is not None:
                        toinen = getattr(tila["peli"], "_viimeisin_siirto", None)

                    tila["viimeisin"] = {
                        "pelaaja1": siirto,
                        "pelaaja2": toinen,
                    }

            self._vastaa(200, pelitila(pelitunnus))


def main():
    palvelin = ThreadingHTTPServer(("127.0.0.1", 8000), WebKyselykasittelija)
    print("Avaa selain osoitteessa http://127.0.0.1:8000")
    palvelin.serve_forever()


if __name__ == "__main__":
    main()
