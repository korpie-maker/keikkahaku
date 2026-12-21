# Konseptidokumentti: Keikat, keikat ja festarit

Projektin strateginen ymmärrys yhdessä paikassa. Kaikki julkinen sisältö
(saitti, uutiskirje, some) ja Clauden työ nojaavat tähän.

**Merkinnät:** ✅ = käyttäjän päätös tai määrittely. 🔶 = Clauden luonnos
olemassa olevan aineiston pohjalta, käyttäjä vahvistaa tai korjaa.
Claude ei muuta ✅-kohtia ilman käyttäjän lupaa.

Tekninen toteutus (alusta, kortit, julkaisuketju): `muistiinpanot/saitti.md`.
Käyttäjän oma musiikkimaku: `data/makuprofiili.md`.

---

## 1. Tarkoitus ja arvolupaus 🔶

**Tarkoitus:** auttaa musiikillisesti uteliaita ihmisiä löytämään ja
kokemaan enemmän kiinnostavaa livemusiikkia kotikaupungissa ja Euroopan
festareilla.

**Arvolupaus:** Kiinnostavimmat keikat ja festarit poimittuna, ettei sinun
tarvitse seurata kymmentä lähdettä. Henkilökohtaisia löytöjä genrerajoista
välittämättä.

Lupaus lukijalle käytännössä:

- **Valikoitu, ei kattava.** Joka viikko kourallinen keikkoja, joihin
  kannattaa tarttua, eikä koko kalenteria.
- **Ajoissa.** Uudet julkistukset nostetaan, kun liput ovat vielä saatavilla.
- **Perusteltu.** Jokaisella nostolla on syy: miksi tämä artisti, miksi
  livenä, mistä aloittaa kuuntelu.
- **Luotettava.** Faktat (päivä, paikka, liput) tarkistetaan
  alkuperäislähteestä ja linkki vie venueen tai lipunmyyjälle.

## 2. Kohdeyleisö ja sen tarpeet ✅ (tarpeet 🔶)

Musiikillisesti uteliaat ihmiset, joille musiikki on merkityksellinen osa
elämää ja jotka haluavat löytää ja kokea enemmän kiinnostavaa livemusiikkia.

Heitä yhdistää:

- Musiikki on enemmän kuin taustaviihdettä.
- He käyvät keikoilla tai haluaisivat käydä niillä enemmän.
- He ovat avoimia eri musiikkigenreille.
- He arvostavat kiinnostavaa musiikillista näkemystä ja henkilökohtaisia
  suosituksia.
- He eivät halua seurata jatkuvasti lukuisia tapahtumalähteitä.
- He nauttivat uusien artistien, tapahtumien ja festivaalien löytämisestä.

Yleisö on ensisijaisesti suomalainen, mutta musiikillisesti kansainvälisesti
orientoitunut. **Kieli: suomi** 🔶 (vahvistettava).

Ei kuvitteellisia asiakaspersoonia, ikähaarukoita eikä tarkempaa
segmentointia tässä vaiheessa: se loisi näennäistä tarkkuutta ilman
todellista yleisödataa.

**Tarpeet** 🔶 (johdettu yllä olevasta):

| Tarve | Miten vastaamme |
|---|---|
| En ehdi seurata kymmentä venueta ja someprofiilia | Viikoittainen uutiskirje, kokoava saitti |
| Haluan löytää uutta, en vain tuttuja nimiä | Nostot genrerajojen yli, "mistä aloittaa" -vinkki |
| Haluan tietää ajoissa | Uudet julkistukset, lipputilanne, myynnin alku |
| Haluan luottaa suositukseen | Näkyvä oma näkemys, ei maksettuja nostoja merkitsemättä |
| Haluan suunnitella festarireissun | Festivaalinostot ja -kortit: lineupin osumat, aikataulut, liput |

## 3. Positiointi 🔶

Keikat, keikat ja festarit on **henkilökohtainen keikkasuosittelija**:
valikoiva kuin levykaupan myyjä, ajankohtainen kuin tapahtumakalenteri.

| Muut | Mitä he tekevät | Mitä me teemme toisin |
|---|---|---|
| Tapahtumakalenterit (esim. keikkalista.fi) | Kaikki keikat, ei näkemystä | Vähemmän ja valittuna, perusteltuna |
| Lipunmyyjät ja promoottorit | Myyvät omia tapahtumiaan | Riippumattomia: nostamme vain sen, mikä kiinnostaa |
| Musiikkimedia ja kriitikot | Arvioita usein jälkikäteen, analyyttinen ote | Ennen keikkaa, tiivis ja innostava |
| Festivaalimediat ja -listaukset | Isot festarit, uutisvirta | Myös pienet eurooppalaiset festarit, makuosumat |
| Spotify ja algoritmit | Suosittelevat kuunteluhistorian mukaan | Ihminen, jonka makuun voi luottaa, ja livekokemus edellä |

