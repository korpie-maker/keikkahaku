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
6. **Kuvat** (vain linkit, ei latauksia): etsi **käytettäviä** kuvia, joiden
   käyttöehto löytyy lähteestä.
   - **Tavoite: 2–3 pystykuvaa** (some, mobiili edellä) ja **1–2 vaakakuvaa**
     (saitti). Pystykuvat ensin.
   - **Livekuvat ensin**, staattiset promokuvat vain, jos käytettäviä
     livekuvia ei löydy. Tuoreet ennen vanhoja (nykyinen kokoonpano).
   - Lähteet tässä järjestyksessä:
     - Wikimedia Commons (livekuvia usein; lisenssi, tekijä ja koko
       tiedostosivulta; hae myös artistin kategoria "Category:<artisti>")
     - keikkamyyntiagentuurin tai levy-yhtiön kuvapankki / press-sivu
       (esim. Fullsteam Media), venuen tai promoottorin lehdistösivu
   - Selvitä kuvan koko ja suunta (leveys × korkeus): pysty = korkeus >
     leveys. Jos käytettäviä pystykuvia ei ole, mainitse vaakakuva, josta voi
     rajata pystykuvan, ja kerro, salliiko lisenssi muokkauksen (CC BY ja CC
     BY-SA sallivat; lehdistökuvien ehdot vaihtelevat).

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
7. **Kuvat**: vain käytettävät kuvat, kaksi taulukkoa: **Pysty** ja **Vaaka**.
   Sarakkeet: kuva (linkki), live/promo, vuosi, koko, kuvaaja ja vaadittu
   merkintä (esim. "Kuva: Aki Roukala" tai "CC BY 4.0 / tekijä"), käyttöehto
   ja rajaukset (esim. vain toimituksellinen käyttö, ei mainontaan).
   Jos tavoitemäärä ei täyty, sano se. Lupaa vaativat tai epäselvät kuvat eivät
   kuulu taulukkoon: mainitse ne yhdellä rivillä vinkkinä ("lupa kysyttävä:
   <lähde/kuvaaja>"), älä linkitä.
8. **Mitä ei saatu**: estetyt tai puuttuvat lähteet
9. **Lähteet** linkkeinä

## Säännöt

- Merkitse jokainen tieto: ✅ tarkistettu lähteestä · ⚠️ vain hakutuloksen
  tiivistelmä tai epävarma. Älä keksi mitään. Jos tietoa ei saatu, sano se.
- Sitaatit lyhyitä (alle ~25 sanaa) ja lähteellä merkittyjä. Ei kopioitua tekstiä.
- Merkitse ristiriidat lähteiden välillä.
- Kirjoita suomeksi, tiiviisti.
- Kuvista vain linkit: älä lataa kuvia repoon. Listaa kuva vain, jos
  käyttöehto löytyy lähteestä. Ei fanikuvia, kuvapalveluita, somejulkaisuja,
  medioiden omia kuvia eikä keikkalista.fi:n kuvia. Huomaa: lehdistökuvan ehdot rajaavat
  usein käytön toimitukselliseen sisältöön, ei mainontaan; kirjaa rajaus.
- Monet sivustot (AllMusic, setlist.fm, Bandcamp, osa medioista) estävät
  automaattiset haut, ja osa medioista on maksumuurin takana: kerro tämä
  "Mitä ei saatu" -kohdassa.
