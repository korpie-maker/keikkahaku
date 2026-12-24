<!-- Käyttäjän ohjeistus 24.12.2026. Suuntaa antava: ei lukittu eikä saa kahlita (käyttäjä). -->

# Keikat, keikat & festarit

## Visual Design Guidelines v1.1

### 1. Tavoite ja prioriteetit

Toteuta Keikat, keikat & festarit -sivustolle tunnistettava, persoonallinen ja teknisesti yksinkertainen visuaalinen identiteetti.

Kyseessä on MVP. Prioriteettijärjestys on:

1. Sisällön löydettävyys ja luettavuus.
2. Erinomainen mobiilikäytettävyys.
3. Julkaisemisen ja ylläpidon vaivattomuus.
4. Tunnistettava visuaalinen identiteetti.
5. Visuaalinen viimeistely.

Tavoitteena ei ole rakentaa täydellistä brändi-identiteettiä, vaan riittävän persoonallinen ja toimiva sivusto, jonka visuaalisuutta voidaan kehittää myöhemmin.

Visuaalisuus ei saa lisätä yksittäisen sisällön julkaisemiseen tarvittavaa manuaalista työtä tai tarpeettomasti kasvattaa teknistä monimutkaisuutta.

### 2. Visuaalinen identiteetti

Sivuston tulee tuntua riippumattomalta, musiikillisesti uteliaalta kulttuurimedialta, ei geneeriseltä tapahtumakalenterilta, lipunmyyntipalvelulta tai teknologiastartupilta.

Esteettiset referenssit:

- Riippumattomat levykaupat.
- Klubi- ja keikkajulisteet.
- Eurooppalainen festivaaligrafiikka.
- Musiikkilehdet ja zinet.
- Analogisen musiikkikulttuurin fyysiset jäljet.

Tavoiteltavat ominaisuudet:

- Toimituksellinen.
- Hieman rosoinen.
- Typografisesti vahva.
- Lämmin ja lähestyttävä.
- Musiikillisesti avarakatseinen.
- Selkeä ja moderni käytettävyydeltään.

Vältä liian viimeisteltyä yritysilmettä, nostalgian ylikorostamista, geneeristä SaaS-estetiikkaa ja raskasta visuaalista koristelua.

**Periaate: graafisesti persoonallinen, käyttöliittymältään yksinkertainen.**

### 3. Bränditunnus ja nimen käyttö

Brändin ensisijainen nimi on **Keikat, keikat & festarit**.

Koko nimi toimii sivuston typografisena logona. Erillistä logoa ei tarvita MVP:ssä.

Etusivun yläosassa käytetään vahvaa, julistemaista, kolmelle riville ladottua mastheadia:

**KEIKAT,**\
**KEIKAT &**\
**FESTARIT**

Toteutusperiaatteet:

- Erittäin vahva groteski typografia.
- Suuri kirjainkoko.
- Tiivis kirjainväli ja riviväli.
- Vasemmalle tasattu sommittelu.
- Mustesininen teksti paperinsävyisellä taustalla.
- Keikkajulistetta tai riippumattoman musiikkilehden mastheadia muistuttava kokonaisuus.
- Responsiivinen mitoitus.

Masthead on sivuston keskeinen visuaalinen elementti. Sen tulee antaa sivustolle persoonallisuutta ilman erillistä hero-kuvaa tai muuta raskasta grafiikkaa.

Alasivuilla käytetään kompaktimpaa versiota koko nimestä, jotta varsinainen sisältö alkaa nopeasti.

KK&F on toissijainen graafinen tunniste, ei ensisijainen brändinimi. Lyhennettä voidaan käyttää ranneleimoissa, festarirannekkeissa, faviconissa ja muissa rajallisen tilan käyttökohteissa.

Yleisölle näkyvässä viestinnässä suositaan koko nimeä. Lyhenteen tunnistettavuus voi rakentua vähitellen.

### 4. Graafiset tunnisteet

Brändin keskeinen visuaalinen metafora on fyysinen jälki koetusta livemusiikista.

**Keikat – ranneleima**

Referenssinä klubien ja keikkapaikkojen sisäänpääsyleima ranteen sisäpuolella.

- Pyöreä tai ovaali muoto.
- Mustesininen.
- Hieman epätäydellinen, painettu vaikutelma.
- KK&F-tunniste.