**Yhden lauseen positio:** *Kotimaan keikat ja Euroopan festarit samassa
paikassa, ihmisen valitsemina ja perustelemina.*

## 4. Rajaus

### Maantiede ✅

- **Keikat:** Helsinki, Tampere ja Turku.
- **Festivaalit:** Euroopan festivaalit ja Suomen festivaalit
  (`festivaalit/lista.toml`, 62 kpl: 37 muu Eurooppa, 25 Suomi). Lista
  kasvaa harkiten.

### Musiikki ✅ (sanoitus 🔶)

- **Genrevapaa.** Ratkaisee, onko keikka kiinnostava, ei genre.
- **Toimituksellinen ydin** (käyttäjän maku, `data/makuprofiili.md`): uuden
  aallon jazz ja jazz-funk, elektroninen musiikki isona liveshow'na,
  intensiivinen rock ja punk, soul ja R&B, proge ja psykedelia, räp livenä,
  ajankohtainen pop. Ydin näkyy nostoissa, mutta ei rajaa muuta pois.
- **Ei mukana** (`rajaukset.toml`): klassinen, karaoke, joulukonsertit,
  opiskelijakonsertit, laiva-, hotelli- ja kirkkokeikat.
- **Rajataan väljästi**, järjestetään mieluummin kuin poistetaan.

## 5. Kaksitasoinen kuratointimalli ✅ (lukittu 15.12.2026)

```
01 Löytäminen     sisäinen tutka (keikkalista.fi, festivaalilista, /ehdota)
       ↓
02 Kuratointi     käyttäjä: ohita / A / B (+ 1–3 lauseen kommentti)
       ↓
03 Verifiointi    kone: alkuperäislähde, linkki, viikoittainen tarkistus
       ↓
   A Keikkatutka ──► saitti + uutiskirjeen "muut poiminnat"
       ↓ (osa nousee)
   B Top Picks  ───► saitti + uutiskirjeen pääosa + some
```

- **Taso A, Keikkatutka:** kuratoitu lista (artisti, aika, paikka, linkki).
  Käyttäjä merkitsee, ei kirjoita.
- **Taso B, Top Picks:** nostokortti, jossa käyttäjän oma kuvaus. B on aina
  myös A:ssa.
- **Festivaalit** kulkevat samaa reittiä (A: festivaalirivi, B:
  festivaalinosto).
- **Tapahtumarivi ja nostokortti ovat erillään**: yksi nosto voi kattaa
  useita rivejä (esim. kiertue).
- **Löytäminen ja julkaisu erotettu**: keikkalista.fi on vain sisäinen
  lähde. Julki tulee vain alkuperäislähteestä tarkistettu tieto.
- Nimet (Keikkatutka, Top Picks) ovat suuntaa antavia.

## 6. Toimitukselliset valintaperusteet 🔶

Perusteet koottu käyttäjän tähänastisista valinnoista (`data/valinnat.csv`,
makuprofiilin plussat ja miinukset). Ne ohjaavat, eivät sido: viime kädessä
nosto on käyttäjän näkemys.

**Top Picks (B), vähintään yksi näistä:**

1. **Vahva livenä:** artisti on tunnettu keikoistaan tai show'staan.
2. **Iskussa nyt:** uusi levy, nouseva ilmiö, kokoonpano vedossa.
   Pelkkä legendan maine tai nostalgia ei riitä.
3. **Harvinainen tilaisuus:** ensimmäinen Suomen-keikka, juhlakiertue,
   erikoissetti, pieni sali isolle nimelle, viimeinen keikka.
4. **Löytö:** artisti, joka ei ole lukijalle vielä tuttu mutta jonka
   kannattaa tuntea. Tuntematon nimi ei ole miinus.
5. **Oma innostus:** käyttäjä haluaa itse mennä. Tämä riittää yksinään.

**Keikkatutka (A):** kiinnostava keikka, jota ei nosteta erikseen.
Kynnys on matala, kunhan valinta kertoo jotain linjasta.

**Ajoitus:** uudet julkistukset ovat olennaista sisältöä. Nostetaan, kun
lippuja on vielä saatavilla. Loppuunmyydystä keikasta kerrotaan vain, jos
siitä on hyötyä lukijalle (ovimyynti, lisäkeikka).

**Tasapaino viikossa:** mieluummin useampi genre kuin yksi; kaikki kolme
kaupunkia näkyvissä, kun kiinnostavaa löytyy; festivaali silloin, kun
siinä tapahtuu jotain (julkistus, lipunmyynnin vaihe).

