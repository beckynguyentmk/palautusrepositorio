---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
---
1. Sovelluksen käynnistäminen

- Käynnistä sovellus komennolla 'uv run python3 src/web.py'
- Avaa selain osoitteessa http://127.0.0.1:8000
- Varmista, että sovellus käynnistyy ja sivu latautuu onnistuneesti.

2. Testaus Playwrightilla
- Käytä selaimen ohjaamiseen Playwright MCP:tä.
- Käy läpi sovelluksen sivut ja niiden keskeiset toiminnot.
- Suorita testit oikeasti selaimessa.
- Älä muuta projektin tiedostoja testauksen aikana.

3. Testettavat pelimoodit
Testaa kaikki kolme pelimuotoa:
- Pelaaja vastaan tietokone.
- Pelaaja vastaan parempi tekoäly.
- Pelaaja vastaan pelaaja.

4. Testettavat tilanteet
Tarkista seuraavat asiat:
- Pelimuodon valitseminen ja pelin käynnistäminen.
- Pelaajan siirron tekeminen.
- Tietokoneen tai toisen pelaajan siirron toiminta.
- Pisteiden päivittyminen oikein.
- Kierroksen tuloksen näyttäminen.
- Ottelun päättyminen oikeaan aikaan.
- Oikean voittajan ilmoittaminen.

Pelin päättymisehto
Peli päättyy, kun pelaajalla on vähintään 3 pistettä ja vähintään 2 pisteen johto vastustajaan nähden.
Tarkista, että:
- Peli päättyy, kun molemmat ehdot täyttyvät.
- Peli jatkuu, jos kahden pisteen johtoa ei vielä ole.
- Siirtoja ei voi tehdä pelin päättymisen jälkeen.

5. Testitulosten raportointi
Merkitse jokaisen testin lopputulokseksi:
- Onnistui
- Epäonnistui
- Jos löydät virheen, kerro missä pelimuodossa se esiintyi ja mitkä toimenpiteet johtivat virheeseen.