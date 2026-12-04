# keikkahaku

Hakee [keikkalista.fi](https://www.keikkalista.fi):stä Helsingin, Tampereen ja Turun
keikat seuraavalle 14 päivälle ja tallentaa ne CSV-tiedostoon.

## Käyttö

```bash
python keikkahaku.py
```

Tulos tallentuu tiedostoon `keikat.csv` (sarakkeet: artisti, tapahtuma, venue,
kaupunki, paivamaara, klo, linkki). Tiedosto aukeaa Excelissä ääkkösineen.

Skripti ei tarvitse lisäkirjastoja, pelkkä Python 3.11+ riittää.

## Asetukset

Asetukset ovat `keikkahaku.py`:n alussa:

- `KAUPUNGIT`: haettavat kaupungit
- `PAIVIA_ETEENPAIN`: kuinka monen päivän keikat haetaan
- `TULOSTIEDOSTO`: tulostiedoston nimi

## Miten se toimii

Keikkalista.fi:n kaupunkisivut (`/helsinki`, `/helsinki/sivu/2`, …) sisältävät
keikat koneluettavassa JSON-LD-muodossa (`MusicEvent`). Skripti käy sivuja läpi
päivämääräjärjestyksessä ja lopettaa, kun keikat menevät aikarajan yli.