**Riippumattomuus:** nostoja ei myydä. Jos rahaa tai etuja liikkuu
(affiliate-linkki, kutsuliput, yhteistyö), se merkitään näkyvästi.

## 7. Brändin persoonallisuus ✅

**Riippumattoman levykaupan sielu ja pienen eurooppalaisen festarin henki.**

| Olemme | Emme ole |
|---|---|
| Musiikillisesti uteliaita | Musiikillisesti elitistisiä |
| Näkemyksellisiä | Kaikkitietäviä |
| Innostuneita | Ylihypettäviä |
| Rentoja | Huolimattomia |
| Henkilökohtaisia | Itsekeskeisiä |
| Valikoivia | Poissulkevia |
| Asiantuntevia | Akateemisia |
| Riippumattomia | Tapahtumien markkinointikanava |

Brändin pitää tuntua ihmiseltä, jonka musiikkimakuun luotat ja jonka kanssa
lähtisit mielelläsi keikalle. Ei musiikkikriitikolta, tapahtumapromoottorilta
eikä geneeriseltä tapahtumapalvelulta.

## 8. Tone of voice ✅

### Periaatteet

- **Henkilökohtainen.** Oma näkemys saa näkyä. Minä-muotoa käytetään, kun se
  tuntuu luontevalta. Kaikkea ei tarvitse perustella objektiivisesti.
- **Innostunut mutta uskottava.** Innostus saa välittyä, mutta jokainen keikka
  ei ole vuoden odotetuin, ainutlaatuinen tai unohtumaton elämys.
- **Asiantunteva mutta helposti lähestyttävä.** Vaikutteista, genreistä ja
  kulttuurisesta kontekstista puhutaan luontevasti, mutta lukijalta ei
  edellytetä niiden tuntemista.
- **Konkreettinen.** Kerro, mikä artistissa tai tapahtumassa on kiinnostavaa.
  Ei yleisiä laatumääreitä.
- **Tiivis.** Tehtävä on herättää kiinnostus ja auttaa löytämään, ei kirjoittaa
  pitkiä biografioita tai analyysejä.
- **Kokemiseen kannustava.** Teksti saa haluamaan kuunnella, lähtemään keikalle,
  jakamaan löydön ystävälle tai suunnittelemaan reissua.

### Rekisterit sisällöittäin

| Sisältö | Ääni |
|---|---|
| Keikkatutka (taso A) | Neutraali, informatiivinen ja tiivis |
| Top Picks (taso B) | Henkilökohtainen, näkemyksellinen ja innostava |
| Festivaalinostot | Inspiroiva, utelias ja kokemuksellinen |
| Uutiskirje | Keskusteleva ja henkilökohtainen |
| Instagram | Rento, suora ja energinen |
| Sisäiset artistikortit | Analyyttinen ja faktapohjainen |

Persoonallisuuden ei tarvitse näkyä jokaisella listarivillä. Se syntyy
valinnoista, nostoista ja tavasta puhutella yleisöä.

## 9. AI-avusteisen sisällöntuotannon ohjeet 🔶

Claude tekee taustatyön, käyttäjä tekee valinnat ja kirjoittaa näkemyksen.

**Työnjako**

| Claude tekee | Käyttäjä tekee |
|---|---|
| Löytää ehdokkaat (tutka, `/ehdota`) | Valitsee: ohita / A / B |
| Tarkistaa faktat alkuperäislähteestä | Kirjoittaa nostojen kuvaukset |
| Kokoaa taustapaketin ja ainekset | Hyväksyy kaiken, mikä julkaistaan |
| Kirjoittaa neutraalit osat (Keikkatutkan rivit, faktakentät) | Päättää julkaisusta ja ajoituksesta |
| Tarkistaa lipputilanteen juuri ennen julkaisua | |

**Säännöt Claudelle**

1. **Ei keksittyjä mielipiteitä.** Claude ei kirjoita käyttäjän puolesta
   minä-muotoisia lauseita, kokemuksia eikä arvioita. Näkemys tulee aina
   käyttäjän kommenteista (nostokuvaus, valintaperuste).
2. **Ainekset, ei valmista tekstiä.** Nostoihin Claude antaa konkreettisia
   kiinnekohtia: miltä kuulostaa, mistä aloittaa kuuntelu, mikä keikassa on
   erityistä. Ei laatumääreitä.
3. **Faktat alkuperäislähteestä.** Päivä, paikka, hinta ja lipputilanne
   venuelta, artistilta tai lipunmyyjältä. Epävarma tieto (⚠️) ei päädy
   julkiseen tekstiin. Jos tarkistus ei onnistu, keikka odottaa.
4. **Ei toisten sisältöä.** Ei keikkalista.fi:n tekstejä, kuvia eikä
   linkkejä julkisessa sisällössä. Ei kopioitua lehdistötekstiä.
