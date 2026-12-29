# keikkahaku

Kokoaa [keikkalista.fi](https://www.keikkalista.fi):stä kuratoidun keikkalistan
Helsingistä, Tampereelta ja Turusta uutiskirjeen ja somen sisällön pohjaksi.

## Käyttö

```bash
python keikkahaku.py
```

Skripti ei tarvitse lisäkirjastoja, pelkkä Python 3.11+ riittää.
Haku käy läpi kaikki tulevat keikat (n. 60 sivua, noin puolitoista minuuttia).

## Tulokset

- **`lista.html`**: luettava lista, joka toimii myös puhelimella:
  - **Uudet julkistukset**: viimeisen 7 päivän aikana listalle ilmestyneet
    keikat, myös kuukausien päässä olevat
  - **Seuraavat 14 päivää** kaupungeittain ja päivittäin. Helsingissä
    kärkivenueiden keikat ensin, muut tiiviinä listana alempana.
  - Merkinnät: `UUSI`, `LOPPUUNMYYTY`, genre
- **`keikat.csv`**: sama taulukkona (aukeaa Excelissä)
- **`data/nahdyt.json`**: skriptin muisti siitä, milloin kukin keikka nähtiin
  ensimmäisen kerran. Menneet ja rajatut keikat poistuvat siitä automaattisesti.

Saman esityksen peräkkäiset näytökset samassa kaupungissa yhdistetään yhdeksi
riviksi, ja jokainen näytös sekä sen loppuunmyynti näkyy erikseen.

## Rajaukset

`rajaukset.toml` määrittelee:

- mitkä keikat jätetään kokonaan pois: laivat, kirkot, klassinen, karaoke,
  jouluesitykset, opiskelijakonsertit ja tietyt venuet
- kärkivenuet (`[karki]`), jotka nostetaan listan alkuun

Tiedostoa voi muokata suoraan GitHubissa.

## Asetukset

Muut asetukset ovat `keikkahaku.py`:n alussa:

- `KAUPUNGIT`: haettavat kaupungit
- `PAIVIA_ETEENPAIN`: kuinka monen päivän keikat listassa näytetään
- `UUSI_PAIVAA`: kuinka monen päivän ajan keikka näkyy uutena julkistuksena

## Miten se toimii

Keikkalista.fi:n kaupunkisivut (`/helsinki`, `/helsinki/sivu/2`, …) sisältävät
keikat koneluettavassa JSON-LD-muodossa (`MusicEvent`). Sivun sisäisestä
datasta haetaan lisäksi genre, hinta, kellonaika ja tieto loppuunmyynnistä.

"Uusi julkistus" tarkoittaa keikkaa, joka on ilmestynyt keikkalista.fi:hin
edellisen ajon jälkeen. Sivusto voi olla jäljessä varsinaisesta julkistuksesta.
