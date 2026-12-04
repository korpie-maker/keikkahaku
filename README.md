# keikkahaku

Hakee [keikkalista.fi](https://www.keikkalista.fi):stä Helsingin, Tampereen ja Turun
keikat seuraavalle 14 päivälle ja tallentaa ne CSV-tiedostoon.

## Käyttö

```bash
python keikkahaku.py
```

Tulos tallentuu tiedostoon `keikat.csv`, joka aukeaa Excelissä ääkkösineen.
Sarakkeet: paivamaara, klo, artisti, tapahtuma, venue, kaupunki, genre,
esityksia, esitykset, loppuunmyyty, hinta, linkki.

Saman esityksen peräkkäiset näytökset samassa kaupungissa yhdistetään yhdeksi
riviksi. Sarakkeessa `esitykset` näkyy jokainen näytös erikseen, ja
loppuunmyydyt on merkitty tekstillä LOPPUUNMYYTY.

Skripti ei tarvitse lisäkirjastoja, pelkkä Python 3.11+ riittää.

## Rajaukset

Mitkä keikat jätetään pois, määritellään tiedostossa `rajaukset.toml`:
venuet, laivat, kirkot, genret (esim. klassinen), karaoke, jouluesitykset ja
opiskelijakonsertit. Tiedostoa voi muokata suoraan GitHubissa.

## Asetukset

Muut asetukset ovat `keikkahaku.py`:n alussa:

- `KAUPUNGIT`: haettavat kaupungit
- `PAIVIA_ETEENPAIN`: kuinka monen päivän keikat haetaan
- `TULOSTIEDOSTO`: tulostiedoston nimi

## Miten se toimii

Keikkalista.fi:n kaupunkisivut (`/helsinki`, `/helsinki/sivu/2`, …) sisältävät
keikat koneluettavassa JSON-LD-muodossa (`MusicEvent`). Skripti käy sivuja läpi
päivämääräjärjestyksessä ja lopettaa, kun keikat menevät aikarajan yli.
Sivun sisäisestä datasta haetaan lisäksi genre, hinta, kellonaika ja tieto
loppuunmyynnistä.