**Suomen festarit – festariranneke**

Referenssinä fyysinen festivaaliranneke.

- Pitkänomainen, suorakulmainen muoto.
- Keltainen korostusväri.
- KK&F-tunniste.

**Euroopan festariopas – festariranneke**

Sama graafinen periaate kuin Suomen festareissa.

- Pinkki korostusväri.
- KK&F-tunniste.

Tunnisteet eivät ole erillisiä logoja tai alabrändejä, vaan yhteisen identiteetin graafisia variaatioita.

Toteuta tunnisteet uudelleenkäytettävinä SVG-elementteinä. Kevyt epätäydellisyys on toivottavaa, mutta fotorealistista muste- tai kangastekstuuria ei tarvitse toteuttaa MVP:ssä.

Käytä tunnisteita harkitusti osioiden otsikoissa ja toimituksellisissa nostoissa. Älä lisää niitä jokaiselle tapahtumariville.

### 5. Värimaailma

Käytä seuraavaa alustavaa väripalettia:

| Väri             | HEX     | Käyttötarkoitus                         |
| ---------------- | ------- | --------------------------------------- |
| Paperi           | #F3EDE1 | Sivuston päätausta                      |
| Mustesininen     | #243A90 | Bränditunnus, otsikot, linkit ja keikat |
| Festarikeltainen | #E9D938 | Suomen festarit                         |
| Festaripinkki    | #EFB7C7 | Euroopan festariopas                    |
| Lähes musta      | #252525 | Leipäteksti                             |
| Vaalea neutraali | #E7E0D5 | Faktalaatikot ja erottuvat sisältöosiot |

Paperin sävy muodostaa sivuston rauhallisen perustan. Mustesininen on ensisijainen brändiväri.

Keltainen ja pinkki ovat korostusvärejä, eivät koko sivuston hallitsevia taustavärejä.

Käytä värejä johdonmukaisesti sisältömaailmojen tunnistamiseen. Sisältötyypin pitää olla tunnistettavissa myös ilman väriä.

Määrittele värit keskitetysti CSS-muuttujina. Varmista riittävä tekstikontrasti ja saavutettavuus.

Väripaletti on alustava ja sitä voidaan hienosäätää prototyypin perusteella.

### 6. Typografia

Typografia on sivuston ensisijainen visuaalinen elementti.

Käytä vahvaa groteskia sans-serif-typografiaa. Esimerkiksi Arial tai Helvetica toimii ensimmäisessä versiossa riittävän hyvin.

Typografinen hierarkia:

- Masthead: erittäin vahva, julistemainen ja suurikokoinen.
- Pääotsikot: rohkeat ja selkeät.
- Väliotsikot: vahvat, mutta eivät hallitse sisältöä.
- Leipäteksti: rauhallinen ja helposti luettava.
- Metatiedot: pienemmät, mutta riittävän kontrastikkaat.
- Versaalit: harkitusti tunnisteissa, artistinimissä ja lyhyissä otsikoissa.

Alustavat mitoitukset:

| Elementti             | Koko                                      |
| --------------------- | ----------------------------------------- |
| Etusivun masthead     | Responsiivinen, suhteessa näyttöleveyteen |
| H1                    | 32–48 px                                  |
| H2                    | 24–32 px                                  |
| H3                    | 20–24 px                                  |
| Leipäteksti           | 16–18 px                                  |
| Metatiedot            | 13–14 px                                  |
| Leipätekstin riviväli | 1.5–1.65                                  |

Älä hanki maksullisia fontteja tai lisää tarpeettomia fonttiriippuvuuksia.

Julistemaisuus syntyy ensisijaisesti typografisesta sommittelusta, ei koristeellisesta fontista.

### 7. Layout ja yleinen käyttöliittymä

Toteuta sivusto mobile first -periaatteella.

- Etusivulla vahva julistemainen masthead.
- Alasivuilla kompaktimpi header.
- Päänavigaatio: Keikat, Suomen festarit, Festariopas ja Uutiskirje.
- Bränditunnus toimii linkkinä etusivulle.
- Varsinainen sisältö alkaa nopeasti.
- Ei erillistä suurta hero-kuvaa.
- Desktopin sisältöalueen enimmäisleveys noin 1100 px.
- Pitkien tekstien enimmäisleveys noin 65–75 merkkiä.
- Mobiilissa ensisijaisesti yksi palsta.
- Desktopilla tarvittaessa 2–3 palstan nostoruudukko.
- Riittävästi tyhjää tilaa ja selkeä sisältöhierarkia.

