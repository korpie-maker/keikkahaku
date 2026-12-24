---
name: nosto
description: Tekee valitusta keikasta nostokortin (nostot/<pvm>-<artisti>.md) saitille ja uutiskirjeeseen. Kiinteät kentät (keikka, liput, Spotify, kuva) syntyvät automaattisesti; käyttäjä antaa vain 1–3 lauseen kommentin, Claude kirjoittaa erillisen faktaosan. Käytä, kun käyttäjä kirjoittaa /nosto tai pyytää nostokorttia.
disable-model-invocation: true
---

# /nosto <artisti>

Nostokortti on yhden top pick -keikan julkaisuvalmis tiedosto. Saitti ja
uutiskirje tehdään samasta kortista (kirjoitetaan kerran).

**Työnjako (EDITORIAL_BRIEF.md, MVP 21.12.2026):** käyttäjä kirjoittaa tai
sanelee **1–3 lauseen kommentin** omasta kiinnostuksestaan. Claude tekee
taustatyön, varmentaa faktat ja muodostaa kortin. Kortissa pidetään
**erillään** käyttäjän kommentti ja Clauden **faktaosa** (mistä on kyse,
mikä kiinnostaa, kuuntelusuositus), jotta näkyy, kumpi on kumpaa.
Clauden muokkaukset kommenttiin (selkeytys, kirjoitusvirheet) näytetään
esikatselussa. Säännöt: EDITORIAL_BRIEF.md luku 9.6 (ei keksittyjä
kokemuksia eikä mielipiteitä; epäselvästä kommentista kysytään).
"Miksi nyt" ei ole erillinen pakollinen kenttä.

Mallikortit: `nostot/2026-12-21-t-jarva-the-dark-place.md` (yksi keikka) ja
`nostot/2026-12-15-von-hertzen-brothers.md` (yksi nosto, kaksi keikkaa).

**Ääni**: lue `EDITORIAL_BRIEF.md` (luvut 8–9 ja MVP-päätökset) ennen
kortin kirjoittamista. Faktaosa on konkreettinen ja tiivis (Top Picks
-rekisteri ilman minä-muotoa), ei laatumääreitä eikä luvun 8.11 fraaseja.

## Vaiheet

1. **Lähtötiedot**: taustapaketti `taustat/<artisti>.md` (jos puuttuu, aja
   ensin taustatutkija) ja keikan rivi `keikat.csv`:stä tai
   `data/valinnat.csv`:stä.
2. **Keikka** (✅-tiedot paketista): päivä, ovet/soittoaika, venue,
   kaupunki, hinta, ikäraja, lämppärit, virallinen lippulinkki (venue tai
   lipunmyyjä, ei keikkalista.fi).
3. **Lipputilanne nyt**: tarkista venuen sivulta (`curl` tai
   `node tyokalut/nayta_sivu.js <url>`), kirjaa riville `tila` ja `tarkistettu`
   (Suomen aika). Tilat: julkistettu (ei vielä myynnissä, + `myynti_alkaa`) ·
   myynnissä · vähissä · loppuunmyyty · peruttu · siirretty · vapaa pääsy · tuntematon. Julkaisuteksti tilan mukaan:
   - loppuunmyyty → "Loppuunmyyty" + ovimyynti/jonotus, jos järjestäjä kertoo
   - julkistettu → "Liput myyntiin <pvm klo>"
   Juuri ennen julkaisua tilanne päivitetään `/loppuunmyynti`-komennolla.
4. **Katso livenä**: livevideon linkki paketin "Livenä lyhyesti" -osiosta
   (kiinteä kenttä `video`). Virallinen livevideo ensin (artisti, festivaali,
   venue). Jos sellaista ei ole, yleisön video käy, kun laatu riittää
   antamaan lukijalle käsityksen artistista livenä (käyttäjä 21.12.);
   merkitse esikatseluun "(yleisön video)" ja `video_kuvaus`-kenttään kanava.
5. **Spotify**: artistisivun linkki paketin lähteistä, artistin omalta
   sivulta tai MusicBrainzin url-rels-tiedoista. Varmista, että sivun otsikko on oikea artisti
   (samannimiset artistit!). Vain linkki (upotus ei toimi sähköpostissa).
6. **Kuva**: katso kuvasäännöt alta. Kortissa yksi valittu kuva (tai ei
   kuvaa) + kuvateksti valmiina + tila.
7. **Kommentti**: pyydä käyttäjältä 1–3 lauseen kommentti (jos sitä ei ole
   jo annettu). Tueksi näytä lyhyesti paketin "Livenä lyhyesti" -tuomio ja
   2–4 ✅-faktaa. Valintaperuste `data/valinnat.csv`:ssä on vihje
   kiinnostuksesta, ei kommentti. ⚠️-tietoja ei käytetä.
   Poliittisesti arat aiheet kerrotaan käyttäjälle, ei kirjoiteta korttiin.
8. **Faktaosa**: Claude kirjoittaa 1–3 lausetta: mistä on kyse, mikä
   keikassa on kiinnostavaa (✅-faktat), ja kuuntelusuositus (levy tai
   kappale), jos paketissa on peruste. Ei minä-muotoa, ei mielipiteitä.
