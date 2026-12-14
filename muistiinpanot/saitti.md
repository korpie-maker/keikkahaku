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

Hylätyt vaihtoehdot: Ghost (n. 15–30 €/kk liian kallis tässä vaiheessa),
Substack (brändi jää palvelun alle), Framer (oma osoite maksullinen,
sisältö ei kulje automaattisesti), Astro (uusi tekniikka ilman hyötyä).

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
- **Tapahtuma ja nosto ovat eri asioita**: samasta festivaalista voi tulla
  useita nostoja. Nosto viittaa tapahtumaan tunnuksella.
- Saitilla on vain itse tarkistetut ja nostetut tapahtumat, ei koko
  keikkakalenteria (keikkalista.fi:n data on vain sisäiseen käyttöön).

## Sivut alussa

Etusivu (uusimmat löydöt, tilauslomake, tulevat suosituksemme,
festivaalit), keikat, festivaalit, kortin oma sivu, uutiskirjearkisto,
tietoa, 404-sivu. Kaupunkeja ei kiinnitetä koodiin. Suodattimet lisätään,
kun sisältöä on tarpeeksi.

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
| 3 | Yleisö ja kieli | kyllä | 🔶 Clauden arvaukset esitetty 14.12., vastaus puuttuu |
| 4 | Sävy ja ääni | kyllä | ⬜ |
| 5 | Somekanavat (alkuun yksi) | ei | 🔶 Instagram-tunnus varattu |
| 6 | Monetisaation suunta | ei | ⬜ |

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
| 14 | Sisältövaranto: 10–20 julkaisukelpoista korttia | kyllä | 🔶 1 nosto (Nubiyan Twist) |

**C. Ennen julkaisua**

| # | Tehtävä | Estää | Tila |
|---|---|---|---|
| 15 | Käyttöehdot ja datan käyttö (ei keikkalista.fi:n sisältöä) | kyllä | 🔶 linjaus tehty, tarkistetaan ensimmäisestä kirjeestä |
| 16 | Tietosuoja (seloste, tilauksen vahvistus ja peruminen) | kyllä | ⬜ |
| 17 | Kaupallisen yhteistyön merkintä | kun rahaa mukana | ⬜ |
| 18 | Sisäisen listan yksityistäminen ja toimitustapa | ei (ennen repojen järjestelyä) | ⬜ |