Suosi ohuita jakoviivoja, typografiaa ja tasaisia väripintoja.

Vältä raskaita korttikehyksiä, varjostuksia, liiallista pyöristämistä, liukuvärejä, animaatioita ja karuselleja.

Masthead ja graafiset tunnisteet tuovat persoonallisuuden. Muun käyttöliittymän ei tarvitse kilpailla niiden kanssa huomiosta.

### 8. Etusivun rakenne

Etusivun alustava sisältöhierarkia:

1. Julistemainen masthead ja lyhyt arvolupaus.
2. Päänavigaatio.
3. Tuoreimmat toimitukselliset nostot.
4. Uutiskirjeen tilausosio.
5. Keikkatutka.
6. Suomen festarit.
7. Euroopan festarioppaan uusimmat löydöt.
8. Footer.

Alustava arvolupaus mastheadin yhteydessä:

**Kiinnostavaa livemusiikkia läheltä ja kaukaa.**

Etusivu yhdistää inspiraation, ajankohtaisuuden ja käytännön hyödyn.

Kaikki sisältöosiot muodostetaan automaattisesti olemassa olevista sisältöobjekteista. Etusivua ei ylläpidetä erillisenä toimituksellisena kokonaisuutena.

Huomioi erityisesti, että etusivu näyttää hyvältä myös silloin, kun sisältöä on vielä vähän.

### 9. Kolme sisältömaailmaa

Kaikki kolme sisältömaailmaa kuuluvat samaan brändiin, mutta niiden käyttötarkoitukset eroavat.

**Keikat**

Ajankohtainen, nopeasti silmäiltävä hyötypalvelu.

- Mustesininen ranneleima.
- Tiiviit tapahtumarivit.
- Selkeä päivämäärähierarkia.
- Kaksitasoinen kuratointi: Keikkatutka ja Top Picks.
- Tapahtumat ensisijaisesti aikajärjestyksessä.

**Suomen festarit**

Kausittainen suunnittelu ja uusien kotimaisten tapahtumien löytäminen.

- Keltainen festariranneke.
- Kaksitasoinen kuratointi: Festaritutka ja Top Picks.
- Tapahtumapäivän mukaan järjestetty tarjonta.
- Ohjelmiston ja tapahtuman luonteen korostaminen.

**Euroopan festariopas**

Inspiroiva, vähitellen kasvava toimituksellinen kokoelma kiinnostavista eurooppalaisista festivaaleista.

- Pinkki festariranneke.
- Hieman väljempi ja toimituksellisempi esitystapa.
- Pysyvät festivaaliesittelyt.
- Mahdollisuus hyödyntää tapahtumaympäristöä kuvaavia valokuvia.
- Uusimmat festarilöydöt ja kaikki oppaan festivaalit.

Euroopan festarioppaan tulee tuntua enemmän näkemykselliseltä oppaalta kuin tapahtumakalenterilta. Jokainen oppaaseen valittu festivaali on lähtökohtaisesti toimituksellinen suositus.

### 10. Kolmen sisältötyypin visuaalinen esitystapa

#### A. Tapahtumarivi

Kompakti, informatiivinen ja helposti silmäiltävä.

Näytä ensisijaisesti:

- Päivämäärä.
- Artisti tai festivaali.
- Tapahtumapaikka.
- Kaupunki.
- Linkki alkuperäiseen tapahtumasivuun.

Mahdollinen lipputilanne ja Top Pick -merkintä näytetään hillitysti.

Ryhmittele tapahtumat tarvittaessa kuukausittain. Älä käytä tapahtumariveillä kuvia tai suuria kortteja.

Tapahtumarivin tehtävä on kertoa, minne ja milloin voi mennä.

#### B. Nostokortti

Toimituksellisesti vahvempi ja visuaalisesti erottuva sisältö.

Näytä:

- Artistin tai tapahtuman nimi.
- Toimituksellinen otsikko tai tiivistelmä.
- Olennaiset tapahtumatiedot.
- Linkki nostosivulle.

