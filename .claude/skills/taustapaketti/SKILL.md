---
name: taustapaketti
description: Kokoaa artistista taustapaketin uutiskirjettä ja somea varten (perustiedot, muutokset, live-arviot, lyhyet nostot, lähteet). Käytä, kun käyttäjä pyytää taustapakettia, biota tai taustatietoja artistista tai keikkalistalta valitusta keikasta.
---

# Taustapaketti

Käyttäjä valitsee keikkalistalta 2–10 keikkaa ja kirjoittaa niistä sisältöä.
Paketti on **muistiinpano käyttäjälle**, ei julkaistava teksti: lopullinen
analyysi ja tutkimus jäävät käyttäjälle. Esimerkki hyväksytystä tasosta:
`taustat/nubiyan-twist.md`.

**Tiivis paketti (käyttäjän päätös 15.12.2026):** paketti palvelee
ensisijaisesti nostokorttia. Tärkeintä on kolme asiaa: **muutokset ja
erityispiirteet**, **Livenä lyhyesti** ja **tämän keikan erityispiirteet**
(miksi juuri tämä keikka). Muu tieto lyhyesti. Tavoitepituus noin 80–110
riviä. Laaja versio on arkistossa `muistiinpanot/arkisto/taustapaketti-laaja.md`.

**Hakujen katkaisu:** enintään kaksi hakua per aihe, jos ne eivät tuota
mitään (esim. tuoreet arviot, kiertuepäivät). Kirjaa puute "Mitä ei saatu"
-kohtaan ja siirry eteenpäin.

## Työvaihe

1. **Keikan tiedot omasta datasta**: hae keikka keikkalista.fi:n datasta
   (`keikkahaku.py`: `jsonld_keikat`, `lisatiedot`): aika, venue, hinta,
   loppuunmyynti, järjestäjän kuvaus. **Artistin muut tulevat
   keikat** (kiertueen päivät) myös omasta datasta:
   `grep -i <artisti> data/nahdyt.json`. Menneitä keikkoja ei etsitä.
   Keikkalista.fi:stä voi puuttua keikkoja (esim. Lippu.fi:n myymiä), joten
   tarkista kiertue myös artistin ja venuen sivuilta.
2. **Viralliset linkit ensin artistin omalta sivulta**: Spotify, YouTube,
   Instagram ym. löytyvät yleensä etusivun linkeistä
   (`curl -sL ... | grep -o 'open.spotify.com/artist/[A-Za-z0-9]*'`).
   **Tunnista oikea artisti** MusicBrainzista (varalla ja jäsenten,
   albumien ja kotipaikan tarkistukseen; jos ei vastaa kahdella yrityksellä,
   käytä Wikipediaa ja virallista sivua) (`musicbrainz.org/ws/2/artist/?query=...&fmt=json`,
   sitten `?inc=url-rels+artist-rels+release-groups`): kotipaikka, jäsenet,
   albumit, viralliset linkit. Varo samannimisiä artisteja.
   MusicBrainz ja Commonsin API rajoittavat tahtia: pidä pyyntöjen välissä
   vähintään 1 s tauko (`sleep 1`). Käytä kuvaavaa User-Agentia
   (`keikkahaku-taustatutkimus/1.0 (https://github.com/korpie-maker/keikkahaku)`):
   Wikimedia estää tunnistamattomat haut. Jos Commonsin API vastaa "too many
   requests", käytä HTML-sivuja (ks. `.claude/skills/nosto/SKILL.md`).
   Kuvista tarkista myös, esittääkö kuva **nykyistä kokoonpanoa**.
3. **Perustiedot**: Wikipedia (fi/en/sv, `action=raw`), virallinen sivu.
   Vain se, mitä nostossa tarvitaan: ei sukutaustoja, levy-yhtiöhistoriaa
   tai koko diskografiaa, ellei niillä ole merkitystä tälle keikalle.
4. **Live-arviot**: tavoite 4–6 luettua arviota (synteesiä varten). Hae
   verkosta "<artisti> live review", "how good is <artisti> live" ja suomeksi
   "<artisti> keikka-arvio". Painota tuoreita arvioita (nykyinen kiertue ja
   kokoonpano). Lue arviot itse, älä luota hakutulosten tiivistelmiin.
   **Suomalaiset artistit (käyttäjän linjaus 21.12.)**: hae **ensin**
   kotimaisista musiikkimedioista ("<artisti> keikkaraportti",
   `site:soundi.fi`, `site:rumba.fi`, `site:kaaoszine.fi`) ja Kulttuuritoimituksesta
   (`https://kulttuuritoimitus.fi/?s=<artisti>`, käyttäjän löytö 24.12.); ulkomaisia
   medioita vasta, jos kotimaiset eivät osu. Jos useampi arvio on saman
   kirjoittajan, etsi vielä yksi riippumaton ääni.
5. **Settilistat**: älä avaa setlist.fm:ää (estää aina). Kokoa settitiedot
   live-arvioista; setlist.fm:n hakutuloksen tiivistelmän saa käyttää ⚠️-merkinnällä.
6. **Kuvat** (vain linkit, ei latauksia): etsi **käytettäviä** kuvia, joiden
   käyttöehto löytyy lähteestä.
   - **1 pystykuva** (some, mobiili edellä) ja **1 vaakakuva** (saitti)
     riittää; enemmän vain, jos löytyy helposti. Pystykuvat ensin. Jos
     sopivia ei löydy, kirjaa se (geneeristen kuvien pooli on ratkaisematta).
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

