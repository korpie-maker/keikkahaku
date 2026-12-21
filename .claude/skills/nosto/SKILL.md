---
name: nosto
description: Tekee valitusta keikasta nostokortin (nostot/<pvm>-<artisti>.md) saitille ja uutiskirjeeseen. Kiinteät kentät (keikka, liput, Spotify, kuva) syntyvät automaattisesti; käyttäjä kirjoittaa vain tiiviin kuvauksen ja "miksi juuri nyt". Käytä, kun käyttäjä kirjoittaa /nosto tai pyytää nostokorttia.
disable-model-invocation: true
---

# /nosto <artisti>

Nostokortti on yhden top pick -keikan julkaisuvalmis tiedosto. Saitti ja
uutiskirje tehdään samasta kortista (kirjoitetaan kerran).

**Työnjako (käyttäjän päätös 10.12.2026):** käyttäjä kirjoittaa vain kaksi
tekstiä: **tiivis kuvaus** (2–3 lausetta) ja **miksi juuri nyt** (1 lause).
**"Miksi nyt" ei ole pakollinen** (käyttäjän päätös 15.12.2026): jos
käyttäjä antaa vain kuvauksen, rivi jätetään kortista ja esikatselusta pois.
Pyydä kuvausta; mainitse "miksi nyt" vapaaehtoisena lisänä.
Kaikki muu syntyy taustalla eikä vaadi käyttäjältä mitään. Älä kirjoita
käyttäjän tekstejä valmiiksi: anna niille vain aineksia.

Mallikortti: `nostot/2026-12-10-nubiyan-twist.md`.

**Ääni**: lue `muistiinpanot/konsepti.md` (luvut 8–9) ennen aineksia. Ainekset ovat
konkreettisia kiinnekohtia (miltä kuulostaa, mistä aloittaa kuuntelu, mikä
keikassa on erityistä), eivät laatumääreitä eivätkä käyttäjän puolesta
keksittyjä mielipiteitä.

## Vaiheet

1. **Lähtötiedot**: taustapaketti `taustat/<artisti>.md` (jos puuttuu, aja
   ensin taustatutkija) ja keikan rivi `keikat.csv`:stä tai
   `data/valinnat.csv`:stä.
2. **Keikka** (✅-tiedot paketista): päivä, ovet/soittoaika, venue,
   kaupunki, hinta, ikäraja, lämppärit, virallinen lippulinkki (venue tai
   lipunmyyjä, ei keikkalista.fi).
3. **Lipputilanne nyt**: tarkista venuen sivulta (`curl` tai
   `node tyokalut/nayta_sivu.js <url>`), kirjaa tila ja kellonaika (Suomen
   aika). Tilat: myynnissä · vähissä · loppuunmyyty · ei vielä myynnissä
   (+ myynnin alku). Julkaisuteksti tilan mukaan:
   - loppuunmyyty → "Loppuunmyyty" + ovimyynti/jonotus, jos järjestäjä kertoo
   - ei vielä myynnissä → "Liput myyntiin <pvm klo>"
   Juuri ennen julkaisua tilanne päivitetään `/loppuunmyynti`-komennolla.
4. **Katso livenä**: livevideon linkki paketin "Livenä lyhyesti" -osiosta
   (kiinteä kenttä `video`).
5. **Spotify**: artistisivun linkki paketin lähteistä, artistin omalta
   sivulta tai MusicBrainzin url-rels-tiedoista. Varmista, että sivun otsikko on oikea artisti
   (samannimiset artistit!). Vain linkki (upotus ei toimi sähköpostissa).
6. **Kuva**: katso kuvasäännöt alta. Kortissa yksi valittu kuva (tai ei
   kuvaa) + kuvateksti valmiina + tila.
7. **Ainekset käyttäjän teksteille**: paketin "Livenä lyhyesti" -tuomio ja
   vahvimmat kohdat (eniten arvioissa mainitut) ensin, sitten 3–6 lyhyttä ✅-faktaa paketista,
   jotka sopivat kuvaukseen tai "miksi nyt" -perusteluun (muutokset,
   ensimmäinen keikka, uusi levy, juhlakiertue, viimeinen keikka...).
   Käytä valintaperustetta `data/valinnat.csv`:stä vihjeenä siitä, mikä
   käyttäjää kiinnostaa. ⚠️-tietoja ei aineksiin.
8. Kirjoita kortti tiedostoon `nostot/<tämä päivä>-<artisti>.md` mallin
   mukaan, commit + push työhaaraan, ja näytä käyttäjälle esikatselu +
   pyydä kaksi tekstiä. Kun käyttäjä antaa ne, lisää ne korttiin
   sellaisenaan (korjaa vain kirjoitusvirheet) ja aseta `valmis: kyllä`.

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