Yksittäisellä nostosivulla henkilökohtainen näkökulma on keskeinen sisältöelementti. Faktat, tapahtumarivit ja kuuntelusuositukset tukevat sitä.

Nostokortti voi viitata useaan tapahtumariviin. Esimerkiksi kiertueesta voidaan tehdä yksi nosto, jonka yhteydessä näytetään useita keikkapäiviä.

Jos kuvaa ei ole, muodosta typografinen kortti automaattisesti artistin nimestä ja sisältötyypin graafisista elementeistä.

Typografinen kortti voi muistuttaa pienikokoista keikkajulistetta.

Nostokortin tehtävä on kertoa, miksi kannattaa mennä.

#### C. Festivaalisivu

Euroopan festarioppaan pysyvä toimituksellinen esittely.

Sisältöhierarkia:

1. Festivaalin nimi.
2. Kuvaava toimituksellinen alaotsikko.
3. Sijainti, tyypillinen ajankohta ja musiikillinen profiili.
4. Henkilökohtainen näkökulma: miksi festivaali on tutkalla?
5. Toimituksellinen festivaaliesittely.
6. Ajankohtaisen festivaalivuoden faktalaatikko.
7. Viralliset linkit.

Pysyvä esittely ja vuosittain muuttuvat tiedot erotetaan visuaalisesti toisistaan.

Ajankohtainen faktalaatikko sisältää tarpeen mukaan:

- Festivaalivuoden.
- Päivämäärät.
- Hinnat.
- Ohjelmiston poiminnat.
- Olennaiset uutiset.
- Tietojen tarkistuspäivämäärän.
- Linkin viralliselle tapahtumasivulle ja lipunmyyntiin.

Käytä vuosikohtaisessa osiossa dynaamista otsikkoa, esimerkiksi Øya 2027.

Tietomallin kenttien ei tarvitse näkyä lukijalle erillisinä väliotsikkoina. Esitystavan tulee olla toimituksellinen, ei tietokantamainen.

Festivaalisivun tehtävä on kertoa, miksi juuri tämä festivaali voisi olla matkustamisen arvoinen.

### 11. Kuvamaailma

Sivuston tulee näyttää hyvältä myös täysin ilman valokuvia.

Kuvat ovat valinnaisia, eivät julkaisun edellytys.

Kun kuvia käytetään, suosi:

- Aitoa live- ja festivaalitunnelmaa.
- Yleisöä ja tapahtumaympäristöä.
- Klubeja, lavoja ja musiikkikulttuurin yksityiskohtia.
- Ranneleimoja, festarirannekkeita ja muita fyysisiä tunnisteita.
- Dokumentaarista, analogishenkistä kuvamaailmaa.

Euroopan festarioppaassa tapahtumaympäristön kuvat ovat erityisen arvokkaita, koska ympäristö ja tapahtuman formaatti ovat osa festivaalin kiinnostavuutta.

Vältä geneerisiä kuvapankkikuvia ja tekoälyllä tuotettuja kuvia, jotka voisivat antaa virheellisen käsityksen todellisesta tapahtumasta.

Käytä vain kuvia, joiden käyttöoikeudet on varmistettu. Tallenna tarvittaessa kuvalähde, tekijä ja vaihtoehtoinen teksti.

Älä rakenna julkaisuprosessia, joka edellyttää kuvien etsimistä, käsittelyä tai graafista suunnittelua jokaisen noston yhteydessä.

### 12. Uutiskirje ja konversio

Uutiskirjeen tilaaminen on sivuston tärkein konversio.

Tilausosion tulee olla tunnistettava, yksinkertainen ja helposti löydettävä. Käytä esimerkiksi mustesinistä taustaa ja vaaleaa tekstiä.

Alustava arvolupaus:

**Älä missaa seuraavaa hyvää keikkaa.**

Viikon kiinnostavimmat keikat ja festarilöydöt suoraan sähköpostiisi.

Älä käytä automaattisia ponnahdusikkunoita tai aggressiivisia tilauskehotuksia.

Uutiskirjeen visuaalisuus mukailee sivustoa, mutta toteutetaan sähköpostin teknisten rajoitteiden ehdoilla.

Käytä myös uutiskirjeessä ensisijaisesti koko brändinimeä.

### 13. Tekninen toteutus

