# Saitti ja uutiskirje: suunnitelma (sovittu 14.12.2026)

Selkokielinen kuvaus siitä, miten julkinen saitti, uutiskirje ja some
toimivat. Claude päivittää tätä, kun jokin muuttuu.

## Nimi ja osoite

- **Keikat, keikat & festarit.** Instagram: `keikatkeikatjafestarit`.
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

## Korttien tietomalli (käyttäjän määrittely 22.12.2026)

Tapahtumarivi on yhteinen faktakerros, jonka päällä on kaksi toimituksellista
sisältötyyppiä. Ne viittaavat riviin tunnuksella eivätkä toista sen tietoja.

```
Nostokortti (ajankohtainen)     Festivaalisivu (pysyvä)
              └──────────┬──────────┘
                   Tapahtumarivi
     keikka · kotimaan-festari · euroopan-festari
```

**B sisältää A:n**: julkaistun noston rivit näkyvät tutkalla automaattisesti.

| Tyyppi | Tiedosto | Pakolliset | Valinnaiset |
|---|---|---|---|
| Tapahtumarivi | `tapahtumat/*.toml` | tunnus, nimi, tyyppi, alkaa, paikka, kaupunki, maa, linkki, tila, tarkistettu, julkaisutila | paattyy, genre, myynti_alkaa; Clauden lisäykset: klo, hinta, ikaraja, liput |
| Nostokortti | `nostot/*.md` | tunnus, otsikko, tapahtumat, julkaisutila, Kommentti (käyttäjä), Taustoitus; Claude tekee: tiivistelma, someteksti | video, spotify, kuva (vaatii kuvatekstin ja lisenssin) |
| Festivaalisivu | `festivaalisivut/*.md` | tunnus, nimi, alaotsikko, sijainti, ajankohta, sivusto, julkaisutila, KK&F:n näkökulma (käyttäjä), Esittely | kuva (aina, jos löytyy), jarjestys, tapahtuma, vuosiotsikko, ohjelma, muutokset |

- **Julkaisupäivä** (`julkaistu`) on pakollinen, kun julkaisutila on
  `julkaistu`. Noston kautta tutkalle tuleva rivi saa päivän nostolta.
- **Tapahtuman tila**: julkistettu, myynnissä, vähissä, loppuunmyyty,
  peruttu, siirretty, vapaa pääsy, tuntematon.
- **Julkaisutila**: `luonnos`, `julkaistu`, `piilotettu`. Käyttäjä päättää
  vaihdosta. Skripti ei koskaan muuta kortteja.
- **Tunnus** pysyy, vaikka otsikko, päivä tai paikka muuttuu. Keikka:
  artisti-kaupunki-vuosi, festivaali: listan tunnus + vuosi (`oya-2027`).
- **Nosto toimii myös pelkkänä tekstinä.** Hinta näkyy nostossa ja
  festivaalisivulla, ei tutkan riveillä.
- **Festivaalisivun järjestys**: kuva, alaotsikko, KK&F:n näkökulma, yhtenäinen
  esittely (80–150 sanaa, ei väliotsikoita, alkaa kiinnostavimmasta
  ominaisuudesta), lopuksi vuoden osio (esim. "Øya 2027").
- **Vuoden osio** saa päivät, paikan, tilan ja lippulinkin tapahtumariviltä.
  Artistit vain täällä, ei pysyvässä esittelyssä. Uutena vuonna vaihdetaan
  rivi, esittely säilyy.
- **Hinnat** alkuperäisessä valuutassa ja euroina (EKP:n kurssi).
- **Ei matkatietoja MVP:ssä**: lennot ja majoitus myöhemmin omana
  kokonaisuutenaan.
- **Poliittisesti arat aiheet eivät kuulu julkaisuihin.** Taustatyö etsii ne ja
  Claude nostaa ne käyttäjälle erikseen.
- `festivaalit/<tunnus>.md` on edelleen sisäinen taustakortti, ei julkinen.
- Tarkistus ja esikatselu: `python3 tyokalut/kortit.py`.

### Sisällöt kanavittain (käyttäjän hahmotelma 22.12.2026)

