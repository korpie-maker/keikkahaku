# Projektin muistiinpanot (Claude lukee tämän automaattisesti)

Käyttäjä on uusi Claude Coden ja ohjelmoinnin käyttäjä: selitä asiat
yksinkertaisesti suomeksi, etene vaihe kerrallaan ja tallenna työ GitHubiin.

## Tavoite

Käyttäjä tekee **viikoittaista uutiskirjettä ja somesisältöä** (some pari kertaa
viikossa) Helsingin, Tampereen ja Turun keikkatarjonnasta. Työnkulku:

1. Skripti tuottaa kuratoidun, kaupunkikohtaisen listan (2–3 kertaa viikossa).
2. Käyttäjä valitsee listalta 2–10 kiinnostavinta keikkaa.
3. Valituista tarvitaan **loppuunmyyntitieto** ja **kevyt taustabio artistista**.

Uudet keikkajulkistukset ovat olennainen osa sisältöä.

## Nykytila

- `keikkahaku.py` hakee keikkalista.fi:stä kaikki tulevat keikat. Keikat luetaan
  sivun keikkakorteista (`kaikki-gigs`), lisätiedot (genre, hinta, kellonaika,
  loppuunmyynti) sivun sisäisestä Next.js-datasta ja esiintyjät JSON-LD:stä.
  **Huom (korjattu 8.12.2026):** JSON-LD:ssä on vain 30 ensimmäistä keikkaa,
  vaikka sivulla on jopa 70+; sitä ei saa käyttää keikkojen lähteenä.
  Sivutus `/kaupunki/sivu/N` kokonaisina päivinä, loppu tunnistetaan 404:stä.
