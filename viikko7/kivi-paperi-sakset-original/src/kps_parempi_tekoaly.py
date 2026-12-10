from tekoaly_parannettu import TekoalyParannettu
from kivipaperisakset import KiviPaperiSakset


class KPSParempiTekoaly(KiviPaperiSakset):
    def __init__(self):
        self._tekoaly=TekoalyParannettu(10)

    def _toisen_siirto(self, ekan_siirto):
        tokan_siirto=self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {tokan_siirto}")
        self._tekoaly.aseta_siirto(ekan_siirto)
        return tokan_siirto
