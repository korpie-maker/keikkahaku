---
name: loppuunmyynti
description: Tarkistaa valittujen keikkojen lipputilanteen uudelleen juuri ennen julkaisua (ilman taustapakettien uusimista). Käytä, kun käyttäjä kirjoittaa /loppuunmyynti.
disable-model-invocation: true
---

# /loppuunmyynti

1. Jos käyttäjä ei nimeä keikkoja, ota ne viimeisimmästä tiedostosta
   `valinnat/*.md`.
2. Poimi keikkojen tiedot tiedostosta `keikat.csv`.
3. Käynnistä yksi `loppuunmyynti`-apuagentti kaikille keikoille (jos tyyppiä
   ei ole, `general-purpose` + ohjeet tiedostosta `.claude/agents/loppuunmyynti.md`).
4. Päivitä taulukko valinnat-tiedostoon (lisää uusi tarkistus, älä poista vanhaa),
   commitoi ja pushaa.
   Jos keikalla on tapahtumarivi (`tapahtumat/keikat.toml`), päivitä sen
   `tila` ja `tarkistettu` ja aja `python3 tyokalut/kortit.py`.
5. Näytä käyttäjälle taulukko ja kerro, mikä muuttui edellisestä tarkistuksesta.
