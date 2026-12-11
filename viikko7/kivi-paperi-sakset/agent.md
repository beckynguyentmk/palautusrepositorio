## Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuit siitä?

Agentti päätyi toimivaan ratkaisuun. Varmistin toimivuuden suorittamalla testit ja kokeilemalla sovelluksen toimintaa selaimessa.

## Kuinka paljon jouduit ohjaamaan agenttia matkan varrella?

Agentti suoriutui suurimmasta osasta tehtävää itsenäisesti. Jouduin kuitenkin tarkentamaan joitakin ohjeita ja tarkistamaan, että toteutus vastasi tehtävän vaatimuksia.

## Kuinka hyviä agentin tekemät testit olivat?

Testit kattoivat hyvin erilaisia poikkeustilanteita ja auttoivat varmistamaan, että sovellus toimii odotetusti myös virhetilanteissa.

## Onko agentin tekemä koodi ymmärrettävää, ja miten agentti muutti edellisessä tehtävässä tekemääsi koodia?

Koodi oli pääosin ymmärrettävää ja noudatti projektin olemassa olevaa rakennetta. Agentti hyödynsi aiempaa toteutusta ja teki siihen tarvittavat muutokset sen sijaan, että olisi kirjoittanut kaiken uudelleen.

## Oliko itse tehtävän muutoksen tekeminen helppoa?

Tehtävän tekeminen oli melko helppoa agentin avulla. Oma työni painottui ohjeiden antamiseen, toteutuksen tarkistamiseen ja mahdollisten ongelmien korjaamiseen.

## Noudattiko agentti prompt-tiedoston ohjeita? Miten varmistit sen, ja pitikö prompt-tiedostoa muuttaa?

Agentti noudatti prompt-tiedoston keskeisiä ohjeita. Varmistin tämän tarkistamalla, että se tutki koko projektin, ei muuttanut tiedostoja katselmoinnin aikana ja raportoi löydökset tiedosto- ja rivinumeroineen. Prompt-tiedostoa ei tarvinnut muuttaa merkittävästi.

## Mitä katselmointi löysi, ja olivatko löydökset aiheellisia?

Korjattu:

src/web.py poistaa tunnin käyttämättöminä olleet pelit sekä vanhan pelin uutta peliä aloitettaessa.
src/static/app.js välittää vanhan pelitunnuksen uuden pelin alkuun.
tests/test_web.py sisältää testit vanhojen ja vanhentuneiden pelien poistamiselle.

Katselmointi löysi esimerkiksi sen, että vanhoja pelejä ei poisteta pelit-sanakirjasta. Tämä voi aiheuttaa tarpeetonta muistinkäytön kasvua, jos sovellusta käytetään pitkään. Löydös oli aiheellinen, mutta sen vakavuus on melko pieni tässä projektissa.

## Mitä uutta opit?

Opin, että tekoälyagentti voi auttaa sekä ohjelmoinnissa että koodin katselmoinnissa. Opin myös, että agentin tuottama koodi ja sen tekemät löydökset pitää aina tarkistaa itse. Lisäksi ymmärsin paremmin prompt-tiedoston merkityksen agentin toiminnan ohjaamisessa.