5. **Kuvat vain käyttövapaita**, lisenssi ja kuvaaja kirjattuna. Ei kuvaa,
   jonka fokuksessa on entinen jäsen.
6. **Vältettävät ilmaisut:** unohtumaton, ainutlaatuinen, sensaatio, upea,
   monipuolinen, "et halua missata", "vuoden odotetuin".
7. **Rekisteri sisällön mukaan** (luku 8). Taustapaketit ja artistikortit
   pysyvät analyyttisinä.
8. **Esikatselu ennen julkaisua.** Käyttäjä näkee lopputuloksen, ei koodia.

**Avoin:** kerrotaanko lukijalle tekoälyn käytöstä taustatyössä, ja miten
(esim. tietoa-sivulla). Käyttäjän päätös.

## 10. Hyväksytyt esimerkkisisällöt

### Käyttäjän kirjoittamat nostot ✅

**Nubiyan Twist · On the Rocks, Helsinki, 13.12.2026**
(`nostot/2026-12-10-nubiyan-twist.md`)

> Huipputaitavien muusikoiden kollektiivi liikkuu musiikissaan sujuvasti
> genrerajojen yli jazzista afrobeatiin ja soulista hiphopiin rakentaen siitä
> täysin oman saundinsa, joka pääsee livenä entistä paremmin oikeuksiinsa.
>
> *Miksi nyt:* Alkuvuodesta uuden levyn julkaissut yhtye ei varmasti jätä
> kylmäksi ja tuo tarttuvat rytminsä ilahduttamaan vuoden pimeintä aikaa.
> Tanssikengät jalkaan!

**Von Hertzen Brothers · Tavastia, Helsinki, 18.12.2026**
(`nostot/2026-12-15-von-hertzen-brothers.md`)

> Von Hertzen Brothersin 25-vuotisjuhlavuoden viimeinen Helsingin-keikka.
> Rarities-keikoilla setti koostuu harvoin esitetyistä arkiston helmistä, ja
> lavalla on laajennettu kuusihenkinen kokoonpano. Luvassa pitkä ja hikinen
> prog-rock-ilta hienoilla lauluharmonioilla.

Molemmat on kirjoitettu ennen tätä määrittelyä.

### Suuntaa antavat esimerkit ✅

Kuvitteellisia, eivät tietoa vahvistetuista tapahtumista. Suuntaa, eivät
lopullinen kirjoitustyyli.

**Liian markkinointihenkinen:** *Ezra Collective – unohtumaton
musiikkielämys.* Palkittu brittiläinen jazzsensaatio tarjoaa ainutlaatuisen
musiikkielämyksen, joka tempaa mukaansa vastustamattomalla energiallaan. Tätä
keikkaa et halua missata!

**Tavoiteltu suunta:** *Jazzia, jonka tahtiin tekee mieli tanssia.* Ezra
Collective on hyvä esimerkki siitä, miten kaukana jazz voi olla mielikuvasta,
jossa istutaan hiljaa kuuntelemassa sooloja. Afrobeatia, hiphopia ja
lontoolaista klubikulttuuria. Tämä bändi on ollut omalla nähtävä-listallani
jo pitkään.

**Liian tietosanakirjamainen:** *Turnstile.* Turnstile on vuonna 2010
perustettu yhdysvaltalainen hardcore punk -yhtye Baltimoresta, Marylandista.

**Tavoiteltu suunta:** *Hardcorea myös niille, jotka eivät kuuntele
hardcorea.* Turnstile on onnistunut tekemään raskaasta musiikista
poikkeuksellisen lähestyttävää menettämättä sen energiaa. Jos bändi ei ole
vielä tuttu, Glow On on hyvä paikka aloittaa.

**Liian geneerinen:** *Kiinnostava festivaali Portugalissa.* Festivaali
tarjoaa monipuolisen ohjelmiston upeissa maisemissa ja kansainvälisessä
tunnelmassa.

**Tavoiteltu suunta:** *Festarilöytö, jonka ympärille voisi rakentaa
kesäloman.* Pienet eurooppalaiset festarit kiinnostavat minua usein enemmän
kuin jättimäiset tapahtumat. Parhaimmillaan ohjelmisto, ympäristö ja koko
tapahtuman mittakaava muodostavat jotain sellaista, mitä yksittäinen keikka
ei voi tarjota.

---

## Avoimet kohdat

- Vahvista tai korjaa 🔶-kohdat: arvolupaus, tarpeet, positiointi, kieli,
  valintaperusteet ja AI-ohjeet.
- Onnistumisen mittarit 8–12 viikon validointiin (vaihe 0).
- Tekoälyn käytön kertominen lukijalle.