- `rajaukset.toml`: kovat poistot (laivat, hotellit, kirkot, klassinen, karaoke, joulu,
  opiskelijakonsertit, Rymy-Eetu, John Scott's) ja Helsingin kärkivenuet
  (Korjaamo, Kulttuuritalo, G Livelab, Ääniwalli, Tavastia, On the Rocks,
  Kuudes Linja). Tampereella ja Turulla ei venuerajausta.
- Tulokset: `lista.html` (uudet julkistukset seuraavalle 14 pv:lle kärkivenuet
  ensin; kaupunkilistat seuraavat 14 pv, Helsinki kärki/muut, ja niiden perässä
  myöhemmät uudet julkistukset UUSI-merkinnällä), `keikat.csv`, `data/nahdyt.json` (ensimmäinen havaintopäivä).
- `.github/workflows/keikkahaku.yml` ajaa haun joka aamu (4.17 UTC), commitoi
  tulokset `main`-haaraan ja julkaisee `lista.html`:n GitHub Pages -sivuna
  (https://korpie-maker.github.io/keikkahaku/). Pages vaatii julkisen repon
  ilmaisella tilillä; sivulla on noindex-merkintä.
- **Botti commitoi `main`-haaraan päivittäin**: aloita uusi työ aina tuoreesta
  `main`-haarasta, ja varo konflikteja tiedostoissa `data/nahdyt.json`,
  `lista.html` ja `keikat.csv` (ne ovat generoituja, ota niistä mainin versio).

## Sisältölogiikka (sovittu 11.12.2026)

Kortit ovat sisällön perusyksikkö. Saitti kokoaa kortit, uutiskirje poimii
niistä viikon nostot ja some tekee niistä lyhyet versiot.

- **Keikkakortti**: valittu keikka → `/nosto` → `nostot/<pvm>-<artisti>.md`.
- **Festivaalikortti**: valittu festivaali → `festivaalit/<tunnus>.md`.
- **Artistikortti**: yksi per artisti, `taustat/<artisti>.md`; sama kortti
  palvelee keikkoja ja festivaaleja (festivaaliartistin kortti suunniteltu).
- Puuttuu: yhteinen otsakeosa kortteihin (tyyppi, pvm, paikka, tila
  luonnos/valmis/julkaistu, linkit), uutiskirjeen kokoaminen, someversio,
  saitti. Otsakeosa ensin, koska muut nojaavat siihen.

## Makusilmukka (sovittu 11.12.2026)

Signaalit → `data/artistilista.md` → `data/makuprofiili.md` (käyttäjä voi
korjata) → ehdotukset → käyttäjän reaktio takaisin signaaliksi.

- Signaalit: valitut keikat (`data/valinnat.csv`, peruste), festivaalien
  lineupeista nostetut, ehdotetut mutta ohi menneet, "ehkä"-merkinnät,
  käyttäjän perustelut ja korjaukset (vahvin signaali). Tuntematon nimi ei
  ole hylkäys.
- **Makuprofiili v1 tehty 11.12.**: 73 nostoa 12 festivaalista + valinnat.
  Testattu 4 lineupiin: 10/15 osui (vahvat 5/6). Käyttäjän korjaus: proge
  ja psykedelia ovat vahva linja (Pink Floyd, VOLA).
- Ehdotuksissa käytetään profiilin pisteytysohjetta (vahva / mahdollinen /
  epätodennäköinen, 3–6 nimeä per lineup, peruste kullekin). Festivaalikortti-
  taito käyttää profiilia. Osumatarkkuus kirjataan profiilin loppuun.
- Lineupeja ei käydä enää systemaattisesti läpi (käyttäjä 12.12.): profiili
  tarkentuu matkan varrella. Myöhemmin: `/ehdota` keikkalistalle.

## Tehdyt päätökset

- Rajataan väljästi: kattavuus on tärkeämpää kuin tiukka karsinta, koska genret
  ovat epämääräisiä ja uusia venueita syntyy. Järjestetään mieluummin kuin poistetaan.
- Peräkkäiset esitykset yhdistetään yhdelle riville, mutta jokaisen näytöksen
  loppuunmyynti näkyy erikseen.
- Menneet keikat poistuvat listasta ja muistista.
- Somen automaattista lukemista ei rakenneta (käyttöehdot, hauraus).

## Suunta: esitystapa ja brändi (keskusteltu 7.12.2026)

- Yleisö: suomenkieliset livemusiikista kiinnostuneet. Harrastus, mutta
  **monetisaatio ja brändi mukana alusta asti**.
- Malli: **saitti on kotipesä** (poiminnat, kuratoitu lista, Euroopan
  festivaalit, arkisto), **uutiskirje** kerran viikossa (oma tilaajalista on
  arvokkain omaisuus), **some** nostoihin ja uusien lukijoiden hankintaan.
  Kirjoitetaan kerran saitille, muut kanavat ohjaavat sinne.
- Nykyinen GitHub Pages -lista on käyttäjän työkalu; julkinen saitti erikseen.
- Ennen julkaisua: keikkalista.fi:n käyttöehdot (kriittinen, jos kaupallinen),
  kuvien oikeudet, kaupallisen yhteistyön merkintä, tietosuoja tilaajalistalle.
- Festivaaleille sama agenttimalli (festivaalitutkija) myöhemmin.
- **Data ja julkaisu (7.12.2026)**: keikkalista.fi pysyy pohjadatana sisäiseen
  työhön. LinkedEvents ei kata klubiskeneä, ja omat venuelukijat (73 venueta /
  14 pv) olisivat liian raskaita. Julkaistaan vain nostoja ja omaa sisältöä:
  faktat tarkistettuna alkuperäislähteestä, linkki venueen/lipunmyyjään, ei
  keikkalista.fi:n tekstejä eikä kuvia. Kuratoitu lista saitille vasta
  myöhemmin, ja silloin luvalla (keikkalista.fi:n ehdot, kohta 4).
  Huom: nykyinen `lista.html` + `keikat.csv` ovat julkisessa reposta ja
  Pages-sivulla, eli teknisesti julkinen kopio koosteesta (ratkaistava).

## Avoimet kysymykset

- **Toimitustapa**: verkkosivu (GitHub Pages) on käytössä. Tarvitaanko lisäksi
  sähköposti (esim. ma ja to)? Jos kuratoinnin pitää olla yksityistä, yksi
  vaihtoehto (Clauden ehdotus, ei sovittu) on Cloudflare Pages yksityisestä reposta.
- **Valintojen tekotapa**: miten käyttäjä merkitsee 2–10 valittua (tunnisteet,
  valintaruudut, taulukko)?
- Listan hienosäätö myöhemmin (käyttäjä: "lista on ok tässä vaiheessa").

## Seuraavat askeleet

1. ✅ Päivittäinen ajo ja Pages-sivu toimivat (tarkistettu 7.12.2026).
   ✅ Apuagentit rakennettu ja testattu 7.12. (Dungen, Havukruunu, Nubiyan Twist):
   `/valitut` ajaa rinnakkain `taustatutkija`-agentit (yksi per keikka) ja
   `loppuunmyynti`-agentin, yhteenveto tiedostoon `valinnat/<pvm>.md`.
   `/loppuunmyynti` tarkistaa lipputilanteen uudelleen ennen julkaisua.
   Huom: lippu.fi ei vastaa automaattisiin hakuihin. Lippuosiot latautuvat
   vasta selaimessa: `node tyokalut/nayta_sivu.js <venuen tapahtumasivu>`
   (Playwright) näyttää hinnat ja Tiketin värimerkit (vihreä = myynnissä).
   Keikat, jotka eivät ole listalla (tuoreet julkistukset), annetaan
   `/valitut`-komennolle linkin kanssa (testattu: Ursus Factory 555).
2. Valintojen merkitseminen listalta.
3. ✅ Lipputilanne tarkistetaan kahdesti (käyttäjän päätös 7.12.): kerran
   `/valitut`-ajossa (alkutilanne) ja uudelleen erikseen `/loppuunmyynti`-
   komennolla juuri ennen julkaisua (kaikki tai nimetyt keikat).
4. Valituille: taustapaketti. **Muoto on testattu ja hyväksytty**
   (`taustat/nubiyan-twist.md`); työtapa on taidossa
   `.claude/skills/taustapaketti/SKILL.md`. Käyttäjä: "tämä taso on toimiva,
   lopullinen analyysi ja tutkimus jää minulle". Muutokset ja erityispiirteet
   (esim. vaihtuneet solistit) ovat erityisen arvokkaita.
   Verkko: pilviympäristössä "keikkahaku" on rajoittamaton verkkoyhteys
   (käyttäjän päätös), joten taustatyö tehdään tässä projektissa.

**Tehty 8.12.2026:**

- Korjattu iso hakuvirhe: noin puolet keikoista puuttui (JSON-LD:n 30 keikan
  raja, ks. Nykytila). 8.12. virheellisesti uusiksi merkityt keikat
  merkitty vanhoiksi; uutuuslista on luotettava 9.12. alkaen.
- Uudet julkistukset -osio rajattu seuraaviin 14 päivään (kärkivenuet
  ensin); myöhemmät uutuudet kaupunkilistoissa UUSI-merkinnällä.
- `/valitut` testattu listan ulkopuoliselle tuoreelle julkistukselle
  (DJ Shadow, Allas Live 19.7.2027): toimii venuen linkillä. Uusi sääntö:
  jos lipunmyynti ei ole alkanut, lipputilanneagenttia ei ajeta.
- **Ajankäytön mittaus**: taustatutkija kirjaa vaiheiden keston paketin
  loppuun (`## Työn kesto`), kokonaisluvut tiedostoon
  `mittaukset/taustapaketit.md`. Tavoite: hahmottaa, mihin aikaa kuluu, ja
  tehostaa prosessia. Analysoidaan, kun mittauksia on muutamasta paketista.

**Tehty 10.12.2026:**

- Aamuajo kaatui 10.12. keikkalista.fi:n aikakatkaisuun. `hae_sivu` yrittää
  nyt tilapäisten verkkovirheiden ja 5xx-virheiden jälkeen uudelleen
  (tauot 10, 30 ja 90 s).
- Taustapaketti-taito: suljettu toistuvasti estävät lähteet pois (setlist.fm,
  Bandcamp, AllMusic, Songkick, lipunmyyjät, maksumuurilehdet), 1 s tauko
  MusicBrainz/Commons-pyyntöihin. Ensimmäinen vaihemittaus: Psychonaut.
- **Palautesilmukka, vaihe 1**: valinnat kirjataan `data/valinnat.csv`:hen
  (`/valitut` kysyy yhden rivin perusteen). Valitsematta jätetyt saadaan
  `keikat.csv`:n git-historiasta. Vaihe 2 (makuprofiili
  `data/makuprofiili.md`, jota käyttäjä voi korjata) ja vaihe 3 (`/ehdota`)
  kun valintoja on n. 20–30. Myöhemmin myös yleisön reaktiot.
- **Nostokortti** (`/nosto`, taito `.claude/skills/nosto/SKILL.md`):
  yksi top pick = `nostot/<pvm>-<artisti>.md`, josta tehdään saitti ja
  uutiskirje. Käyttäjä kirjoittaa vain tiiviin kuvauksen ja "miksi juuri
  nyt"; keikka, liput, Spotify ja kuva syntyvät taustalla. Testi: Nubiyan
  Twist. **Kuvahaaste**: käyttövapaat kuvat ovat usein vanhasta
  kokoonpanosta. Käyttäjän sääntö: vanhan kokoonpanon kuva käy, jos
  fokuksessa ei ole entistä solistia; kuviin ei käytetä paljon aikaa,
  varalla tunnelmakuvapooli `kuvat/tunnelmakuvat.md`.
- **Festivaalit (toinen kivijalka)**: kuratoinnin yksikkö on festivaali.
  Siemenlista `festivaalit/lista.toml` (13 käyttäjän valitsemaa Euroopasta
  + kaikki suomalaiset, yht. 34). Kortti `festivaalit/<tunnus>.md`, taito
  `.claude/skills/festivaalikortti/SKILL.md`, malli: Flow 2027.
  Suunnitelma: 1) siemenlista + kortit, 2) artistilista
  (`data/artistilista.md`) + makuosumat, 3) viikkoseuranta (skripti
  huomaa muutokset, agentti päivittää vain muuttuneet), 4) festivaalipaketti
  (3–5 kärkiartistia kevyellä paketilla + max 10 yhdellä rivillä,
  matkustettavuus Suomesta), 5) samankaltaiset artistit pisteytykseen.
  Julkistusaallot ja lipunhinnat samalle aikajanalle.
  Lista nyt 43 (23 Eurooppa + 20 Suomi). Kortit tehty 10.12.: kaikki 23
  Euroopan + Flow; yhteenveto `festivaalit/yhteenveto.md`. Suomen kortit tekemättä.
  Avoinna: käyttäjän kuvasta 9 festivaalia lisättäväksi (Pitchfork Paris/London,
  End of the Road, Release Athens, EJEKT, Green Man, FIB, Cruïlla, Fusion).
  **Artistilista aloitettu** `data/artistilista.md`: valinnat + käyttäjän
  BBK-nostot (13); myös ehdotetut mutta nostamatta jääneet (oppimista varten).

