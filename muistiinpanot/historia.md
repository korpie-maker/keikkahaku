# Projektin historia

Tehdyt työt ja päätökset päivittäin, uusin ensin. Teksti on siirretty
CLAUDE.md:stä 12.12.2026 lähes sellaisenaan. CLAUDE.md kertoo nykytilan;
tätä tiedostoa luetaan, kun tarvitaan taustaa tai perusteluja.
Koko CLAUDE.md ennen tiivistystä: git-commit `7dc427c`.

Ylläpito: istunnon lopussa uusi päivä lisätään ylimmäksi.

## 29.12.2026: keikkahaun aukko, julkaisusuunnitelma ja Suomen festarit

- **Hakuvirhe**: maanantain 28.12. listalta puuttuivat Helsingin 1.–2.1. ja
  9.–11.1. Lähteen sivut ovat välimuistissa tunteja, kukin eri-ikäisenä, joten
  vuorokauden vaihduttua yksi sivu toistui ja toinen jäi väliin. Haku käy
  kaupungin nyt uudelleen läpi. Testattu keinotekoisella aineistolla; koeajossa
  29.12. puuttuneet päivät löytyivät ilman uusintaa.
- **Listan lyheneminen** (536 → 187 riviä) oli pääosin normaalia: 19.12. tulleiden
  uutuuksien 7 päivän näyttöaika päättyi.
- **Rajatut keikat pois heti** (käyttäjän toive): seurattavia 2 842 → 2 186, lista
  pysyi samana.
- **Kuvat** Commonsista: Tuomo, Slomosa ja Von Hertzen Brothers.
- **Julkaisusuunnitelma**: tavoitteet 11.1. ja 14.1. Käyttäjä: nostoja ei lukita,
  2–3 nostoa per somejulkaisu, saitille riittävä pohjasisältö ennen julkaisua.
- **beehiiv** valittiin: ilmainen 2 500 tilaajaan, ja käyttäjällä on tili.
  MailerLiten ilmaisraja laski kesäkuussa 2026 250 tilaajaan.
- **Suomen festaritutka**: 43 festivaalin päivät tarkistettu niiden omilta
  sivuilta (Flow oli valmiina). Löytyi myös Bättre Folkin kesäfestivaali.
- **11 festarinostoa** käyttäjän valinnasta: isot kotimaiset festarit, joiden
  ensimmäinen artistikierros on tiedossa, ja Bättre Folk i Fjällen tammikuun
  talvifestarina. Havainto: OLGA ja louna0nline ovat kumpikin viidellä 11:stä.

## 24.12.2026 (jatkoa): kuusi nostoa, tutkarivit ja saitin prototyyppi

- **Kuusi korttia** käyttäjän kommenteista: Young Gun Silver Fox, Vimma, Us,
  Von Hertzen Brothers (vanhasta nostosta), Slomosa ja Scientist.
- **25 tutkariviä tarkistettu** venuen, järjestäjän tai artistin sivulta, 23
  kunnossa (vain Helsinki). Five Finger Death Punch on loppuunmyyty ja Lamb of
  God soittaa samassa konsertissa. Rony Rexin 23.1. ja 6.2. paikkaa ei saatu
  vahvistettua: rivit piilotettiin.
- **Päätökset**: Five Finger Death Punch jää tutkalle loppuunmyytynä, ei
  nostoa. Huora & Lähiöbotox ja Saimaa (tehdään kiertueesta) hyllylle. Usin
  sitaatti ja Scientistin sanamuoto ratkaistaan tekstien viimeistelyssä.
- **Saitin prototyyppi** (`tyokalut/saitti.py`). Clauden ensimmäinen ilme
  (pinkki, punainen, vinyylit) korvattiin käyttäjän Visual Design Guidelines
  v1.1 -ohjeella: kolmirivinen masthead, paperi ja mustesininen, ranneleima ja
  festarirannekkeet. Clauden ratkaisut: nostokorttien kuvat mustesinisinä,
  otsikkofontti Archivo (sama ulkonäkö kaikilla laitteilla).
- **Paikkakuvat**: käyttäjä halusi nähdä kuvat protossa, joten ne otettiin
  YouTube-videoista ilman käyttöoikeutta. Ei GitHubiin eikä julki.
