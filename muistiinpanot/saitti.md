# Saitti ja uutiskirje: suunnitelma (sovittu 14.12.2026)

Selkokielinen kuvaus siitä, miten julkinen saitti, uutiskirje ja some
toimivat. Claude päivittää tätä, kun jokin muuttuu.

## Nimi ja osoite

- **Keikat, keikat ja festarit.** Instagram: `keikatkeikatjafestarit`.
- Osoite `keikatkeikatjafestarit.fi` (myös .com ja .net) oli vapaana
  14.12.2026. Käyttäjä ostaa .fi-osoitteen (n. 15 €/v), kun saitti
  julkaistaan.

## Työnjako

- **Käyttäjä päättää** kaiken, mikä näkyy ulospäin tai maksaa: kuratointi,
  brändin ilme ja ääni, mitä ja milloin julkaistaan, rahankäyttö, mikä
  tulee julkiseksi.
- **Claude päättää tekniset ratkaisut** ja kertoo ne yhdellä selkokielisellä
  lauseella. Jos tekninen asia vaikuttaa kustannuksiin, julkisuuteen tai
  käyttäjän työmäärään, Claude kysyy ensin.
- Käyttäjä pysyy kartalla tämän tiedoston, esikatselujen (tulos, ei koodi)
  ja termien selitysten avulla.
- Pullonkaula on sisältö, ei tekniikka: nostoja kirjoitetaan rinnakkain
  saitin rakentamisen kanssa.

## Perusidea

Sisältö kirjoitetaan tekstitiedostoina (kortit), skripti tekee niistä
verkkosivut ja GitHub julkaisee ne. Sama periaate kuin nykyisessä
keikkalistassa. Ainoa kulu on verkko-osoite. Ghostiin voidaan siirtyä
myöhemmin, jos toiminta alkaa tuottaa.

**Alusta ei ole lopullisesti lukittu** (käyttäjä 15.12.). Vertailukohdat
15.12.: Concerts Enthusiast (Wix, tulot verkkokaupasta ja yhteistöistä),
festandtours (WordPress, tulot lippujen affiliate-linkeistä, AdSense ja
maksetut nostot), Gigs and Tours (See Ticketsin lipunmyyntisivu, ei
sisältötoimija). Johtopäätös: oma saitti riittää meidän tulomuodoillemme;
uutiskirjepalvelu on erillinen ja vaihdettavissa (ehdolla MailerLite,
beehiiv, Kit; ilmaisrajat tarkistetaan valintahetkellä).

Hylätyt vaihtoehdot: Ghost (n. 15–30 €/kk liian kallis tässä vaiheessa),
Substack (brändi jää palvelun alle), Framer (oma osoite maksullinen,
sisältö ei kulje automaattisesti), Astro (uusi tekniikka ilman hyötyä).

## Informaatioarkkitehtuuri (lukittu 15.12.2026)

Yksi sisältö, useampi julkaisumuoto. Nimet (Keikkatutka, Top Picks)
ovat suuntaa antavia; ne päätetään brändityössä. Logiikkaan voidaan
palata, jos tarve ilmenee.

```
01 Löytäminen      Sisäinen tutka (keikkalista.fi, festivaalilista, /ehdota)
        ↓
02 Kuratointi      Käyttäjä: ohita / A / B (+ 1–3 lauseen kommentti)
        ↓
03 Verifiointi     Kone: alkuperäislähde, linkki, viikoittainen tarkistus
        ↓
   Oma tapahtumatieto (tapahtumarivit)
        ↓
   A Keikkatutka ─────────────► saitti + uutiskirjeen "muut poiminnat"
        ↓ (osa nousee)
   B Top Picks (nostokortti) ──► saitti + uutiskirjeen pääosa + some
```

- **Löytäminen ja julkaisu erotettu**: sisäinen tutka saa käyttää kaikkia
  sallittuja lähteitä; julkiseksi tulee vain alkuperäislähteestä
  (venue, artisti, järjestäjä; myös Facebook-tapahtuma linkkinä)
  tarkistettu tieto. Keikkalista.fi pysyy vain sisäisenä.
- **Kuratointi on yksi kolmiportainen päätös per keikka**: ohita →
  Keikkatutkalle (A) → Top Pick (B). B on aina myös A:ssa.
  Käyttäjän työ: A = pelkkä merkintä, B = merkintä + kommentti.
- **Verifiointi on koneen ja Clauden työ**: päivä, artisti ja paikka
  tarkistetaan, linkki tallennetaan. Jos tarkistus ei onnistu, keikka
  odottaa eikä mene julki. Tallennetut linkit tarkistetaan viikoittain
  (peruutukset, siirrot, loppuunmyynti); muutoksista ilmoitus, menneet
  poistuvat itsestään.
