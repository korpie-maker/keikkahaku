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
   Jos keikkaa ei löydy tai osumia on useita, kysy käyttäjältä ennen jatkamista.
3. **Käynnistä apuagentit rinnakkain samassa viestissä** (Agent-työkalu):
   - yksi `taustatutkija` per keikka (pääartisti; ei lämppäreitä)
   - yksi `loppuunmyynti`-agentti, joka saa kaikki keikat kerralla
   Anna jokaiselle agentille keikan tiedot CSV:stä ja tämän päivän päivämäärä.
   Jos agenttityyppejä ei ole saatavilla (esim. istunto alkoi ennen niiden
   lisäämistä), käytä `general-purpose`-agenttia ja käske sitä lukemaan
   ohjeet tiedostosta `.claude/agents/<nimi>.md`.
4. **Kirjoita yhteenveto** tiedostoon `valinnat/<tämä päivä>.md`:
   - otsikko ja tarkistusaika
   - loppuunmyyntitaulukko sellaisenaan
   - jokaiselle keikalle: linkki taustapakettiin + agentin nostot ja puutteet
5. **Tarkista** jokainen uusi/päivitetty `taustat/*.md` silmäillen: rakenne
   SKILL-ohjeen mukainen, ✅/⚠️-merkinnät mukana, ei keksittyä tietoa.
6. **Tallenna GitHubiin**: commit + push työhaaraan.
7. **Vastaa käyttäjälle lyhyesti**: loppuunmyyntitaulukko + yksi rivi per
   keikka (tärkein nosto tai muutos) + linkit tiedostoihin. Ei koko paketteja.
