---
name: festivaalikortti
description: Tekee tai päivittää festivaalikortin festivaalit/<tunnus>.md (päivät, paikka, lineupin tila ja julkistusaallot, lipunmyynnin vaiheet ja hinnat, makuosumat, matkustettavuus). Käytä, kun käyttäjä pyytää festivaalikorttia, festivaalin tilannetta tai viikkoseurannan päivitystä.
---

# Festivaalikortti

Kuratoinnin yksikkö on festivaali (käyttäjän päätös 10.12.2026).
Festivaalit ovat tiedostossa `festivaalit/lista.toml` (siemenlista).
Mallikortti: `festivaalit/flow.md`.

## Periaatteet

- **Lähde on festivaalin oma sivu** (etusivu, ohjelma, liput, uutiset).
  Aggregaattisivut ja uutiset vain vihjeitä. Merkinnät ✅ / ⚠️ kuten
  taustapaketeissa.
- **Julkistukset tulevat aalloissa**, ja lipunhinnat nousevat usein
  julkistusten kohdalla (Flow 2027: hinta nousi 1.12. klo 00.00, samana
  päivänä kuin eka aalto). Kirjaa molemmat samalle **aikajanalle**.
- Älä kopioi festivaalin markkinointitekstejä. Kirjaa faktat (esim.
  "ensimmäinen Suomen-keikka festivaalin mukaan") lähteen kanssa.
- Festivaalisivuja on monenlaisia: jos sivu latautuu vasta selaimessa,
  käytä `node tyokalut/nayta_sivu.js <url>`. Uutissivu (julkistukset ja
  hinnanmuutokset päivämäärineen) on usein paras lähde.

## Kortin rakenne

1. **Perustiedot** (taulukko): päivät, paikka, virallinen sivu, kesto,
   ikäraja, kapasiteetti jos tiedossa.
2. **Tila nyt** (yksi rivi kumpikin + tarkistusaika):
   - **Lineup**: ei julkistettu · 1. aalto · n. aalto · valmis (+ artistien
     määrä, seuraavan aallon ajankohta jos ilmoitettu)
   - **Liput**: ei myynnissä · super early bird · early bird · normaali ·
     viimeiset · loppuunmyyty (+ hinnat: kaikki päivät, päivälippu, VIP)
3. **Aikajana**: päivämäärä · tapahtuma (julkistus, uudet artistit,
   hinnanmuutos, loppuunmyynti) · lähde. Uusin alimmaisena.
4. **Lineup**: kaikki julkistetut artistit, aalto merkittynä. Päiväjako,
   kun julkaistu.
5. **Makuosumat**: vertaa lineupia tiedostoihin `data/artistilista.md`
   (kun olemassa) ja `data/valinnat.csv`. Muoto: "X suoraa osumaa: ...".
   Lisäksi profiilin perusteella **arviot** (`data/makuprofiili.md`,
   pisteytysohje): 3–6 nimeä "vahva" tai "mahdollinen", yhden rivin
   peruste kullekin.
   Näytä osumat **päivittäin** (vahvin päivä esiin). Kun käyttäjä nostaa
   artisteja lineupista, lisää ne `data/artistilista.md`:hen (lähde
   `festivaali`) ja ehdotetut mutta nostamatta jääneet sen alaosioon.
6. **Matkustettavuus Suomesta**: lähin lentokenttä ja suora lento
   Helsingistä (kyllä/ei), laiva/juna-vaihtoehto, kenttä → festivaalialue,
   majoitusmuoto (leirintä, hotellit, festivaalin paketit). Ei hintoja,
   tai vain "tyypillisesti n. X €, tarkistettu pvm". Suomalaisille
   festivaaleille: junayhteys Helsingistä, Tampereelta ja Turusta.
7. **Muutokset viime tarkistuksesta** (viikkoseurantaa varten).
8. **Lähteet**.

## Seuranta (rakennetaan myöhemmin)

Viikkoskripti hakee jokaisen festivaalin etusivun, ohjelma- ja
uutissivun ja vertaa edelliseen. Agentti päivittää vain muuttuneiden
festivaalien kortit (aikajana + tila + makuosumat).