- **Tapahtumarivi ja nostokortti ovat eri asioita**: rivi on kevyt
  (artisti, aika, paikka, linkki, tila), kortti viittaa riviin
  tunnuksella eikä toista sen tietoja.
- **Festivaalit kulkevat samaa reittiä** (A: festivaali, päivät, paikka,
  linkki; B: festivaalinosto).
- **Uutiskirje**: pääosa Top Picks, perässä automaattinen "muut poiminnat"
  tasolta A.

Taustaa päätökselle (15.12.): julkisen kattavan kalenterin vaihtoehdot
arvioitiin. (a) Lupa keikkalista.fi:ltä: yhden kilpailijan varassa.
(b) Oma keräys venueilta: kiinnostavia venueita 25–35, rakentaminen 3–5
työistuntoa, ylläpito n. 1–2 h/kk, pienet baarit (vain some) puuttuisivat.
Korjaamolla, Kulttuuritalolla ja Tavara-asemalla on valmis
tapahtumarajapinta. (c) Lipunmyyjien data: Ticketmasterin rajapinta
affiliate-kumppaneille, Tiketin kanssa neuvoteltava. (d) Kuratoitu lista,
faktat venuelta: valittiin. b ja c myöhemmin kevyesti, jos kattava
kalenteri osoittautuu tarpeelliseksi.

## Kolme osaa

| Osa | Mikä | Missä |
|---|---|---|
| Sisältö | kortit, taustat, uutiskirjeet | yksityinen repo `keikkahaku` |
| Kone | skripti, sivupohjat, ulkoasu | yksityinen repo `keikkahaku`, kansio `saitti/` |
| Näyteikkuna | valmiit sivut | julkinen repo, GitHub Pages ja oma osoite |

Julkiseen repoon kopioituu vain valmis saitti. Taustapaketit, muistiinpanot
ja keikkalista.fi:n data eivät koskaan päädy sinne.

## Kortti

- Kortin alussa on otsakeosa: tunnus, tyyppi, otsikko, tiivistelmä,
  artisti, päivät (alku ja loppu), kaupunki, maa, venue, liput, lipputilanne
  ja sen tarkistuspäivä, julkaisupäivä, julkaisutila sekä kuva, kuvateksti
  ja kuvan oikeudet. Pakolliset ja valinnaiset kentät sovitaan vaiheessa 1.
- **Julkaisutila**: `luonnos` (ei julki), `julkaistu`, `piilotettu`
  (pois saitilta, säilyy repossa). Käyttäjä vaihtaa tilan itse. Skripti ei
  koskaan muuta kortteja.
- **Tunnus** pysyy, vaikka otsikko muuttuu, joten linkit eivät rikkoudu.
- **Tapahtuma ja nosto ovat eri asioita**: tapahtumarivi (taso A) ja
  nostokortti (taso B). Samasta festivaalista voi tulla useita nostoja.
  Nosto viittaa tapahtumaan tunnuksella.
- Saitilla on vain itse tarkistetut ja nostetut tapahtumat, ei koko
  keikkakalenteria (keikkalista.fi:n data on vain sisäiseen käyttöön).

## Saitin rakenne (MVP, käyttäjän sivukartta ja päätökset 21.12.2026)

```
Etusivu (KK&F)
├── Keikat:               Top Picks · Keikkatutka · nostosivut
├── Suomen festarit:      Top Picks · Festaritutka · nostosivut
├── Euroopan festariopas: Uudet löydöt · Kaikki festarit · pysyvät esittelyt
└── Uutiskirje:           Tilaa · Arkisto
Footer: Tietoa · Yhteystiedot · Instagram · Tietosuoja
```

| | Keikat | Suomen festarit | Euroopan festariopas |
|---|---|---|---|
| Käyttäjän tarve | Mitä kiinnostavaa on tulossa? | Mille festareille menisin? | Mitä haluaisin joskus kokea? |
| Sisältölogiikka | Ajankohtainen | Kausittainen | Kumuloituva |
| Kuratointi | Kaksitasoinen | Kaksitasoinen | Tarkasti valikoitu (ei Top Picks -tasoa) |
| Järjestys | Tapahtumapäivä | Tapahtumapäivä | Toimituksellinen |
| Elinkaari | Kuukausia | Festarikausi | Vuosia |
| Julkaisuperuste | Kiinnostava keikka | Kiinnostava tapahtuma tai ohjelmisto | Esittelemisen arvoinen festivaali |
| Kattavuus | Melko laaja | Melko laaja | Ei kattavuustavoitetta |

