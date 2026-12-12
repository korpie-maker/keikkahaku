---
name: ehdota
description: Ehdottaa makuprofiilin perusteella 5–10 keikkaa keikkalistalta (seuraavat 14 pv + uudet julkistukset) ja festivaaleja, joilla artistilistan artisteja esiintyy. Tulos tiedostoon ehdotukset/<pvm>.md, käyttäjän reaktiot takaisin artistilistaan. Käytä, kun käyttäjä kirjoittaa /ehdota tai pyytää ehdotuksia keikoista tai festivaaleista.
disable-model-invocation: true
---

# /ehdota

Rajaus vapaamuotoisesti: `/ehdota` (molemmat), `/ehdota keikat`,
`/ehdota festivaalit`, `/ehdota Tampere`.

## Vaiheet

1. **Tuore main**: `git fetch origin main`, työhaara mainin päälle
   (aamuajo päivittää `keikat.csv`:n).
2. **Lue** `data/makuprofiili.md` (pisteytysohje) ja aiemmat
   `ehdotukset/*.md` (älä ehdota uudelleen keikkaa, johon käyttäjä on jo
   reagoinut; reagoimaton saa tulla uudelleen, jos se on yhä ajankohtainen).
3. **Esikarsinta**: `python3 tyokalut/ehdokkaat.py --max 40`. Skripti
   pisteyttää keikat halvoilla signaaleilla (artistilista, ulkomainen,
   genre, Helsingin kärkivenue, uutuus) ja laskee festivaalien osumat.
   Pisteet ovat vain karsintaa: genre ei erota kiinnostavaa tavallisesta.
4. **Käy koko lista läpi itse** tiiviinä (päivä, kaupunki, genre,
   tapahtuma, venue; noin 200 riviä) ja tunnista nimet omalla tiedolla:
   skripti ei tunne esim. progelegendoja tai kansainvälisiä tuottajia.
   Ohita DJ-illat ilman nimeä, coverbändit, tribuutit, jamit, iskelmä,
   lastenkonsertit ja perutut.
5. **Tarkista vain epävarmat**, enintään 3–4 verkkohakua. Pienistä
   suomalaisista nimistä yleinen haku tuottaa harvoin mitään (kokeilu
   12.12.): katso ensin keikan oma sivu (`linkki`). Jos ei selviä, merkitse
   "tarkistamatta", älä arvaa.
6. **Pisteytä** profiilin ohjeella: vahva / mahdollinen (epätodennäköisiä
   ei listata, mutta mainitse lyhyesti "katsottu, ei ehdoteta", jotta
   käyttäjä näkee mitä karsittiin). 5–10 keikkaa, jokaiselle yhden rivin
   peruste profiilin kielellä ja varaus, jos sellainen on. Merkitse
   loppuunmyynti, jos tiedossa.
7. **Festivaalit**: järjestä skriptin "uudet yhteydet" (artisti esiintyy,
   mutta sitä ei ole nostettu tältä festivaalilta) mukaan, painota vahvoja
   linjoja ja artistilistan kärkeä (esim. kaikkien aikojen suosikki).
   Enintään 6 festivaalia; päivät ja olennainen lipputieto kortista.
   Huom: mukana vain festivaalit, joilla on kortti (`festivaalit/*.md`).
8. **Tallenna** `ehdotukset/<pvm>.md` (malli `ehdotukset/2026-12-12.md`)
   ja näytä sama tiiviisti keskustelussa.

## Reaktiot (käyttäjän vastauksen jälkeen)

Käyttäjä vastaa vapaamuotoisesti ("1 kyllä, 2 ehkä, 3 ei, liian raskas").

- Kirjaa reaktiot tiedoston loppuun (osio "Reaktiot").
- **kyllä**: artistilistaan (`Lähde` = ehdotus) ja ehdota `/valitut`.
- **ehkä**: artistilistan "Ehkä"-osioon.
- **ei**: artistilistan "Ehdotettu, mutta ei valittu" -osioon perusteen
  kanssa. Peruste on vahvin signaali.
- **festivaali kiinnostaa**: ehdota festivaalikortin päivitystä.
- Reagoimatta jäänyt ei ole hylkäys: älä kirjaa sitä minnekään.
- Lisää osumatarkkuus `data/makuprofiili.md`:n loppuun (ehdotettu / osui,
  vahvat ja mahdolliset erikseen). Jos sama linja menee toistuvasti ohi tai
  osuu, ehdota profiilin korjausta käyttäjälle ennen kirjoittamista.