1. **Keikka**: aika, paikka, loppuunmyynti ja sen lähde, sekä **tämän
   keikan erityispiirteet** (juhlakiertue, erikoissetti, vieraat,
   ensimmäinen/viimeinen keikka)
2. **Nostoehdotukset**: 2–3 lyhyttä (1–2 lausetta), sisältöön sopivaa kulmaa
3. **Perustiedot**: lyhyt taulukko (enintään 6 riviä: kotipaikka,
   perustettu, kokoonpano nyt, tyyli, merkittävin tunnustus, levy-yhtiö),
   jokaisella rivillä lähde
4. **Muutokset ja erityispiirteet**: kokoonpano- ja solistivaihdokset, tauot,
   suunnanmuutokset, poikkeukselliset taustat. Käyttäjä pitää näitä erityisen
   arvokkaina tutkimuksen lähtökohtina.
5. **Levytykset**: vain viimeisin julkaisu ja 2–3 merkittävintä
   (läpimurto, palkittu, listaykkönen), yksi rivi kukin
6. **Livenä lyhyesti** (käyttäjän toive 10.12.2026, malli Googlen
   AI-yhteenvedosta): tiivis synteesi kaikista luetuista live-arvioista,
   ennen yksittäisiä arvioita:
   - **Yhden lauseen tuomio**: millainen keikka on (esim. "energinen,
     tanssittava ja yleisöä mukaan vetävä isoa kokoonpanoa").
   - **Mikä erottuu livenä**: 3 kohtaa, kukin yhdellä lauseella, ja perässä
     lähteet ja **kuinka moni arvio mainitsee** (esim. "4/5 arviota").
     Mitä useampi arvio, sitä vahvempi kohta.
   - **Kenelle** (1 lause) ja **varaus** (1 lause, esim. "jamit venyvät,
     studioversioita ei kuulla sellaisenaan"). Varaus vain, jos arvioissa on.
   - **Ajantasaisuus**: jos kokoonpano on muuttunut, kerro, mitkä arviot
     ovat nykyisestä kokoonpanosta. Vanhan kokoonpanon arvioiden teemoja
     (esim. entisen solistin ääni) ei esitetä nykyhetken tietona.
   - **Katso livenä**: 1 linkki tuoreeseen livevideoon (artistin tai
     festivaalin virallinen kanava), vuosi mukaan. Hae YouTubesta myös
     "<artisti> live" ja "<artisti> live <venue/kaupunki>"; pienillä
     kotimaisilla artisteilla livevideot ovat usein yleisön kanavilla.
     Listaa 1–2 tuoreinta kanavan nimen kanssa, vaikka virallista ei olisi.
   Synteesi tehdään itse luetuista arvioista (✅). Hakukoneen tai tekoälyn
   valmis yhteenveto kelpaa vain vihjeeksi lähteistä, ei lähteeksi.
7. **Live-esiintyjänä**: luetut arviot lyhyesti, enintään 2–3 riviä per
   arvio (julkaisu, paikka, päivä, yksi sitaatti), ja toistuvat teemat,
   myös kriittiset huomiot. Ei kokonaisia settilistoja; mainitse vain, jos
   setti liittyy tämän keikan erityispiirteeseen.
8. **Kuvat**: vain käytettävät kuvat, kaksi taulukkoa: **Pysty** ja **Vaaka**.
   Sarakkeet: kuva (linkki), live/promo, vuosi, koko, kuvaaja ja vaadittu
   merkintä (esim. "Kuva: Aki Roukala" tai "CC BY 4.0 / tekijä"), käyttöehto
   ja rajaukset (esim. vain toimituksellinen käyttö, ei mainontaan).
   Jos tavoitemäärä ei täyty, sano se. Lupaa vaativat tai epäselvät kuvat eivät
   kuulu taulukkoon: mainitse ne yhdellä rivillä vinkkinä ("lupa kysyttävä:
   <lähde/kuvaaja>"), älä linkitä.
   **🔒 Vain käyttäjälle** (tarvittaessa): poliittisesti arat aiheet ja
   kohut, joihin törmäät, lähteineen. Ei julkaistavaan tekstiin
   (käyttäjä 22.12.2026).
9. **Mitä ei saatu**: estetyt tai puuttuvat lähteet
10. **Lähteet** linkkeinä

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
- **Suljetut lähteet** (todettu 6 paketin perusteella 10.12.2026, estävät
  joka kerta): **älä yritä avata** setlist.fm, Bandcamp (myös Bandcamp
  Daily), AllMusic, Songkick, lipunmyyjiä (Ticketmaster, lippu.fi, Tiketti:
  lipputiedot hoitaa loppuunmyynti-agentti) eikä maksumuurilehtiä (Kaleva,
  HS, SvD, DN, Aquarium Drunkard). Niiden hakutuloksen tiivistelmää saa
  käyttää ⚠️-merkinnällä. Ei tarvitse luetella "Mitä ei saatu" -kohdassa.
- Jos muu sivu estää (403, 406, Cloudflare, jonotus), älä yritä uudelleen
  äläkä kierrä: siirry seuraavaan lähteeseen ja kirjaa esto "Mitä ei saatu"
  -kohtaan. Uusia toistuvia estoja lisätään yllä olevaan listaan.