Tarkennukset (hyväksytty 21.12.):

1. **Raja maan mukaan**: Suomen festarit = kotimaa, festariopas = muu Eurooppa.
2. **Festariopas ≠ seuranta**: seurattavat 37 festivaalia ovat sisäinen
   tutka; oppaaseen pääsevät vain käyttäjän valitsemat (lista.toml:
   merkintä "oppaassa" + toimituksellinen järjestysnumero, toteutetaan
   tietomallin yhteydessä).
3. **Oppaan elinkaari**: pysyvä esittelysivu on itse suositus; sen sisällä
   lyhyt "Tänä vuonna" -osio (päivät, lineupin tila, liput), jota
   päivitetään viikkoseurannan pohjalta. Ei vuosikohtaisia nostokortteja.
   Euroopan ajankohtaiset (julkistukset, early birdit) uutiskirjeeseen.
   Suomen festareilla elinkaari ennallaan (rivi → nosto → päivitykset →
   arkisto, seuraavalle vuodelle uusi kortti).
4. **Festaritutka = kori 1 + kori 2** (50 festivaalia) tapahtumapäivän
   mukaan; Top Picks niiden joukosta. Korijako on sisäinen (seurantarytmi).

Toteutus: kolme sisältötyyppiä (tapahtumarivi, nosto, festivaalisivu) ja
kuusi sivupohjaa (etusivu, listasivu kaikille listoille, nostosivu,
festivaalisivu, uutiskirjearkisto, tekstisivu). Ei hakua, käyttäjätilejä,
kommentointia eikä osiokohtaisia erikoisasetteluja. Keikkatutkassa
kaupunkiotsikot ja hyppylinkit. Etusivu näyttää ensin osion, jossa on
eniten tuoretta sisältöä (talvella festivaalit, loppukesästä keikat).

Kaksi järjestystä: **uusimmat löydöt** julkaisupäivän mukaan ja **tulevat**
tapahtumapäivän mukaan. Saitti rakennetaan uudelleen joka aamu, jolloin
menneet tapahtumat siirtyvät arkistoon. Niiden sivut säilyvät.

## Julkaisuketju

1. Käyttäjä merkitsee kortin julkaistuksi (ennen sitä Claude näyttää
   esikatselun).
2. GitHub ajaa skriptin: ensin tarkistus, sitten sivut.
3. Tarkistus estää julkaisun, jos pakollinen kenttä puuttuu, linkki on
   rikki, kuvan oikeudet puuttuvat tai julkisessa tekstissä on
   keikkalista.fi-linkki. Epäonnistunut ajo ei korvaa toimivaa saittia.
4. Valmiit sivut kopioituvat julkiseen repoon ja näkyvät saitilla
   muutamassa minuutissa.

## Uutiskirje ja some

- Uutiskirje on oma tiedostonsa (`uutiskirjeet/<pvm>.md`): käyttäjä valitsee
  nostot ja kirjoittaa johdannon, skripti hakee korteista otsikot, kuvat ja
  linkit. Lähetetty versio tallennetaan arkistoon muuttumattomana.
- Lähetys käsin uutiskirjepalvelusta (ehdolla MailerLite, ilmainen 250
  tilaajaan asti; vertailu ja HTML-tuonnin testi ennen valintaa).
- Some tehdään käsin: kortista syntyy rinnalle lyhyt teksti, kuvaehdotus ja
  linkki. Somea ei automatisoida.

## Mittaaminen ja näkyvyys

- Evästeetön analytiikka (luultavasti GoatCounter, koska se seuraa myös
  lipunmyyntilinkkien klikkauksia). Ei evästebanneria.
- Somen ja uutiskirjeen linkeissä lähdetunnisteet (UTM).
- Hakukoneille otsikot, kuvaukset, sivukartta, jakoesikatselu ja
  tapahtumatiedot. Julkinen saitti avataan hakukoneille, sisäinen lista ei.
- Validointivaiheen (8–12 viikkoa) onnistumisen mittarit sovitaan
  vaiheessa 0.

## Tekniset valinnat (Clauden päätökset)

- Python. Saitti saa käyttää kahta lisäkirjastoa (Markdown ja Jinja2).
  Muuten vain standardikirjasto. Otsakeosa TOML-muodossa.
- Julkaisu yksityisestä reposta julkiseen vaatii käyttöoikeusavaimen,
  jonka käyttäjä luo kerran GitHubissa (Claude ohjeistaa).