**Tehty 11.12.2026:**

- Uutuuslistalle tuli vanhoja keikkoja (11.12. aamulla 95 "uutta", aidosti
  uusia n. 21). Syyt: keikkalista.fi alkoi seurata uusia venueita (koko
  kalenteri kerralla, esim. M/S Victoria 23), toi samoja keikkoja toisesta
  lähteestä eri osoitteella (Foo Fighters, Isac Elliot, Rymy-Eetu) ja
  vaihtoi venuen nimiä osoitteissa (linna-bar -> linnabar). Muisti tunnisti
  keikat vain osoitteesta. Korjaus `paivita_muisti`-funktiossa: sama päivä +
  sama artisti samassa venuessa tai lähes sama osoite perii vanhan
  havaintopäivän; ennen näkemätön venue, jolta tulee kerralla vähintään
  `UUSI_LAHDE_RAJA` (3) keikkaa, ei ole julkistus. Muisti tallentaa nyt myös
  venuen. Skripti tulostaa lokiin tunnistetut tapaukset.
- Hotellit rajataan pois (`hotellit` rajauksissa, venuen nimestä).
- Makuprofiili v1 (ks. Makusilmukka) ja artistilista 73 nostoon.
- Työhaara `claude/stoic-bohr-r0x3wx` (PR #8 yhdistetty 10.12.; tämän päivän
  työt odottavat pull requestia, sisältää uutuuslistan korjauksen).

