## Miten Playwright MCP -palvelimen käyttö sujui, ja löysikö agentti selaimella ongelmia?

Playwright MCP-palvelimen käyttöönotto onnistui. Palvelimen avulla agentti pystyi avaamaan sovelluksen selaimessa ja testaamaan käyttöliittymää eri pelimuodoissa. Se tarkisti myös pisteiden päivittymistä, tasapelejä, uuden pelin aloittamista ja sitä, että siirtonapit poistuvat käytöstä pelin päätyttyä.
Testauksessa löytyi myös virhe: kun pelaaja 1 voitti ottelun esimerkiksi tilanteessa 3–0 tai 3–1, käyttöliittymä ilmoitti virheellisesti pelaajan 2 voittaneen. Ongelma johtui JavaScriptin voittajan tarkistuksesta, jossa pelaajan 1 voitto tarkistettiin virheellisesti vähintään viiden pisteen perusteella. Korjasin ongelman vertaamalla pelaajien pisteitä toisiinsa.


## Ottiko agentti skillsin käyttöön ilman erillistä pyyntöä? Miten kuvauksen sanamuoto vaikutti siihen?

Tein käyttöliittymän testaamista varten oman ui-testaus-skillsin. Sen kuvauksessa kerroin, missä tilanteissa sitä pitäisi käyttää. Agentti suoritti selaintestauksen, joten vaikuttaa siltä, että se osasi tunnistaa tilanteen, jossa skillsistä oli hyötyä. Pelkkä selaintestauksen suorittaminen ei kuitenkaan yksin todista, että agentti todella latasi kyseisen skillsin.

Jos kuvaus on liian yleinen tai epätarkka, agentti ei välttämättä tunnista oikeaa käyttötilannetta. Siksi kuvauksessa kannattaa kertoa mahdollisimman selkeästi, millaisiin tehtäviin skilliä käytetään

## Milloin käyttäisit skillsiä, milloin prompt-tiedostoa ja milloin ohjetiedostoa?

Käyttäisin skilliä toistuvaan ja tiettyyn tehtävään, joka vaatii useita vaiheita, esimerkiksi käyttöliittymän testaamiseen. 
Käyttäisin prompt-tiedostoa silloin, kun haluan antaa agentille valmiin tehtäväohjeen, jota voin käyttää uudelleen
Käyttäisin ohjetiedostoa projektin yleisten käytäntöjen ja sääntöjen määrittelyyn. Sinne voisi kirjoittaa esimerkiksi projektin rakenteesta, koodityylistä, testien suorittamisesta ja käytettävistä teknologioista.
