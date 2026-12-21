# Projektin muistiinpanot (Claude lukee tämän automaattisesti)

Tässä on vain nykytila. Tehdyt työt, perustelut ja vanhat suunnitelmat:
`muistiinpanot/historia.md` (lue, kun tarvitset taustaa).

## Työtapa

- Käyttäjä on uusi Claude Coden ja ohjelmoinnin käyttäjä: selitä asiat
  yksinkertaisesti suomeksi, etene vaihe kerrallaan ja tallenna työ GitHubiin.
- **Botti commitoi `main`-haaraan päivittäin**: aloita uusi työ aina tuoreesta
  `main`-haarasta. Generoiduista tiedostoista (`data/nahdyt.json`,
  `lista.html`, `keikat.csv`) otetaan konfliktissa mainin versio.
- **Istunnon lopussa**: näytä käyttäjälle ehdotus kolmessa osassa ennen
  kirjoittamista:
  1. **Nykytilaan**: mitä tässä tiedostossa muuttuu (uudet säännöt, tehdyt
     kohdat pois jatkolistalta, uudet avoimet kysymykset).
  2. **Historiaan**: tehdyt työt ja päätökset perusteluineen
     `muistiinpanot/historia.md`:n alkuun (uusi päivä ylimmäksi).
  3. **Unohdetaan**: vanhentunut tai turha, lyhyt syy kullekin.

  Kirjoita vasta käyttäjän hyväksynnän jälkeen. Tämä tiedosto ei kasva:
  historia ei kuulu tänne. Istunnon muutokset kootaan lopuksi yhteen pull
  requestiin.
- **Työnjako**: käyttäjä päättää kaiken, mikä näkyy ulospäin tai maksaa
  (kuratointi, brändi, julkaisu, raha). Claude päättää tekniset ratkaisut ja
  kertoo ne yhdellä selkokielisellä lauseella; tulos näytetään esikatseluna,
  ei koodina. Kehitys ei saa uppota tekniikkaan.

## Tavoite

Viikoittainen uutiskirje ja some (pari kertaa viikossa) Helsingin, Tampereen
ja Turun keikoista sekä Euroopan festivaaleista. Työnkulku: skripti tuottaa
kaupunkikohtaisen listan → käyttäjä valitsee 2–10 keikkaa → valituista
lipputilanne ja kevyt taustabio. Uudet julkistukset ovat olennainen osa sisältöä.

**Strategia ja toimituslinja: `EDITORIAL_BRIEF.md`** (v0.1, MVP-taso lukittu
21.12.: yleisö, positiointi, persoonallisuus, ääni, AI-ohjeet; lopussa
MVP-päätökset, jotka ohittavat pitkän aikavälin linjaukset). Lue ennen
julkista tekstiä. Vaihe 0 valmis.

Brändi: **Keikat, keikat ja festarit** (Instagram `keikatkeikatjafestarit`,
`keikatkeikatjafestarit.fi` vapaana 14.12., ostamatta). Saitin ja uutiskirjeen
suunnitelma ja **ensimmäisen julkaisun tehtävälista**: `muistiinpanot/saitti.md`
(päivitä tilat istunnon lopussa). Alusta ei ole lopullisesti lukittu.

**Informaatioarkkitehtuuri lukittu 15.12.** (kuvaus `muistiinpanot/saitti.md`):
löytäminen (sisäinen tutka) → kuratointi (käyttäjä: ohita / A / B) →
verifiointi alkuperäislähteestä (kone) → taso A Keikkatutka (kuratoitu lista:
artisti, aika, paikka, linkki) ja taso B Top Picks (nostokortti; saitti,
uutiskirje, some). Tapahtumarivi ja nostokortti erillään; yksi nosto voi
kattaa useita rivejä (esim. kiertue). Nimet suuntaa antavia.

## Keikkahaku

- `keikkahaku.py` hakee keikkalista.fi:stä kaikki tulevat keikat
  kymmenestä kaupungista (Helsinki, Espoo, Vantaa, Tampere, Turku,
  Jyväskylä, Kuopio, Lahti, Joensuu, Pori; 7 viimeistä lisätty 21.12.):
  keikkakortit (`kaikki-gigs`), lisätiedot (genre, hinta, kellonaika,
  loppuunmyynti) sivun Next.js-datasta, esiintyjät JSON-LD:stä. Sivutus
  `/kaupunki/sivu/N` kokonaisina päivinä, loppu tunnistetaan 404:stä.