| | Tapahtumarivi | Nostokortti | Festivaalisivu |
|---|---|---|---|
| Etusivu | Tutka | Tuoreimmat nostot | Uusimmat festarilöydöt |
| Keikat | Keikkatutka | Top Picks | – |
| Suomen festarit | Festaritutka | Top Picks | – |
| Euroopan festariopas | Ajankohtaiset tiedot | Mahdollinen ajankohtainen nosto (avoin: 21.12. linjattiin, ettei vuosinostoja) | Pysyvä esittely |
| Oma URL | Ei välttämätön | Kyllä | Kyllä |
| Uutiskirje | Mahdollinen listaus | Pääsisältöä | Pääsisältöä |
| Instagram | Ei lähtökohtaisesti | Kyllä | Kyllä |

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
| 1 | Brändin nimi ja osoite | kyllä | ✅ Keikat, keikat & festarit (osoite ostamatta) |
| 2 | Alusta | kyllä | ✅ oma saitti, GitHub Pages (14.12.) |
| 3 | Yleisö ja kieli | kyllä | ✅ 21.12. (`EDITORIAL_BRIEF.md`): kieli suomi, MVP-keikat Helsinki, Tampere, Turku |
| 4 | Sävy ja ääni | kyllä | ✅ persoonallisuus, äänen periaatteet ja rekisterit 21.12. (`EDITORIAL_BRIEF.md`) |
| 5 | Somekanavat (alkuun yksi) | ei | 🔶 Instagram-tunnus varattu |
| 6 | Monetisaation suunta | ei | 🔶 lippuaffiliate selvitetty 15.12., hyllyllä: vain Ticketmaster (Impact) kattaa Suomen, palkkio vahvistamatta; Tiketti ja Lippu.fi ei ohjelmaa |

**B. Rakennetaan yhdessä**

| # | Tehtävä | Estää | Tila |
|---|---|---|---|
| 7 | Uutiskirjeen rakenne (osiot, pituus, päivä) | kyllä | ⬜ |
| 8 | Korttien tietomalli ja otsakeosa | kyllä | ✅ 22.12.2026, iteroidaan tarvittaessa |
| 9 | Saitin rakenne | osittain | 🔶 toimiva prototyyppi 24.12. (`tyokalut/saitti.py`) |
| 10 | Julkaisumuoto: taustapaketista lukijan tekstiksi | kyllä | 🔶 nostokortti ja festivaalisivu (malli Øya) 22.12. |
| 11 | Uutiskirjeen kokoaminen (`/uutiskirje`) | ei | ⬜ ensimmäinen kirje käsin |
| 12 | Someversio kortista | ei | 🔶 Instagram-teksti nostokortissa 22.12., käyttäjä ei ole vielä arvioinut |
| 13 | Kuvat ja visuaalinen ilme (logo, värit) | osittain | 🔶 ohje v1.1 (`visuaalinen-ohje.md`) ja prototyyppi 2 24.12., ei lukittu; vapaat kuvat puuttuvat osalta nostoja |
| 14 | Sisältövaranto: 10–20 julkaisukelpoista korttia | kyllä | 🔶 9 keikka- ja 11 festarinostoa luonnoksina 29.12. (Saimaa ja Huora hyllyllä), 3 vanhaa kalibrointiaineistoa sekä Øyan ja Lost Villagen sivut (näkökulmat puuttuvat, Lost Villagesta myös kuva) |

**C. Ennen julkaisua**

| # | Tehtävä | Estää | Tila |
|---|---|---|---|
| 15 | Käyttöehdot ja datan käyttö (ei keikkalista.fi:n sisältöä) | kyllä | 🔶 linjaus tehty, tarkistetaan ensimmäisestä kirjeestä |
| 16 | Tietosuoja (seloste, tilauksen vahvistus ja peruminen) | kyllä | ⬜ |
| 17 | Kaupallisen yhteistyön merkintä | kun rahaa mukana | ⬜ |
| 18 | Sisäisen listan yksityistäminen ja toimitustapa | ei (ennen repojen järjestelyä) | ⬜ hyllyllä 22.12. |