- **Opit**: Wikimedia ja Openverse rajoittavat pilvestä tehtyjä hakuja (429),
  yritetään myöhemmin. Projektin tai käyttäjän osoitetta ei laiteta hakujen
  tunnisteeseen (tapahtui kerran, neljä pyyntöä Wikimedialle).

## 24.12.2026: testikierros 1, yksitoista taustaa ja kolme nostoa

- **Tavoite**: saittia ja työnkulkua testataan oikealla sisällöllä, keikat
  11.1.–28.2.2027.
- **Aikavälilista selaimeen** (`tyokalut/aikavali.py`): kymmenen kaupungin
  keikat, 15 ehdotusta, kiertueet ja A/B-merkinnät. Käyttäjä valitsi 11 nostoa
  (13 keikkaa) ja 25 tutkariviä (`valinnat/2026-12-24.md`).
- **11 taustapakettia ja lipputilanteet**, 3–6 minuuttia kukin. Loppuunmyyty:
  Saimaa 15.1., Huora 26.2. sekä Vesalan ja UMOn iltakonsertit.
- **Arat aiheet** annettiin käyttäjälle erillisenä tiedostona, koska repo on
  julkinen.
- **Hakuvirhe**: lähde toisti yhden Helsinki-sivun ja jätti seuraavan pois,
  joten 16.–19.1. ja 16.–19.3. puuttuivat (65 keikkaa). Löytyi, kun käyttäjä
  huomasi Jimi Tenorin keikan puuttuvan. Haku tunnistaa nyt toiston.
- **Live-arviot**: käyttäjä löysi Kulttuuritoimituksen arvion Jimi Tenor
  Bandista; media lisättiin taustatyön lähteisiin.
- **Kolme ensimmäistä korttia** (Jimi Tenor Band, Tuomo, Vesala & UMO).
  Käyttäjän kommentteja muokattiin vain kevyesti. Uusi tila "vapaa pääsy".

## 22.12.2026 (iltapäivä): Lost Village festarioppaaseen

- **Lost Village** (Englanti, käyttäjän valinta) Øyan mallilla: taustakortti,
  sivun luonnos, tapahtumarivi ja viikkoseuranta. Kulma: hylätyksi kyläksi
  lavastettu metsä ja päiväpainotteinen klubimusiikki; Joy Orbisonin
  "flight fm" syntyi matkalla festivaalille. Vuoden 2027 liput loppuunmyyty.
  Käyttäjä ei ole vielä kommentoinut tekstiä.
- **Kuva**: vapaata ei löytynyt. Käyttäjä löysi festivaalin kuvaajien
  (Fanatic Creative) portfolion, josta valittiin kaksi ehdokasta.
  Lupapyyntö kirjoitettiin, mutta käyttäjä jätti sen parkkiin.
- **Ajankäytön analyysi** (käyttäjän pyyntö, `mittaukset/festivaalisivut.md`):
  noin 7 minuuttia per festivaali. Suurin kuluerä on pitkän keskustelun
  uudelleenluku; Lost Villagessa kuvan etsintä vei vajaan kolmanneksen.
- **Päätökset**: muutama festivaali per istunto ja kuvahaku yhtenä
  kierroksena. Laadusta ei tingitä: arvioiden määrän (8 → 4–5) ja
  taustakortin karsimista harkitaan myöhemmin.

## 22.12.2026: korttien tietomalli ja festarioppaan ensimmäinen sivu

- **Tietomalli** käyttäjän määrittelyn mukaan: tapahtumarivi yhteisenä
  faktakerroksena, päällä nostokortti ja festivaalisivu. Perustelu: tieto on
  yhdessä paikassa, kiertueesta riittää yksi nosto ja "Tänä vuonna" voi
  käyttää samaa riviä kuin kotimaan festarit (käyttäjän kysymys). B sisältää
  aina A:n. Clauden lisäykset: tila "vähissä", hinta, klo, ikäraja, liput,
  julkaisutila. Kolme nostoa siirretty, vanhat "valmis"-merkinnät → luonnos.
  Nubiyan Twistille ja VHB:lle kirjoitettiin taustoitukset (käyttäjä ei ole
  vielä kommentoinut).