Säilytä nykyinen Python-, Markdown- ja GitHub-pohjainen julkaisuarkkitehtuuri.

- Käytä tavallista HTML:ää, CSS:ää ja tarvittaessa kevyttä JavaScriptiä.
- Keskitä visuaaliset määritykset yhteiseen CSS-tiedostoon.
- Käytä yhteisiä sivupohjia ja uudelleenkäytettäviä komponentteja.
- Muodosta sisältötyyppien visuaaliset variaatiot automaattisesti tietomallin perusteella.
- Toteuta typografinen masthead ensisijaisesti HTML:llä ja CSS:llä.
- Käytä SVG:tä pysyviin graafisiin tunnisteisiin.
- Älä lisää uusia frameworkeja, maksullisia palveluita tai erillistä design system -kirjastoa.
- Älä edellytä sisällöntuottajalta manuaalista värien, fonttien, sommittelun tai korttityylien valintaa.

Huomioi saavutettavuus, responsiivisuus, näppäimistökäyttö, linkkien tunnistettavuus ja sivuston nopeus.

Säilytä sisällöntuotannon periaate: yksi sisältö, kolme julkaisumuotoa – sivusto, uutiskirje ja some.

Visuaalinen toteutus ei saa synnyttää rinnakkaisia sisällöntuotantoprosesseja.

### 14. Ensimmäinen toteutus

Rakenna nykyisen sisältömallin ja todellisten testisisältöjen pohjalta ensimmäinen toimiva visuaalinen prototyyppi, joka sisältää:

- Etusivun julistemaisella mastheadilla.
- Keikat-sivun.
- Suomen festarit -sivun.
- Euroopan festarioppaan listaussivun.
- Yksittäisen Top Pick -nostosivun.
- Yksittäisen festivaalisivun (Øyafestivalen).
- Uutiskirjeen tilausosion.

Käytä mahdollisimman paljon samoja sivupohjia ja komponentteja.

Esitä lopputulos sekä desktop- että mobiilikoossa. Varmista, että sisältö toimii myös ilman kuvia ja silloin, kun sisältöä on vielä vähän.

Kiinnitä ensimmäisessä prototyypissä erityistä huomiota:

1. Julistemaisen mastheadin visuaaliseen vaikuttavuuteen.
2. Mastheadin ja varsinaisen sisällön väliseen tasapainoon.
3. Kolmen sisältömaailman tunnistettavuuteen.
4. Tapahtumarivien silmäiltävyyteen.
5. Nostokorttien toimitukselliseen luonteeseen.
6. Festarioppaan inspiroivuuteen.
7. Mobiilikäytettävyyteen.

Älä muuta tietomallia tai julkaisuarkkitehtuuria visuaalisten tarpeiden vuoksi ilman erillistä perustelua ja hyväksyntää.

### 15. Rajaukset ja jatkokehitys

Tässä vaiheessa ei tarvita:

- Lopullista graafista brändimanuaalia.
- Erillistä suunniteltua logomerkkiä.
- Maksullisia fontteja.
- Monimutkaisia kuvituksia.
- Automaattista somegrafiikan generointia.
- Animaatioita tai raskaita visuaalisia efektejä.
- Laajaa komponenttikirjastoa.
- Erillistä design- tai sisällönhallintajärjestelmää.

Tarkennetaan ensimmäisen prototyypin perusteella:

- Mastheadin tarkka typografia ja mitoitus.
- Värisävyt ja korostusvärien käyttö.
- Ranneleiman ja festarirannekkeiden tarkka grafiikka.
- Nostokorttien sommittelu.
- Etusivun osioiden keskinäinen painoarvo.
- Kuvien rooli festarioppaassa.

### 16. Onnistumisen kriteeri

Sivuston tulee näyttää jo ensimmäisenä julkaisupäivänä omalta, tunnistettavalta musiikkimedialtaan, vaikka sen tekninen toteutus olisi hyvin yksinkertainen.

Käyttäjän pitäisi saada vaikutelma, että sivuston takana on musiikillisesti utelias ihminen, jolla on kiinnostava näkemys ja halu jakaa löytöjään.

Visuaalisuuden tehtävä on tukea tätä kokemusta, ei muodostua itsenäiseksi projektiksi.

**Vahva identiteetti. Kevyt toteutus. Sisältö edellä.**

Enemmän livemusiikkia elämään.
