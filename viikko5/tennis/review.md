# Mitä huomioita Copilot teki koodistasi

Copilot huomasi mahdollisen ongelman import-osassa:

from player import Player

Se selitti, että tämä import voisi toimia, kun tiedostoa ajetaan suoraan, mutta epäonnistua, kun koodia tuodaan src-paketin kautta. Se ehdotti käyttämään pakettiin sopivaa import-tapaa.

# Olivatko ehdotetut muutokset hyviä

Mielestäni huomio oli hyvä, koska en ollut ajatellut, miten import toimii eri tilanteissa. Kokeilin vaihtaa importin suhteelliseksi importiksi (from player import Player), mutta sen jälkeen testi ei mennyt läpi. Päätin siis jättää koodin ennalleen.

# Kuinka hyödylliseksi koit Copilotin tekemän katselmoinnin

Koin katselmoinnin hyödylliseksi, koska Copilot huomasi mahdollisen ongelman, jota en ollut itse huomannut refaktoroinnin aikana. Se myös selitti, miksi ongelma voi tapahtua, eikä ainoastaan ehdottanut muutosta.


# Huomasiko Copilot jotain, minkä olisit itse jättänyt huomaamatta? Entä jäikö siltä jotain oleellista huomaamatta?

Copilot huomasi import-ongelman, jota en olisi todennäköisesti itse huomannut ilman erilaista testausympäristöä. Sen kommentti sai minut miettimään myös sitä, miten muut ohjelmat voivat käyttää koodiani.

En huomannut tämän kommentin perusteella mitään selvää oleellista asiaa, jonka Copilot olisi jättänyt huomaamatta. Katselmointi keskittyi kuitenkin vain tiettyihin kohtiin koodissa, joten se ei välttämättä löydä kaikkia mahdollisia ongelmia.


# Miltä Copilotin kommentit tuntuivat verrattuna siihen, että saman palautteen olisi antanut tiimikaveri? Mitä palautteen antamisessa kannattaa ottaa huomioon, kun katselmoijana on ihminen?

Copilotin kommentit tuntuivat selkeiltä ja asiallisilta. Se perusteli huomionsa teknisesti ja ehdotti ratkaisua. Tiimikaverin antama palaute voisi olla henkilökohtaisempaa ja ottaa paremmin huomioon projektin muun rakenteen ja tiimin yhteiset käytännöt.

Ihmisen antamassa palautteessa kannattaa olla rakentava ja ystävällinen. On tärkeää perustella, miksi jokin asia kannattaa muuttaa, eikä vain sanoa, että koodi on väärin. Palautteen pitäisi auttaa toista oppimaan ja parantamaan koodiaan
