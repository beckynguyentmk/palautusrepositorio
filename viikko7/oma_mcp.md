## Osasiko agentti käyttää oman palvelimesi työkaluja oikein?

Agentti osasi käyttää oman palvelimeni työkaluja oikein. Kun pyysin agenttia hakemaan tietyn joukkueen pelaajia, esimerkiksi VGK:n pelaajia, se osasi valita team_players-työkalun ja antoi oikeat tulokset. query_players-työkalu puolestaan mahdollisti pelaajien hakemisen erilaisten ehtojen avulla kyselykielen kautta.

## Miten docstringit vaikuttivat agentin toimintaan?

Kokeilin lisätä doctringiin ohjeen tulosten esittämisesti taulukossa, mutta se ei vaikuttanut vastauksen muotoiluun. Kokeilujen perusteella docstringit auttavat agenttia ymmärtämää työkalujen tarkoitusta ja valitsemaan sopivan työkalun, mutta niiden vaikutus ei ole ehdoton.

## Mitä riskejä liittyisi palvelimeen, joka voisi myös muuttaa dataa, tai joka hakisi dataa epäluotettavista lähteistä?

Jos palvelin voisi muuttaa dataa, se voisi muuttaa vahingossa väärän tiedon ja poistaa tärkeää dataa kun käyttäjän pyyntöä ymmärretään väärin. Epäluotettavista lähteistä haettu data aiheuttaa virheellistä ja vanhentunutta. Tällöin agentti voi antaa käyttäjälle väärää tietoa.
