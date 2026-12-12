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
  historia ei kuulu tänne.

## Tavoite

Viikoittainen uutiskirje ja some (pari kertaa viikossa) Helsingin, Tampereen
ja Turun keikoista sekä Euroopan festivaaleista. Työnkulku: skripti tuottaa
kaupunkikohtaisen listan → käyttäjä valitsee 2–10 keikkaa → valituista
lipputilanne ja kevyt taustabio. Uudet julkistukset ovat olennainen osa sisältöä.

## Keikkahaku

- `keikkahaku.py` hakee keikkalista.fi:stä kaikki tulevat keikat:
  keikkakortit (`kaikki-gigs`), lisätiedot (genre, hinta, kellonaika,
  loppuunmyynti) sivun Next.js-datasta, esiintyjät JSON-LD:stä. Sivutus
  `/kaupunki/sivu/N` kokonaisina päivinä, loppu tunnistetaan 404:stä.
- `rajaukset.toml`: kovat poistot (laivat, hotellit, kirkot, klassinen,
  karaoke, joulu, opiskelijakonsertit, Rymy-Eetu, John Scott's) ja Helsingin
  kärkivenuet (Korjaamo, Kulttuuritalo, G Livelab, Ääniwalli, Tavastia, On the
  Rocks, Kuudes Linja). Tampereella ja Turulla ei venuerajausta.
- Tulokset: `lista.html` (uudet julkistukset 14 pv kärkivenuet ensin;
  kaupunkilistat 14 pv, Helsinki kärki/muut; myöhemmät uutuudet perässä
  UUSI-merkinnällä), `keikat.csv`, `data/nahdyt.json` (ensimmäinen
  havaintopäivä ja venue).
- `.github/workflows/keikkahaku.yml` ajaa joka aamu 4.17 UTC, commitoi
  `main`-haaraan ja julkaisee Pages-sivun
  (https://korpie-maker.github.io/keikkahaku/, noindex; vaatii julkisen repon).
- Sudenkuopat:
  - JSON-LD:ssä on vain 30 ensimmäistä keikkaa: ei keikkojen lähteeksi.
  - Uutuudet: sama päivä + artisti + venue tai lähes sama osoite perii vanhan
    havaintopäivän; uusi venue, jolta tulee kerralla ≥ `UUSI_LAHDE_RAJA` (3)
    keikkaa, ei ole julkistus. Loki kertoo tunnistetut tapaukset.
  - `hae_sivu` yrittää verkko- ja 5xx-virheissä uudelleen (10, 30, 90 s).

## Komennot, agentit ja taidot

- `/valitut`: rinnakkain `taustatutkija` (yksi per keikka) ja `loppuunmyynti`,
  yhteenveto `valinnat/<pvm>.md`, peruste riviksi `data/valinnat.csv`:hen.
  Listan ulkopuolinen keikka annetaan venuen linkillä. Jos lipunmyynti ei ole
  alkanut, lipputilannetta ei tarkisteta.
- `/loppuunmyynti`: lipputilanne uudelleen juuri ennen julkaisua.
  lippu.fi ei vastaa automaattisiin hakuihin; lippuosiot näkyvät komennolla
  `node tyokalut/nayta_sivu.js <venuen tapahtumasivu>` (Tiketti: vihreä = myynnissä).
- Taustapaketti (`taustat/<artisti>.md`, taito `taustapaketti`): muoto
  hyväksytty (malli `taustat/nubiyan-twist.md`). Muutokset ja erityispiirteet
  ovat arvokkaimpia. Kesto kirjataan, kokonaisluvut `mittaukset/taustapaketit.md`.
- `/nosto` (taito `nosto`): `nostot/<pvm>-<artisti>.md`; käyttäjä kirjoittaa
  kuvauksen ja "miksi juuri nyt", muu syntyy taustalla.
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
paikka, tila luonnos/valmis/julkaistu, linkit; tehdään ensin), uutiskirjeen
kokoaminen, someversio, saitti.

## Makusilmukka

Signaalit → `data/artistilista.md` → `data/makuprofiili.md` (käyttäjä voi
korjata) → ehdotukset → reaktio takaisin signaaliksi. Signaaleja: valinnat
(`data/valinnat.csv`), festivaalinostot, ohi menneet ehdotukset, "ehkä",
käyttäjän perustelut ja korjaukset (vahvin). Tuntematon nimi ei ole hylkäys.
Ehdotuksissa profiilin pisteytys (vahva / mahdollinen / epätodennäköinen,
3–6 nimeä per lineup, peruste kullekin); osumatarkkuus profiilin loppuun.
Proge ja psykedelia ovat vahva linja. Lineupeja ei käydä systemaattisesti läpi.

## Festivaalit

`festivaalit/lista.toml`: 62 (37 muu Eurooppa + 25 Suomi). Euroopan kortit ja
Flow valmiina (`festivaalit/yhteenveto.md`); Suomen 24 korttia tekemättä.
Suomen lista on Clauden kokoama, käyttäjä hyväksynyt toistaiseksi. Suomen
festivaaleja etsitään myös artistihaulla (`lahde = "haku"`); toista, kun 2027
lineupeja julkaistaan. Fusion pitää välivuoden 2027.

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

- Listan yksityistäminen: `lista.html` ja `keikat.csv` ovat julkisia. Tapa
  sopimatta (Clauden ehdotus: yksityinen repo + Cloudflare Pages/Access).
- Toimitustapa: tarvitaanko Pages-sivun lisäksi sähköposti (esim. ma ja to)?
- Valintojen merkitseminen listalta (tunnisteet, valintaruudut, taulukko)?
- Kootaanko istunnon muutokset yhteen pull requestiin istunnon lopussa?
- Geneeristen keikkakuvien pooli, kun sopivaa artistikuvaa ei löydy: mistä
  kuvat ja millä säännöillä niitä käytetään (`kuvat/tunnelmakuvat.md` tyhjä).

## Jatkolista (ei järjestystä)

Aikasidonnaiset: Love Supreme early bird päättyy 13.12.; We Out Here < 500
lippua; Øyan hinnat nousevat joulun jälkeen; Pukkelpopin myynti helmikuussa.
Tarkista uutuuslista (9.12. ja 12.12. 0 uutta; toimiiko 11.12. korjaus).
Reagoi 12.12. ehdotuksiin (`ehdotukset/2026-12-12.md`); osumatarkkuus profiiliin.

- Korttien otsakeosa
- Viikkoseuranta (skripti huomaa muutokset, agentti päivittää muuttuneet)
- Festivaalipaketti (3–5 kärkiartistia + max 10 riveinä, matkustettavuus)
- Suomen festivaalikortit (ilman kortteja Suomen festivaalit eivät näy
  `/ehdota`-komennon festivaaliosassa)
- Ajankäytön mittausten analyysi, kun paketteja on muutama
- Kuvapankkitiedosto (agentuurit, levy-yhtiöt; Nem Agencyn tunnus pyydettävä)
- Myöhemmin: brändin nimi ja osoite, alusta (Ghost ehdolla),
  sisältösuunnitelma, julkistuskanavat (sähköpostitili, Ticketmaster API, RSS)

## Tekniset huomiot

- Python 3.11+, vain standardikirjasto.
- Testaa välimuistiin haetuilla sivuilla, ettei sivustoa kuormiteta turhaan.