- `rajaukset.toml`: kovat poistot (laivat, hotellit, kirkot, klassinen,
  karaoke, joulu, opiskelijakonsertit, Rymy-Eetu, John Scott's; 21.12.
  baarit ja pubit sekä käyttäjän nimeämät venuet, poikkeuksina Bar Loose,
  Post Bar, Bar Ö, Henry's Music Bar, Linnabar) ja Helsingin
  kärkivenuet (Korjaamo, Kulttuuritalo, G Livelab, Ääniwalli, Tavastia, On the
  Rocks, Kuudes Linja). Tampereella ja Turulla ei venuerajausta.
- Tulokset: `lista.html` (uudet julkistukset 14 pv kärkivenuet ensin;
  kaupunkilistat 14 pv, Helsinki kärki/muut; myöhemmät uutuudet perässä
  UUSI-merkinnällä), `keikat.csv`, `data/nahdyt.json` (ensimmäinen
  havaintopäivä ja venue).
- `.github/workflows/keikkahaku.yml` ajaa ma ja to 4.17 UTC (21.12. alkaen), commitoi
  `main`-haaraan ja julkaisee Pages-sivun
  (https://korpie-maker.github.io/keikkahaku/, noindex; vaatii julkisen repon).
- Sudenkuopat:
  - JSON-LD:ssä on vain 30 ensimmäistä keikkaa: ei keikkojen lähteeksi.
  - Uutuudet: sama päivä + artisti + venue tai lähes sama osoite perii vanhan
    havaintopäivän; uusi venue, jolta tulee kerralla ≥ `UUSI_LAHDE_RAJA` (3)
    keikkaa, ei ole julkistus. Uuden kaupungin keikat eivät ole julkistuksia
    7 päivään (`data/kaupungit.json`). Jos yksi ajo tuo yli 12 % muistin
    määrästä uusia, lähde laajeni (19.12.: 430 väärää uutuutta). Loki kertoo
    tunnistetut tapaukset.
  - `hae_sivu` yrittää verkko- ja 5xx-virheissä uudelleen (10, 30, 90 s).
  - keikkalista.fi:stä voi puuttua yksittäisiä keikkoja, vaikka venue on
    mukana (VHB Olympia 19.12., Lippu.fi): tutka ei ole kattava.

## Komennot, agentit ja taidot

- `/valitut`: rinnakkain `taustatutkija` (yksi per keikka) ja `loppuunmyynti`,
  yhteenveto `valinnat/<pvm>.md`, peruste riviksi `data/valinnat.csv`:hen.
  Listan ulkopuolinen keikka annetaan venuen linkillä. Jos lipunmyynti ei ole
  alkanut, lipputilannetta ei tarkisteta.
- `/loppuunmyynti`: lipputilanne uudelleen juuri ennen julkaisua.
  lippu.fi ei vastaa automaattisiin hakuihin; lippuosiot näkyvät komennolla
  `node tyokalut/nayta_sivu.js <venuen tapahtumasivu>` (Tiketin värimerkit: vihreä = hyvä tilanne,
  oranssi = hupenevat, punainen = vähissä; käyttäjä vahvisti 15.12.).
- Taustapaketti (`taustat/<artisti>.md`, taito `taustapaketti`): muoto
  hyväksytty (malli `taustat/nubiyan-twist.md`), **tiivis 15.12. alkaen**:
  painopiste muutoksissa, Livenä lyhyesti -osiossa ja keikan
  erityispiirteissä; enintään 2 tuloksetonta hakua per aihe; viralliset
  linkit ensin artistin omalta sivulta. Kotimaisilla artisteilla arviot
  ensin kotimaisista medioista (Soundi, Rumba, Kaaoszine), ulkomaiset vasta
  jos nämä eivät osu. Laaja versio:
  `muistiinpanot/arkisto/taustapaketti-laaja.md`. Kesto kirjataan, kokonaisluvut `mittaukset/taustapaketit.md`.
- `/nosto` (taito `nosto`): `nostot/<pvm>-<artisti>.md`; käyttäjä antaa 1–3
  lauseen kommentin, Claude kirjoittaa erillisen faktaosan (brief 9.6:
  ei keksittyjä mielipiteitä). Ensimmäinen testinosto 21.12.
  (T.Jarva & The Dark Place); käyttäjä lyhensi faktaosaa ja poisti
  epävarmat kohdat. Livevideo: virallinen ensin, yleisön video käy, jos
  laatu riittää (merkintä "yleisön video").
- Festivaalikortti (taito `festivaalikortti`): `festivaalit/<tunnus>.md`.
- `/ehdota` (taito `ehdota`): 5–10 keikkaa makuprofiilin mukaan + festivaalit
  artistilistan osumien mukaan ("uudet yhteydet"), tulos `ehdotukset/<pvm>.md`.
  Esikarsinta `python3 tyokalut/ehdokkaat.py`. Reaktiot artistilistaan.
- Kuvat: käyttövapaat, livekuvat ensin. **1 pysty + 1 vaaka riittää**
  (käyttäjä 12.12.). Vanhan kokoonpanon kuva käy, jos fokuksessa ei ole
  entistä solistia. Kuviin ei käytetä paljon aikaa. Kuvasäännöt
  tarkistetaan vielä kokonaisuutena.
- Verkko: pilviympäristössä rajoittamaton yhteys, taustatyö tehdään täällä.

## Sisältölogiikka

Kortit ovat perusyksikkö: saitti kokoaa ne, uutiskirje poimii viikon nostot,
some tekee lyhyet versiot. Keikkakortti (`nostot/`), festivaalikortti
(`festivaalit/`), artistikortti (`taustat/<artisti>.md`, yksi per artisti,
palvelee keikkoja ja festivaaleja). Puuttuu: yhteinen otsakeosa (tyyppi, pvm,
paikka, tila luonnos/julkaistu/piilotettu, linkit; kentät luonnosteltu
`muistiinpanot/saitti.md`:hen), uutiskirjeen kokoaminen, someversio, saitti.

## Makusilmukka

Signaalit → `data/artistilista.md` → `data/makuprofiili.md` (käyttäjä voi
korjata) → ehdotukset → reaktio takaisin signaaliksi. Signaaleja: valinnat
(`data/valinnat.csv`), festivaalinostot, ohi menneet ehdotukset, "ehkä",
käyttäjän perustelut ja korjaukset (vahvin). Tuntematon nimi ei ole hylkäys.
Ehdotuksissa profiilin pisteytys (vahva / mahdollinen / epätodennäköinen,
3–6 nimeä per lineup, peruste kullekin); osumatarkkuus profiilin loppuun.
Proge ja psykedelia ovat vahva linja. Lineupeja ei käydä systemaattisesti läpi.
Kiinnostus on artistikohtaista: yksittäinen reaktio ei muuta sääntöjä, vaan
kirjataan profiilin "Avoimet havainnot" -osioon ja lukitaan vasta, kun
valinnat vahvistavat sen.

## Festivaalit

`festivaalit/lista.toml`: 87 (37 muu Eurooppa + 50 Suomi). Suomen
festivaalit luokiteltu 21.12. festarihaku.fi:n listalta: **kori 1** (17,
kiinnostavimmat) ja **kori 2** (33); unohdetut eivät ole listalla. Euroopan
kortit ja Flow valmiina (`festivaalit/yhteenveto.md`); Suomen kortteja ei
muuten ole. Uusien Suomen festivaalien päivät festarihausta, tarkistamatta
(festarihaun tiedot ovat lähtöpiste, eivät lähde). Fusion pitää välivuoden
2027.

**Viikkoseuranta** (`tyokalut/festariseuranta.py`, ma 5.41 UTC): vertaa
sivuja (`seuranta`-osoitteet, `selain = true` Playwrightilla) edelliseen
ilman tekoälyä, raportti `festivaalit/seuranta.md`. Muu Eurooppa ja kori 1
joka viikko, kori 2 joka toinen viikko. Käyttäjä valitsee raportista,
Claude päivittää vain ne kortit. Down by the Laituri estää automaattihaun.

**Saitin rakenne** (21.12., `muistiinpanot/saitti.md`): Keikat, Suomen
festarit (festaritutka = kori 1 + 2), Euroopan festariopas (tarkasti
valikoitu, pysyvä esittelysivu + "Tänä vuonna", ei vuosinostoja; vain
käyttäjän valitsemat seuratuista), Uutiskirje.

**Festarinoston elinkaari, Suomi** (MVP, lukittu 21.12.): festivaalirivi (A) →
nosto (B) → merkittävistä muutoksista kortin päivitys + rivi uutiskirjeeseen
→ aikarajat (early birdit) uutiskirjeeseen → uusi nosto vain uudesta
näkökulmasta → festivaalin jälkeen arkistoon, seuraavalle vuodelle uusi
kortti (tunnus vuoden kanssa, esim. `oya-2028`).

## Pysyvät päätökset ja linjaukset

- Rajataan väljästi, järjestetään mieluummin kuin poistetaan. Peräkkäiset
  esitykset yhdelle riville, jokaisen näytöksen loppuunmyynti erikseen.
  Menneet keikat poistuvat listasta ja muistista.
- Somen automaattista lukemista ei rakenneta (käyttöehdot, hauraus).
- Brändi: saitti kotipesä, uutiskirje kerran viikossa (tilaajalista
  arvokkain), some nostoihin. Monetisaatio mukana alusta. Kirjoitetaan
  kerran saitille, muut kanavat ohjaavat sinne.
- Data: keikkalista.fi vain sisäiseen työhön. Julkaistaan nostoja ja omaa
  sisältöä: faktat alkuperäislähteestä, linkki venueen/lipunmyyjään, ei
  keikkalista.fi:n tekstejä eikä kuvia. Ennen julkaisua: käyttöehdot,
  kuvaoikeudet, kaupallisen yhteistyön merkintä, tietosuoja.

## Avoimet kysymykset

- Sisäisen listan yksityistäminen ja toimitus: kun `keikkahaku` muutetaan
  yksityiseksi (saitin suunnitelma), Pages-sivu lakkaa. Miten lista tulee
  käyttäjälle (esim. sähköposti ma ja to, kirjautumissivu)?
- Kerrotaanko lukijalle tekoälyn käytöstä taustatyössä (viimeistään ennen
  julkaisua). Uutiskirjeen festariosion laajuus (ei lukittu).
- keikkalista.fi:n käyttöehdot myös sisäisen tiedonkeruun osalta (brief 5.4).
- Valintojen merkitseminen listalta: kolme vaihtoehtoa (ohita / A / B),
  toteutus korttien tietomallin yhteydessä.
- Geneeristen keikkakuvien pooli, kun sopivaa artistikuvaa ei löydy: mistä
  kuvat ja millä säännöillä niitä käytetään (`kuvat/tunnelmakuvat.md` tyhjä).

## Jatkolista (ei järjestystä)

Ensin: korttien tietomalli. Nostoja tarvitaan 10–20 (valmiina 3
kalibrointiaineistoa: Nubiyan Twist, Von Hertzen Brothers, T.Jarva & The
Dark Place).
Aikasidonnaiset: We Out Here < 500 lippua; Øyan hinnat nousevat joulun
jälkeen; Pukkelpopin myynti helmikuussa.
Uutuuslista: seurataan; päiväkohtainen vaihtelu on normaalia.

- Korttien tietomalli ja otsakeosa (osa saitin vaihetta 1): tapahtumarivi +
  nostokortti, kiertuenosto (yksi kortti, useita rivejä), yhdistetty
  nostokomento (keikka + kommentti → valmis kortti)
- Suomen kori 1: festivaalirivit ja päivien tarkistus virallisilta sivuilta
- Ensimmäinen viikkoseurannan raportti GitHubissa (voi näyttää ylimääräisiä
  muutoksia, koska lähtötilanne haettiin pilviympäristöstä)
- Festivaalipaketti (3–5 kärkiartistia + max 10 riveinä, matkustettavuus)
- Suomen festivaalikortit (ilman kortteja Suomen festivaalit eivät näy
  `/ehdota`-komennon festivaaliosassa)
- Keikkalistan venuerajaus uusiin kaupunkeihin, jos lista tuntuu pitkältä
  (seurataan muutama viikko)
- Tutkan täydentäminen (Ticketmasterin rajapinta, venuekalenterit) ja
  kiertuejulkistusten tunnistus (sama artisti, useita kaupunkeja)
- Lippujen affiliate hyllyllä: vain Ticketmaster (Impact) kattaa Suomen
- Kuvapankkitiedosto (agentuurit, levy-yhtiöt; Nem Agencyn tunnus pyydettävä)
- Myöhemmin: sisältösuunnitelma, julkistuskanavat (sähköpostitili, RSS)

## Tekniset huomiot

- Python 3.11+, vain standardikirjasto. Poikkeus: saitti saa käyttää
  Markdown- ja Jinja2-kirjastoja.
- Testaa välimuistiin haetuilla sivuilla, ettei sivustoa kuormiteta turhaan.