- **Øya, festarioppaan mallisivu**: ensimmäinen versio kertoi faktoja, ei
  sitä, miksi festivaali kiinnostaa. Käyttäjän palaute: näkökulma ensin,
  aloitus kiinnostavimmasta ominaisuudesta, ei väliotsikoita, artistit vain
  vuoden osioon, hinnat myös euroina. Syventävä taustatyö (8 riippumatonta
  raporttia), kulmaksi "kotimaiset artistit eivät ole lämmittelijöitä".
  Käyttäjä: ok tässä vaiheessa, iteroidaan.
- **Matkatiedot pois MVP:stä**; myöhemmin omana kokonaisuutenaan.
- **Poliittisesti arat aiheet pois julkaisuista**, taustatyö nostaa ne
  käyttäjälle. Lähtökohta: KKR:n omistus (Øya, Flow, Sziget, FIB).
- **Kuvat**: Claude ehdotti ensin luvan pyytämistä festivaalilta, mutta
  käyttäjän kysymyksen jälkeen laajempi haku löysi VisitOSLOn CC BY -kuvan.
  Oppi: Flickr lisenssisuodattimella ja matkailutoimistot ennen
  lupapyyntöä. Kirjattu festivaaliohjeisiin.
- **Repon yksityisyys hyllylle** käyttäjän päätöksellä, vaikka taustakortit
  ovat julkisia. Edellytys olisi listan toimitus muulla tavalla.
- Viikkoseurannan ensimmäinen raportti (21.12.): ei merkittäviä muutoksia.

## 21.12.2026 (ilta): ensimmäinen testinosto

- **Testinosto T.Jarva & The Dark Place** (Kuudes Linja 19.12., keikka jo
  mennyt): taustapaketti `taustat/t-jarva-the-dark-place.md`, kortti
  `nostot/2026-12-21-t-jarva-the-dark-place.md`, valmis. Käyttäjä muokkasi
  myös Clauden faktaosaa: poisti epävarman julkkari-lauseen (mitä
  julkaistiin, jäi auki) ja kuuntelusuosituksen. Suunta jatkoon: lyhyempi
  faktaosa ilman epävarmoja kohtia.
- **Kuva hylättiin**: Commonsin ainoa kuva oli haastattelukuva, ei live.
  Kortti ilman kuvaa.
- **Taustatutkijan aukot**: käyttäjä löysi helposti Soundin keikka-arvion
  ja yleisön livevideon, joita agentti ei löytänyt (agentin neljästä
  arviosta kolme oli saman englanninkielisen fanikirjoittajan). Ohjeisiin:
  kotimaisilla artisteilla kotimaiset mediat ensin (Soundi, Rumba,
  Kaaoszine), ulkomaiset vasta, jos nämä eivät osu; livevideoita haetaan
  myös yleisön kanavilta.
- **Livevideolinjaus** (käyttäjä): virallinen live ensin; yleisön video
  käy, jos laatu riittää antamaan lukijalle käsityksen artistista livenä.
  Kirjattu `/nosto`-taitoon.
- Taustapaketin kesto 9 min; hitain vaihe oli mennyt keikka (tapahtumasivut
  poistuneet, tiedot oman datan git-historiasta).

## 21.12.2026