- Kuvat tallennetaan valmiiksi oikean kokoisina.
- Ennen repojen järjestelyä ratkaistaan, miten sisäinen keikkalista
  toimitetaan käyttäjälle, kun nykyinen Pages-sivu lakkaa (esim. sähköposti).

## Vaiheet

| Vaihe | Tehtävä | Kuka |
|---|---|---|
| 0 | Yleisö, arvolupaus, kieli, sävy, onnistumisen mittarit | käyttäjä, Claude auttaa |
| 1 | Korttien tietomalli | Claude, käyttäjä hyväksyy |
| 2 | Sivujen rakenne ja ulkoasu | käyttäjä ohjaa, Claude luonnostelee |
| 3 | Skripti ja sivupohjat | Claude |
| 4 | Testaus 10–20 oikealla kortilla | yhdessä (nostoja kirjoitetaan rinnakkain) |
| 5 | Repot, automaatio ja osoite | Claude, käyttäjä hyväksyy ja ostaa osoitteen |
| 6 | Uutiskirjepalvelu ja analytiikka | käyttäjä luo tilit, Claude kytkee |
| 7 | Pehmeä julkaisu | käyttäjä |
| 8 | 8–12 viikon validointi | yhdessä |

Suunnitelmaa arvioi myös toinen tekoäly 14.12.2026. Sen täsmennykset
(julkaisutilat, tietomalli, kaksi järjestystä, julkaisuketju, analytiikka,
järjestys "sisältömalli ennen ulkoasua") on otettu mukaan.

## Ensimmäisen julkaisun tehtävälista

Seurataan tätä istunnosta toiseen. Tila: ✅ tehty, 🔶 kesken, ⬜ tekemättä.
"Estää" = ilman tätä ensimmäistä julkaisua ei voi tehdä.

**A. Käyttäjän päätökset**

| # | Tehtävä | Estää | Tila |
|---|---|---|---|
| 1 | Brändin nimi ja osoite | kyllä | ✅ Keikat, keikat ja festarit (osoite ostamatta) |
| 2 | Alusta | kyllä | ✅ oma saitti, GitHub Pages (14.12.) |
| 3 | Yleisö ja kieli | kyllä | ✅ 21.12. (`EDITORIAL_BRIEF.md`): kieli suomi, MVP-keikat Helsinki, Tampere, Turku |
| 4 | Sävy ja ääni | kyllä | ✅ persoonallisuus, äänen periaatteet ja rekisterit 21.12. (`EDITORIAL_BRIEF.md`) |
| 5 | Somekanavat (alkuun yksi) | ei | 🔶 Instagram-tunnus varattu |
| 6 | Monetisaation suunta | ei | 🔶 lippuaffiliate selvitetty 15.12., hyllyllä: vain Ticketmaster (Impact) kattaa Suomen, palkkio vahvistamatta; Tiketti ja Lippu.fi ei ohjelmaa |

**B. Rakennetaan yhdessä**

| # | Tehtävä | Estää | Tila |
|---|---|---|---|
| 7 | Uutiskirjeen rakenne (osiot, pituus, päivä) | kyllä | ⬜ |
| 8 | Korttien tietomalli ja otsakeosa | kyllä | 🔶 kentät luonnosteltu tähän tiedostoon |
| 9 | Saitin rakenne | osittain | 🔶 sivut luonnosteltu tähän tiedostoon |
| 10 | Julkaisumuoto: taustapaketista lukijan tekstiksi | kyllä | ⬜ |
| 11 | Uutiskirjeen kokoaminen (`/uutiskirje`) | ei | ⬜ ensimmäinen kirje käsin |
| 12 | Someversio kortista | ei | ⬜ |
| 13 | Kuvat ja visuaalinen ilme (logo, värit) | osittain | ⬜ |
| 14 | Sisältövaranto: 10–20 julkaisukelpoista korttia | kyllä | 🔶 2 nostoa (Nubiyan Twist, Von Hertzen Brothers) |

**C. Ennen julkaisua**

| # | Tehtävä | Estää | Tila |
|---|---|---|---|
| 15 | Käyttöehdot ja datan käyttö (ei keikkalista.fi:n sisältöä) | kyllä | 🔶 linjaus tehty, tarkistetaan ensimmäisestä kirjeestä |
| 16 | Tietosuoja (seloste, tilauksen vahvistus ja peruminen) | kyllä | ⬜ |
| 17 | Kaupallisen yhteistyön merkintä | kun rahaa mukana | ⬜ |
| 18 | Sisäisen listan yksityistäminen ja toimitustapa | ei (ennen repojen järjestelyä) | ⬜ |