**Jatka tästä (päivitetty 11.12.2026):**

- Festivaalilista 62 (37 muualla Euroopassa + 25 Suomessa, joista Flow,
  Solstice, Winter Solstice, Festivaali ja Bättre Folk käyttäjän valintoja).
  **Artistihaku** (12.12.): Suomen festivaaleja etsitään artistien kautta
  (esim. missä Arppa, F ja Saimaa esiintyvät); löydöt `lahde = "haku"`
  (Kuopiorock, Koiteli elää). Toista, kun 2027 lineupeja julkaistaan lisää. **Kaikki Euroopan kortit + Flow valmiina** (`festivaalit/yhteenveto.md`). Fusion pitää
  välivuoden 2027. Suomen 24 korttia tekemättä. Huom: Suomen lista on
  Clauden kokoama ("kaikki suomalaiset"), ei käyttäjän valinta; Steelfest ja
  John Smith Rock poistettu 12.12. (eivät relevantteja); käyttäjä
  hyväksyi muut toistaiseksi.
- Kiireelliset (10.12.): Love Supreme early bird päättyy 13.12., We Out
  Here < 500 lippua, Øyan hinnat nousevat joulun jälkeen, Pukkelpopin myynti
  helmikuussa.
- Seuraavat isot työt: viikkoseuranta (skripti + agentti), festivaalipaketti,
  listan yksityistäminen (tapa auki).