- **Vaihe 0 valmis: `EDITORIAL_BRIEF.md` v0.1.** Käyttäjä määritteli
  yleisön (musiikillisesti uteliaat, ei ikähaarukoita eikä persoonia:
  näennäistä tarkkuutta ilman dataa), persoonallisuuden ("riippumattoman
  levykaupan sielu ja pienen eurooppalaisen festarin henki") ja äänen.
  Claude kokosi ensin oman konseptiluonnoksen, jonka käyttäjän kattavampi
  brief korvasi. Clauden kriittinen arvio briefistä: maantiede ristiriidassa
  tutkan kanssa, nimen kirjoitusasu, noston työnjako muuttuu, volyymi,
  julkistukset ja mittarit puuttuivat. Käyttäjän päätökset kirjattiin
  briefin loppuun MVP-päätöksiksi (nimi "Keikat, keikat ja festarit", suomi,
  3–5 Top Picksiä + 10–20 tutkariviä viikossa, mittarit tilaajat /
  avausprosentti / klikit). Tekoälyn käytön kertominen lukijalle jätettiin
  myöhemmäksi.
- **`/nosto` uuteen työnkulkuun**: käyttäjä antaa 1–3 lauseen kommentin,
  Claude kirjoittaa erillisen faktaosan; kommentin ja faktaosan erottelu
  oli Clauden ehdotus, jotta näkyy, kumpi on kumpaa. Kaksi aiempaa nostoa
  ovat kalibrointiaineistoa, eivät referenssejä (kirjoitettu ennen briefiä).
- **Suomen festivaalit**: festarihaku.fi:n 104 vuoden 2027 festivaalia +
  omat listalta puuttuneet luokiteltiin klikattavalla sivulla kolmeen koriin
  (1 kiinnostavimmat 17, 2 kakkoskori 33, 3 unohdetaan). Jalometalli pois.
  Havainto festarihausta: Children of Bodom Tuskan 2027 listalla. Claude
  päätteli muistinsa varassa, että tieto on virheellinen, koska yhtye on
  lopettanut; käyttäjä korjasi, että yhtye on aktivoitunut uudelleen hiukan
  uudella kokoonpanolla, mikä tekee siitä äärimmäisen kiinnostavan
  esiintyjän. Havainto oli oikea, johtopäätös väärä: ristiriita tarkistetaan
  lähteestä, ei päätellä muistista.
- **Festivaalien viikkoseuranta (malli A)**: vaihtoehdot A skripti +
  Claude pyynnöstä, B täysautomaattinen, C Claude tarkistaa kaikki käsin.
  A valittiin, koska muutosten havaitseminen ei kuluta tokeneita ja Claude
  päivittää vain käyttäjän valitsemat kortit (kortin päivitys arviolta
  kymmeniä tuhansia tokeneita, ei mitattu). Lineup- ja lippusivut poimittiin
  korttien lähteistä (28 festivaalia), Primavera luetaan selaimella. Testi:
  uusintahaussa 2/54 pientä väärää muutosta; simuloitu Øya-julkistus
  nousi raportin kärkeen; ensimmäinen oikea löytö INmusicin 2027 päivät.
  Kori 2 joka toinen viikko (käyttäjä: rytmiä voi muuttaa).
- **Festarinoston elinkaari lukittiin MVP:hen** (ks. CLAUDE.md). Seuraavan
  vuoden uusi kortti valittiin, jotta vanha suositus ja julkaistut linkit
  säilyvät. Festariosion laajuutta ei lukittu: talvella ja keväällä
  festivaaleilla tapahtuu paljon, keikkatarjonta tasaisempi kesään asti.
- **Keikkahaku**: ajo ma ja to (oli päivittäin). Peruste: vähemmän kuormaa
  lähteelle ja vähemmän botin commit-ristiriitoja; menetys vain julkistuksen
  tarkka päivä. Lisättiin Espoo, Vantaa, Jyväskylä, Kuopio, Lahti, Joensuu,
  Pori (muut Pohjoismaat myöhemmin). Kahden viikon listalla 171 keikkaa
  (joulun aika). Löydettiin 19.12. virhe: 430 vanhaa keikkaa "uusina"
  kerralla; lisättiin suoja (yli 12 % muistista kerralla = lähde laajeni) ja
  uuden kaupungin 7 päivän tasaus (lähteen määrät vaihtelevat ajosta
  toiseen, ensimmäinen toteutus merkitsi toisen ajon keikkoja uusiksi).
- **Saitin rakenne**: käyttäjän sivukartta (Keikat, Suomen festarit,
  Euroopan festariopas, Uutiskirje) ja osioiden vertailutaulukko. Claude
  arvioi rakenteen toteutettavaksi kolmella sisältötyypillä ja kuudella
  sivupohjalla. Tarkennukset hyväksyttiin: raja maan mukaan; festariopas
  on eri asia kuin seuranta; oppaassa pysyvä esittelysivu ilman
  vuosinostoja (aiempi vuosikorttimalli koskee vain Suomen festareita);
  festaritutka = kori 1 + 2.
- **Rajaukset**: käyttäjä poisti pubit, irish-pubit, bar-nimiset, hostellit
  ja nimeämänsä venuet (Katubaari Axu, Ilona, Oodi, Ruby & Fellas, Tanner,
  Kanneltalo, Manala, Ihku); Bar Loose, Post Bar, Bar Ö, Henry's Music Bar
  ja Linnabar pidetään. Bar-sääntö osuu vain bar-loppuiseen sanaan
  (ei Barker-teatteriin).

## 15.12.2026

- **Alustavertailu** (käyttäjän referenssit): Concerts Enthusiast (Wix,
  tulot kaupasta ja yhteistöistä), festandtours (WordPress, lippujen
  affiliate-linkit Awinin kautta, AdSense, maksetut nostot), Gigs and Tours
  (See Ticketsin lipunmyyntisivu, ei sisältötoimija). Johtopäätös: oma
  saitti riittää meidän tulomuodoillemme, uutiskirjepalvelu on erillinen ja
  vaihdettavissa. Käyttäjä: alustaa ei ole lukittu lopullisesti.
- **Lippujen affiliate**: Suomen kattaa vain Ticketmasterin ohjelma
  (Impact; palkkio vahvistamatta, välittäjien luvut 2–8,5 %). Tiketillä ja
  Lippu.fi:llä ei ohjelmaa, See Tickets brittipainotteinen. Esimerkkilasku
  n. 24 €/kk (20 lippua × 60 € × 2 %). Bonus: affiliate-kumppani saa käyttää
  Ticketmasterin tapahtumadataa. Käyttäjä jätti asian hyllylle.
- **Julkisen keikkalistan vaihtoehdot**: (a) lupa keikkalista.fi:ltä,
  (b) oma keräys venueilta, (c) lipunmyyjien data, (d) kuratoitu lista,
  faktat venuelta. Mittaukset: 164 venueta, 40 kattaa 82 %, kiinnostavia
  25–35; Korjaamolla, Kulttuuritalolla ja Tavara-asemalla valmis
  tapahtumarajapinta; b:n rakentaminen 3–5 istuntoa, ylläpito 1–2 h/kk,
  pienet baarit (vain some) puuttuisivat. Valittiin d.
- **Informaatioarkkitehtuuri lukittiin** käyttäjän kaavion pohjalta
  (löytäminen → kuratointi → verifiointi → Keikkatutka A / Top Picks B).
  Claude ehdotti ensin tapahtuman ja noston yhdistämistä, mutta kaavio
  osoitti erottelun tarpeen (rivejä paljon, kortteja vähän); ehdotus
  peruttiin. Uutiskirjeeseen "muut poiminnat" tasolta A.
- **Von Hertzen Brothers -testi**: taustapaketti 6,9 min, lipputilanne
  1,5 min, koko ketju n. 10 min; kortti valmis käyttäjän kuvauksella.
  "Miksi nyt" -rivi muutettiin vapaaehtoiseksi. Käyttäjä huomasi, että
  vuoden viimeinen keikka on Tampereella 19.12. (Olympia, Lippu.fi) eikä
  keikkalista.fi tunne sitä; Turun 12.12. Logomo oli listallamme. Menneitä
  keikkoja ei etsitä historiadatasta (käyttäjä).
- **Kiertuenosto**: käyttäjän havainto, että koko neljän keikan
  Rarities-kiertue olisi ollut arvokkaampi uutisoida kokonaisuutena.
  Logiikka tukee tätä (yksi kortti, useita tapahtumarivejä).
- **Tiketin värimerkit** vahvistettu: vihreä = hyvä tilanne, oranssi =
  hupenevat, punainen = vähissä.
- **Ajankäyttöanalyysi** (4 mittausta): kirjoittaminen vie noin kolmanneksen,
  joka kolmas haku oli turha (VHB 17/51), VHB-paketti 187 riviä, josta
  korttiin tarvittiin noin viidesosa. Käyttäjän päätös: paketti tiivistetään
  nostokortin tarpeisiin, laaja versio arkistoon; hakujen katkaisu ja
  viralliset linkit ensin artistin omalta sivulta.

## 14.12.2026

- **Uutuuslista tarkistettu**: 11.12. korjaus toimii. Uusia julkistuksia
  12.–14.12. vain 0–1 päivässä, ja keikkojen kokonaismäärä vaihtelee
  ajojen välillä (1456–1611). Käyttäjä ei ole huolissaan: keikkalista.fi:n
  päivitysrytmi selittää vaihtelua. Seurataan.
- **Reaktiot 12.12. ehdotuksiin**: Von Hertzen Brothers kyllä, Suistamon
  Sähkö ehkä (kuriositeettina), Gustavson ei (kiinnostuksen reunalla),
  YOTTO+ ei (klubiskene), Are & Kriso ei (liian underground-räppiä);
  pois jätetty Dumari & Spuget olisi voinut nousta. Festivaalit 6/6,
  keikat 1/5. Claude ehdotti kolmea profiilisääntöä (underground-räp,
  klubi-DJ:t, nostalgia); käyttäjä ei halunnut tiukkoja sääntöjä, koska
  kiinnostus on artistikohtaista. Kirjattiin avoimiksi havainnoiksi.
- **Iso kuva**: keikkalista toimii ja festivaaleista riittävät
  perustiedot. Seuraava tavoite on ensimmäinen julkaisu (saitti,
  uutiskirje, some). Claude listasi 18 ratkaistavaa asiaa; lista
  seurantaan `muistiinpanot/saitti.md`:hen käyttäjän pyynnöstä.
- **Nimi**: Keikat, keikat ja festarit. .fi, .com ja .net vapaina (RDAP).
- **Alusta**: Ghost hylättiin (n. 30 €/kk ei perusteltu ennen tuloja),
  Substack (brändi palvelun alla), Framer (oma osoite maksullinen, sisältö
  ei kulje automaattisesti). Valittiin oma saitti samalla periaatteella
  kuin keikkalista: Python, Markdown-kortit, kaksi repoa, GitHub Pages
  omalla osoitteella. Kulu vain osoite (n. 15 €/v).
- **Toinen tekoäly arvioi suunnitelman** (9/10). Mukaan otettiin
  julkaisutilat (luonnos/julkaistu/piilotettu, skripti ei kirjoita
  kortteihin), laajempi tietomalli, kaksi järjestystä (uusimmat / tulevat),
  tapahtuman ja noston erottaminen, julkaisuketju, validointi, SEO,
  analytiikka ja järjestys "sisältömalli ennen ulkoasua". Claude korjasi:
  kirjastot (vain Markdown ja Jinja2, otsake TOML-muodossa), Tulevat-osio
  on kuratoitu eikä kattava (keikkalista.fi:n dataa ei julkaista),
  lipputilanteelle tarkistuspäivä, MailerLiten ilmaisraja 250 tilaajaa.
- **Havainto**: pullonkaula on sisältö, ei tekniikka (julkaisukelpoisia
  nostoja yksi).
- **Työnjako**: käyttäjä koki olevansa ymmärryksensä rajoilla teknisissä
  asioissa. Sovittiin, että Claude päättää tekniset ratkaisut ja kertoo ne
  selkokielellä; käyttäjä keskittyy kuratointiin, brändiin ja
  yleisösuhteeseen. Suunnitelma selkokielisenä `muistiinpanot/saitti.md`.
- Vaihe 0 (yleisö) aloitettu: Claude esitti arvaukset (lukija 25–50 v,
  ongelmana hajallaan oleva tieto ja loppuvat liput, oma ääni, suomi);
  käyttäjän vastaus jäi seuraavaan istuntoon.

## 12.12.2026

- **`/ehdota` rakennettu** (taito `ehdota`, esikarsinta
  `tyokalut/ehdokkaat.py`). Käyttäjä huomautti, että makuprofiili on
  festivaalinostojen ansiosta jo riittävä (73 nostoa), joten raja
  "20–30 valintaa" poistui. Festivaaliosa on käyttäjän idea: festivaalit,
  joilla profiilin artistit esiintyvät. "Uudet yhteydet" erottaa ne
  nostoista, jotka on tehty saman festivaalin lineupista.
- Ensimmäinen ajo (`ehdotukset/2026-12-12.md`): festivaaliosa toimii
  (kärjessä NOS Alive, Rock Werchter, Way Out West). Keikkojen esikarsinta
  on karkea (genre ei erota kiinnostavaa), joten Claude käy listan läpi
  itse ja tunnistaa nimet. Verkkohaut eivät auttaneet pienten suomalaisten
  nimien kohdalla. Käyttäjä: "lupaavalta".
- CLAUDE.md tiivistetty: nykytila CLAUDE.md:hen, historia tähän tiedostoon.
  Tavoite täsmennettiin kysymyksillä: CLAUDE.md on Clauden muistiksi
  (n. 100 riviä, toteutui n. 145), historia siirretään sellaisenaan,
  brändilinjaukset tiiviisti CLAUDE.md:hen, jatkolista ilman järjestystä.
  PR #11 yhdistetty.
- Ylläpitosääntö: istunnon lopussa Claude näyttää ehdotuksen kolmessa osassa
  (nykytilaan / historiaan / unohdetaan) ja kirjoittaa vasta käyttäjän
  hyväksynnän jälkeen (ks. CLAUDE.md, Työtapa).
- Kuvasäännöt täsmennetty (käyttäjä): 1 pystykuva ja 1 vaakakuva riittää,
  enemmän vain jos löytyy helposti. Jos sopivia kuvia ei löydy, tarvitaan
  geneeristen keikkakuvien pooli; poolin lähde ja käyttösäännöt ratkaisematta.
- 7.12. jatkokohtien arvio: festivaalitutkija-agentti korvautunut
  festivaalikortti-taidolla ja suunnitellulla viikkoseurannalla; kuvasäännöt
  ovat taidoissa (taustapaketti, nosto).
- Festivaalit (kirjattu 11.12. Jatka tästä -osioon): artistihaku (Kuopiorock,
  Koiteli elää), Steelfest ja John Smith Rock poistettu. Uutuuslistalla 9.12.
  ja 12.12. 0 uutta; tarkistus sovittu.

## 11.12.2026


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


### Sisältölogiikka (sovittu 11.12.2026)

Kortit ovat sisällön perusyksikkö. Saitti kokoaa kortit, uutiskirje poimii
niistä viikon nostot ja some tekee niistä lyhyet versiot.

- **Keikkakortti**: valittu keikka → `/nosto` → `nostot/<pvm>-<artisti>.md`.
- **Festivaalikortti**: valittu festivaali → `festivaalit/<tunnus>.md`.
- **Artistikortti**: yksi per artisti, `taustat/<artisti>.md`; sama kortti
  palvelee keikkoja ja festivaaleja (festivaaliartistin kortti suunniteltu).
- Puuttuu: yhteinen otsakeosa kortteihin (tyyppi, pvm, paikka, tila
  luonnos/valmis/julkaistu, linkit), uutiskirjeen kokoaminen, someversio,
  saitti. Otsakeosa ensin, koska muut nojaavat siihen.

### Makusilmukka (sovittu 11.12.2026)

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

### Jatka tästä -tilannekuva (päivitetty 11.12.2026, lisäyksiä 12.12.)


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

## 10.12.2026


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

## 8.12.2026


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

## 7.12.2026

### Seuraavat askeleet -tilannekuva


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

### Seuraavalla kerralla (sovittu 7.12.2026)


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

### Suunta: esitystapa ja brändi (keskusteltu 7.12.2026)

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

## Taustaa: julkistusten nopeus

Julkistukset tulevat usein ensin someen (esim. julkistus ke, liput myyntiin pe).
Käyttäjällä on erillinen sähköpostitili, johon tulevat venueiden, promoottorien
ja lipunmyyjien tiedotteet, mutta se ei ole riittävän nopea eikä kattava.
Keikkalista.fi:n uutuusseuranta täydentää. Mahdollisia lisäkanavia myöhemmin:
sähköpostitilin lukeminen, Ticketmaster Discovery API, venueiden RSS-syötteet.
Kannattaa mitata, mistä kanavasta keikka löytyy ensin.

## Tilannekuva 11.12.2026: tehdyt päätökset ja avoimet kysymykset

### Tehdyt päätökset

- Rajataan väljästi: kattavuus on tärkeämpää kuin tiukka karsinta, koska genret
  ovat epämääräisiä ja uusia venueita syntyy. Järjestetään mieluummin kuin poistetaan.
- Peräkkäiset esitykset yhdistetään yhdelle riville, mutta jokaisen näytöksen
  loppuunmyynti näkyy erikseen.
- Menneet keikat poistuvat listasta ja muistista.
- Somen automaattista lukemista ei rakenneta (käyttöehdot, hauraus).

### Avoimet kysymykset

- **Toimitustapa**: verkkosivu (GitHub Pages) on käytössä. Tarvitaanko lisäksi
  sähköposti (esim. ma ja to)? Jos kuratoinnin pitää olla yksityistä, yksi
  vaihtoehto (Clauden ehdotus, ei sovittu) on Cloudflare Pages yksityisestä reposta.
- **Valintojen tekotapa**: miten käyttäjä merkitsee 2–10 valittua (tunnisteet,
  valintaruudut, taulukko)?
- Listan hienosäätö myöhemmin (käyttäjä: "lista on ok tässä vaiheessa").

