---
name: taustapaketti
description: Kokoaa artistista taustapaketin uutiskirjettä ja somea varten (perustiedot, muutokset, live-arviot, lyhyet nostot, lähteet). Käytä, kun käyttäjä pyytää taustapakettia, biota tai taustatietoja artistista tai keikkalistalta valitusta keikasta.
---

# Taustapaketti

Käyttäjä valitsee keikkalistalta 2–10 keikkaa ja kirjoittaa niistä sisältöä.
Paketti on **muistiinpano käyttäjälle**, ei julkaistava teksti: lopullinen
analyysi ja tutkimus jäävät käyttäjälle. Esimerkki hyväksytystä tasosta:
`taustat/nubiyan-twist.md`.

## Työvaihe

1. **Keikan tiedot omasta datasta**: hae keikka keikkalista.fi:n datasta
   (`keikkahaku.py`: `jsonld_keikat`, `lisatiedot`): aika, venue, hinta,
   loppuunmyynti, järjestäjän kuvaus.
2. **Tunnista oikea artisti** MusicBrainzista (`musicbrainz.org/ws/2/artist/?query=...&fmt=json`,
   sitten `?inc=url-rels+artist-rels+release-groups`): kotipaikka, jäsenet,
   albumit, viralliset linkit. Varo samannimisiä artisteja.
3. **Perustiedot**: Wikipedia (fi/en/sv, `action=raw`), virallinen sivu.
4. **Live-arviot**: hae verkosta "<artisti> live review" ja suomeksi
   "<artisti> keikka-arvio". Painota tuoreita arvioita (nykyinen kiertue ja
   kokoonpano). Lue arviot itse, älä luota hakutulosten tiivistelmiin.
5. **Settilistat**: setlist.fm, jos saatavilla.

## Paketin rakenne (tiedosto `taustat/<artisti>.md`)

1. **Keikka**: aika, paikka, loppuunmyynti ja sen lähde
2. **Nostoehdotukset**: 2–3 lyhyttä (1–2 lausetta), sisältöön sopivaa kulmaa
3. **Perustiedot**: taulukko, jossa jokaisella rivillä lähde
4. **Muutokset ja erityispiirteet**: kokoonpano- ja solistivaihdokset, tauot,
   suunnanmuutokset, poikkeukselliset taustat. Käyttäjä pitää näitä erityisen
   arvokkaina tutkimuksen lähtökohtina.
5. **Levytykset**
6. **Live-esiintyjänä**: arviot (julkaisu, paikka, päivämäärä, lyhyet sitaatit)
   ja toistuvat teemat, myös kriittiset huomiot
7. **Mitä ei saatu**: estetyt tai puuttuvat lähteet
8. **Lähteet** linkkeinä

## Säännöt

- Merkitse jokainen tieto: ✅ tarkistettu lähteestä · ⚠️ vain hakutuloksen
  tiivistelmä tai epävarma. Älä keksi mitään. Jos tietoa ei saatu, sano se.
- Sitaatit lyhyitä (alle ~25 sanaa) ja lähteellä merkittyjä. Ei kopioitua tekstiä.
- Merkitse ristiriidat lähteiden välillä.
- Kirjoita suomeksi, tiiviisti.
- Monet sivustot (AllMusic, setlist.fm, Bandcamp, osa medioista) estävät
  automaattiset haut, ja osa medioista on maksumuurin takana: kerro tämä
  "Mitä ei saatu" -kohdassa.
