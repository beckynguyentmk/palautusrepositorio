class Summa:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka=sovelluslogiikka
        self._lue_syote=lue_syote
        self._edellinen_arvo=0

    def suorita(self):
        self._edellinen_arvo=self._sovelluslogiikka.arvo()
        arvo=0
        try:
            arvo=int(self._lue_syote())
        except Exception:
            pass
        return self._sovelluslogiikka.plus(arvo)

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)

class Erotus:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka=sovelluslogiikka
        self._lue_syote=lue_syote
        self._edellinen_arvo=0

    def suorita(self):
        self._edellinen_arvo=self._sovelluslogiikka.arvo()
        arvo=0
        try:
            arvo=int(self._lue_syote())
        except Exception:
            pass
        return self._sovelluslogiikka.miinus(arvo)

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)

class Nollaus:
    def __init__(self,sovelluslogiikka):
        self._sovelluslogiikka=sovelluslogiikka
        self._edellinen_arvo=0

    def suorita(self):
        self._edellinen_arvo=self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.nollaa()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)


class Kumoa:
    def __init__(self, edellinen_komento):
        self._edellinen_komento=edellinen_komento

    def suorita(self):
        self._edellinen_komento.kumoa()
    