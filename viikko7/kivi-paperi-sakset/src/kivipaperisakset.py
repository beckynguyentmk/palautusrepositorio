from abc import ABC, abstractmethod
from tuomari import Tuomari

class KiviPaperiSakset(ABC):
    def pelaa(self):
        tuomari=Tuomari()

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            self.pelaa_kierros(ekan_siirto, tokan_siirto, tuomari)
            print(tuomari)

            if tuomari.peli_paattynyt:
                break

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print('Kiitos!')
        print(tuomari)

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None, tuomari=None):
        if not self._onko_ok_siirto(ekan_siirto):
            return None

        if tokan_siirto is None:
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        if not self._onko_ok_siirto(tokan_siirto):
            return None

        if tuomari is None:
            tuomari = Tuomari()

        tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        self._viimeisin_siirto = tokan_siirto
        return tuomari

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def _toisen_siirto(self, ekan_siirto):
        pass