- **Tarkista uutuuslista parin päivän datan jälkeen** (sovittu 12.12.): 9.12. ja
  12.12. uusia keikkoja 0, ja 12.12. haussa 1 906 keikkaa, joista käsiteltiin
  1 583 (11.12.: 1 958 → 1 956). Voi olla, ettei keikkalista.fi päivittänyt.
  Lokista näkyy myös, toimiiko 11.12. korjaus ("Jo tunnettu…", "Uusi venue…").
- 11.12. tehty: makuprofiili v1. Seuraavaksi vaihtoehdot: korttien
  otsakeosa (sisältölogiikka), lisää lineupeja makuprofiiliin, Suomen
  festivaalikortit, CLAUDE.md:n tiivistys (historia omaan tiedostoon).

**Seuraavalla kerralla (sovittu 7.12.2026):**

5. **Listan yksityistäminen**: tapa EI ole sovittu. Clauden ehdotus:
   repo yksityiseksi ja `lista.html` Cloudflare Pagesiin Cloudflare Accessin
   taakse. Käyttäjä ei ole hyväksynyt; vaihtoehdot käydään läpi erikseen.
6. **Festivaalikokonaisuus** (Euroopan festivaalit saitille): festivaalitutkija-
   agentti samalla mallilla (esiintyjäjulkistukset, liput, festivaalisivun
   päivitys). Havukruunun agentuuri listasi jo kesän 2027 festareita.
7. **Kuvat**: taustapaketissa vain käytettävät kuvat, livekuvat ensin,
   2–3 pysty + 1–2 vaaka (testattu: Havukruunu). Myöhemmin tiedosto
   agentuurien/levy-yhtiöiden kuvapankeista (esim. Fullsteam Media avoin,
   Nem Agency salasanan takana – tunnus pyydettävä).
8. Myöhemmin: brändin nimi ja verkko-osoite, alustan valinta (Ghost
   ehdolla), sisältösuunnitelma, listasivun valintaruudut.

## Julkistusten nopeus (taustaa)

Julkistukset tulevat usein ensin someen (esim. julkistus ke, liput myyntiin pe).
Käyttäjällä on erillinen sähköpostitili, johon tulevat venueiden, promoottorien
ja lipunmyyjien tiedotteet, mutta se ei ole riittävän nopea eikä kattava.
Keikkalista.fi:n uutuusseuranta täydentää. Mahdollisia lisäkanavia myöhemmin:
sähköpostitilin lukeminen, Ticketmaster Discovery API, venueiden RSS-syötteet.
Kannattaa mitata, mistä kanavasta keikka löytyy ensin.

## Tekniset huomiot

- Python 3.11+, vain standardikirjasto.
- Testaa välimuistiin haetuilla sivuilla, ettei sivustoa kuormiteta turhaan.
- keikkalista.fi:n käyttöehdot kannattaa tarkistaa, jos uutiskirje on julkinen.