9. **Tapahtumarivi**: lisää keikka tiedostoon `tapahtumat/keikat.toml`
   (Suomen festivaali: `tapahtumat/festivaalit.toml`), jos riviä ei vielä
   ole. Kiertueesta yksi rivi per keikka. Päivä, paikka, hinta, linkki ja
   lipputilanne kirjataan **vain riville**, ei korttiin.
10. **Kortti** tiedostoon `nostot/<tämä päivä>-<artisti>.md`: otsake
    (`+++`, TOML), osiot `## Kommentti`, `## Taustoitus` (= faktaosa) ja
    `## Sisäinen (ei julkaista)` (ainekset, kuvavaihtoehdot, muokkaukset
    käyttäjän kommenttiin). Kentät: `muistiinpanot/saitti.md`, "Korttien
    tietomalli". Claude kirjoittaa myös kentät `tiivistelma` (1 lause) ja
    `someteksti` (lyhyt, toimii ilman linkkejä) kommentin ja ✅-faktojen
    pohjalta. Kuva, video ja Spotify saavat puuttua: kortin pitää toimia
    pelkkänä tekstinä.
11. Aja `python3 tyokalut/kortit.py --esikatselu <scratchpad>/esikatselu.html`
    ja lähetä esikatselu käyttäjälle. Kerro erikseen Clauden muokkaukset
    kommenttiin. Commit + push työhaaraan. `julkaisutila = "luonnos"`,
    kunnes käyttäjä itse pyytää julkaisemaan; silloin `julkaistu` ja
    kortin päivä `julkaistu = VVVV-KK-PP`. Rivi nousee tutkalle samalla
    automaattisesti. Hyväksytyt kortit ovat ehdokkaita
    EDITORIAL_BRIEF.md:n lukuun 10 (referenssit), käyttäjä päättää.

## Kuvasäännöt

**Periaate (käyttäjän päätös 10.12.2026): kuvien etsimiseen ei käytetä
paljon aikaa.** Katso vain se, mitä Commonsista ja julkisista kuvapankeista
löytyy nopeasti (enintään muutama haku). Jos sopivaa ei löydy, käytetään
tunnelmakuvaa.

Kuvan tila kortissa:

- **✅ käyttövalmis**: lisenssi tai käyttöehto löytyy lähteestä JA kuva
  esittää nykyistä kokoonpanoa (tai on kokoonpanosta riippumaton, esim.
  sooloartisti).
- **⚠️ vanha kokoonpano**: lisenssi ok, mutta kuva on ajalta ennen
  kokoonpanomuutosta. **Käyttökelpoinen, jos fokuksessa on bändi
  yleisesti** (koko lava, soittimet, tunnelma). **Ei koskaan kuvaa, jossa
  fokuksessa on entinen solisti tai muu lähtenyt keulahahmo.** Käyttäjä
  päättää tapauskohtaisesti; kerro kortissa, kuka kuvassa on fokuksessa.
- **🎛️ tunnelmakuva**: ei sopivaa artistikuvaa → yleinen
  livekeikkatunnelmakuva poolista `kuvat/tunnelmakuvat.md`. Kuvateksti
  ei saa antaa ymmärtää, että kuvassa on artisti.

Lähteet järjestyksessä: Wikimedia Commons (livekuvat) → agentuurin,
levy-yhtiön tai järjestäjän julkinen kuvapankki → tunnelmakuva. Lehdistö-
kuvan voi pyytää järjestäjältä isoihin nostoihin (pohja alla), mutta se ei
ole oletus.
Ei Instagram-, fani-, media- eikä keikkalista.fi:n kuvia.

Tarkista kuva itse (lataa pieni versio scratchpadiin ja katso se): kuka
kuvassa on, onko se livekuva, onko laatu riittävä.

Kirjaa: tiedostosivun linkki, kuvaaja, lisenssi + lisenssin linkki, vuosi
ja paikka, koko ja suunta (pysty/vaaka). **Kuvateksti valmiiksi**, esim.
"Kuva: Conall / CC BY 2.0 (Doune the Rabbit Hole 2022)". Rajatusta
kuvasta lisää "muokattu". CC BY-SA: muokattu kuva samalla lisenssillä.
Lehdistökuvat: yleensä vain toimitukselliseen käyttöön, ei mainontaan.

Kuva tallennetaan julkaisuvaiheessa omalle alustalle, ei linkitetä
suoraan toiselta sivulta.

**Commonsin haku**: käytä kuvaavaa User-Agentia
(`keikkahaku-taustatutkimus/1.0 (https://github.com/korpie-maker/keikkahaku)`).
Jos API vastaa "too many requests", käytä tavallisia HTML-sivuja:
`commons.wikimedia.org/wiki/Category:<Artisti>`,
`commons.wikimedia.org/w/index.php?search="<artisti>"&ns6=1` ja
tiedostosivut (`/wiki/File:...`), joilla on päiväys, tekijä, lisenssi ja koko.

**Lehdistökuvapyynnön pohja** (käyttäjä lähettää itse):

> Hei! Teen suomenkielistä keikkauutiskirjettä ja nostan <artisti>-keikan
> (<pvm>, <venue>). Olisiko teillä käyttöön lehdistökuvaa nykyisestä
> kokoonpanosta ja tieto kuvaajasta ja käyttöehdoista? Kiitos!
