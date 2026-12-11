---
description: 'Katselmoi koodi kurssin periaatteiden mukaan'
agent: 'ask'
---
## Työskentelytapa

- katselmointi kohdistuu koko projektiin, eikä sitä saa rajata git diffiin eli viimeisimpiin muutoksiin
- agentti muodostaa ensin luettelon projektin kaikista lähdekoodi- ja testitiedostoista ja käy jokaisen läpi
- agentti tekee katselmoinnin itse, eikä delegoi sitä aliagentille
- agentti ei muuta tiedostoja katselmoinnin aikana
- jokainen näkökulma käsitellään omassa osiossaan, ja jos jostain näkökulmasta ei löydy huomautettavaa, se kerrotaan perusteluineen
- jokaisesta löydöksestä kerrotaan tiedosto ja rivit sekä korjausehdotus
- raportin lopussa luetellaan kaikki läpikäydyt tiedostot


Katselmoi projektin koodi ja raportoi löydökset listana:

### 1. Suunnitteluperiaatteet

- toisteinen koodi ja DRY-periaatteen rikkomukset
- Onko luokilla ja funktioilla selkeät vastuut (koheesio)?
- Ovatko riippuvuudet tarpeellisia ja minimoituja?
- Onko koodi tarpeettoman monimutkaista?
- Onko rajapintoja ja abstraktioita käytetty järkevästi?

### 2. Testien kattavuus ja laatu

- Onko kaikille keskeisille toiminnallisuuksille testit?
- Testataanko myös virhetilanteita ja poikkeustapauksia?
- Onko testeissä tarpeetonta toisteisuutta?
- Onko testikattavuudessa merkittäviä puutteita?
- Testaavatko testit oikeasti sovelluksen toiminnallisuutta eivätkä vain mock-olioita?

### 3. Tietoturva

- Käynnistetäänkö sovellus debug=True-asetuksella?
- Validoidaanko ja puhdistetaanko käyttäjän syötteet?
- Onko koodissa kovakoodattuja salaisuuksia?

## Raportin muoto

Jaa raportti kolmeen erilliseen osioon:

1. Suunnitteluperiaatteet
2. Testien kattavuus ja laatu
3. Tietoturva
