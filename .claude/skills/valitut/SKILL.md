---
name: valitut
description: Käsittelee käyttäjän listalta valitsemat keikat (2–10) - taustapaketit ja loppuunmyyntitarkistus apuagenteilla rinnakkain, yhteenveto tiedostoon valinnat/. Käytä, kun käyttäjä kirjoittaa /valitut tai antaa viikon valitut keikat.
disable-model-invocation: true
---

# /valitut

Käyttäjä antaa valitut keikat vapaamuotoisesti (esim. "Dungen 9.12.,
Havukruunu 12.12.") tai listasivun "Kopioi valitut" -napin tuloksena.

## Vaiheet

1. **Aloita tuoreesta mainista**: `git fetch origin main` ja varmista, että
   työhaara on mainin päällä (botti commitoi mainiin päivittäin).
2. **Tunnista keikat** tiedostosta `keikat.csv` (artisti + päivämäärä).
   Poimi: artisti, tapahtuma, päivä, klo, venue, kaupunki, linkki.
   `keikat.csv` sisältää vain listan keikat (seuraavat 14 pv + uudet
   julkistukset). **Jos keikkaa ei ole siellä** (kauempana tulevaisuudessa,
   rajattu pois tai tuore julkistus, jota keikkalista.fi ei vielä tunne):
   - käytä käyttäjän antamia tietoja ja linkkiä (esim. venuen tai promoottorin
     tiedote), muuten etsi keikka keikkalista.fi:stä, venuen sivulta tai
     verkkohaulla
   - jos artisti, päivä ja venue eivät selviä varmasti, kysy käyttäjältä
   - merkitse yhteenvetoon lähde ("ei listalla, lähde: ...")
   Jos osumia on useita, kysy käyttäjältä ennen jatkamista.
3. **Käynnistä apuagentit rinnakkain samassa viestissä** (Agent-työkalu):
   - yksi `taustatutkija` per keikka (pääartisti; ei lämppäreitä)
   - yksi `loppuunmyynti`-agentti, joka saa kaikki keikat kerralla.
     **Jätä agentilta pois keikat, joiden lipunmyynti ei ole vielä alkanut**
     (selviää jo vaiheessa 2 venuen tai lipunmyyjän sivulta, esim. "Myyntiin
     pe 11.12. klo 11"). Kirjaa niille yhteenvetoon tilaksi
     **EI VIELÄ MYYNNISSÄ** + myynnin alkamisaika (ja mahdolliset
     ennakkomyynnit) + lähde. Jos kaikki keikat ovat tällaisia, agenttia ei
     käynnistetä lainkaan. (Käyttäjän päätös 8.12.2026, DJ Shadow.)
   Anna jokaiselle agentille keikan tiedot CSV:stä ja tämän päivän päivämäärä.
   Jos agenttityyppejä ei ole saatavilla (esim. istunto alkoi ennen niiden
   lisäämistä), käytä `general-purpose`-agenttia ja käske sitä lukemaan
   ohjeet tiedostosta `.claude/agents/<nimi>.md`.
4. **Kysy perusteet agenttien työskennellessä** (palautesilmukka, käyttäjän
   päätös 10.12.2026): heti agenttien käynnistämisen jälkeen kysy yhdellä
   viestillä, miksi kukin keikka valittiin, yksi lyhyt rivi per keikka
   (esim. "uusi levy", "ensimmäinen Suomen-keikka", "kokoonpano vaihtunut",
   "oma suosikki"). Vapaaehtoinen: tyhjä vastaus on ok. Jos käyttäjä antoi
   perusteet jo valintojen yhteydessä, älä kysy uudelleen.
5. **Kirjaa valinnat** tiedostoon `data/valinnat.csv` (lisää rivit loppuun,
   UTF-8 BOM:lla, `csv`-moduulilla). Sarakkeet:
   - `valintapaiva` (tänään), `keikka_pvm`, `artisti` (pääartisti),
     `keikka` (koko kokoonpano), `venue`, `kaupunki`, `genre`
     (keikkalista.fi:n; listan ulkopuolisille paketin perusteella tai tyhjä)
   - `listalla`: kyllä/ei, `osio`: `keikat.csv`:n osio (kärki, muut,
     uusi julkistus...) tai tyhjä
   - `lipputilanne`: agentin tulos valintahetkellä (myynnissä, vähissä,
     loppuunmyyty, ei vielä myynnissä)
   - `peruste`: käyttäjän rivi sellaisenaan, `lahde`: linkki,
     `taustapaketti`: polku
   Valitsematta jätetyt keikat saadaan myöhemmin GitHubin historiasta
   (`keikat.csv` valintapäivänä), niitä ei kirjata erikseen.
6. **Kirjoita yhteenveto** tiedostoon `valinnat/<tämä päivä>.md`:
   - otsikko ja tarkistusaika
   - loppuunmyyntitaulukko sellaisenaan
   - jokaiselle keikalle: linkki taustapakettiin + agentin nostot ja puutteet
7. **Tarkista** jokainen uusi/päivitetty `taustat/*.md` silmäillen: rakenne
   SKILL-ohjeen mukainen, ✅/⚠️-merkinnät mukana, ei keksittyä tietoa.
8. **Kirjaa ajankäyttö**: lisää jokaisesta taustatutkija-ajosta rivi
   tiedostoon `mittaukset/taustapaketit.md` (kesto, työkalukutsut ja tokenit
   agentin valmistumisilmoituksesta, hitain vaihe paketin `Työn kesto`
   -osiosta).
9. **Tallenna GitHubiin**: commit + push työhaaraan.
10. **Vastaa käyttäjälle lyhyesti**: loppuunmyyntitaulukko + yksi rivi per
   keikka (tärkein nosto tai muutos) + linkit tiedostoihin. Ei koko paketteja.
