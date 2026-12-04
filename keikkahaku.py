"""Hakee keikkalista.fi:stä tulevat keikat valituista kaupungeista
ja tallentaa ne CSV-tiedostoon.

Ajo:  python keikkahaku.py
Tulos: keikat.csv
"""

import csv
import json
import re
import time
import urllib.request
from datetime import date, datetime, timedelta

# --- Asetukset -------------------------------------------------------------

KAUPUNGIT = ["helsinki", "tampere", "turku"]
PAIVIA_ETEENPAIN = 14          # kuinka monen päivän keikat haetaan
TULOSTIEDOSTO = "keikat.csv"
TAUKO_SEKUNTIA = 1.0           # tauko sivuhakujen välissä (ei kuormiteta sivustoa)
MAKS_SIVUJA = 60               # turvaraja, ettei haku jää ikuiseen silmukkaan

PERUS_URL = "https://www.keikkalista.fi"
USER_AGENT = "Mozilla/5.0 (keikkahaku)"

# ---------------------------------------------------------------------------


def hae_sivu(url: str) -> str:
    """Hakee yhden sivun HTML:n."""
    pyynto = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(pyynto, timeout=30) as vastaus:
        return vastaus.read().decode("utf-8")


def etsi_keikat(html: str) -> list[dict]:
    """Poimii sivun JSON-LD-datasta kaikki MusicEvent-objektit."""
    lohkot = re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', html, re.S
    )
    keikat = []

    def kay_lapi(olio):
        if isinstance(olio, dict):
            if olio.get("@type") == "MusicEvent":
                keikat.append(olio)
            for arvo in olio.values():
                kay_lapi(arvo)
        elif isinstance(olio, list):
            for arvo in olio:
                kay_lapi(arvo)

    for lohko in lohkot:
        try:
            kay_lapi(json.loads(lohko))
        except json.JSONDecodeError:
            continue
    return keikat


def lue_paiva(arvo: str) -> date:
    """startDate voi olla '2026-12-04' tai '2026-12-04T20:00:00+03:00'."""
    return datetime.fromisoformat(arvo).date() if "T" in arvo else date.fromisoformat(arvo)


def muunna_riviksi(keikka: dict) -> dict:
    """Muuttaa MusicEvent-objektin CSV-riviksi."""
    paikka = keikka.get("location") or {}
    osoite = paikka.get("address") or {}
    esiintyjat = keikka.get("performer") or []
    if isinstance(esiintyjat, dict):
        esiintyjat = [esiintyjat]
    artisti = ", ".join(e.get("name", "") for e in esiintyjat if e.get("name"))

    alku = keikka.get("startDate", "")
    kellonaika = alku[11:16] if "T" in alku else ""

    return {
        "artisti": artisti or keikka.get("name", ""),
        "tapahtuma": keikka.get("name", ""),
        "venue": paikka.get("name", ""),
        "kaupunki": osoite.get("addressLocality", ""),
        "paivamaara": lue_paiva(alku).isoformat(),
        "klo": kellonaika,
        "linkki": keikka.get("url", ""),
    }


def hae_kaupunki(kaupunki: str, alku: date, loppu: date) -> list[dict]:
    """Käy kaupungin sivuja läpi, kunnes keikat menevät aikarajan yli."""
    rivit = []
    for sivu in range(1, MAKS_SIVUJA + 1):
        url = f"{PERUS_URL}/{kaupunki}" + (f"/sivu/{sivu}" if sivu > 1 else "")
        keikat = etsi_keikat(hae_sivu(url))
        if not keikat:
            break

        ohi_aikarajan = False
        for keikka in keikat:
            if not keikka.get("startDate"):
                continue
            paiva = lue_paiva(keikka["startDate"])
            if paiva > loppu:
                ohi_aikarajan = True
                continue
            if paiva >= alku:
                rivit.append(muunna_riviksi(keikka))

        print(f"  {kaupunki} sivu {sivu}: {len(keikat)} keikkaa")
        if ohi_aikarajan:
            break
        time.sleep(TAUKO_SEKUNTIA)
    return rivit


def main():
    alku = date.today()
    loppu = alku + timedelta(days=PAIVIA_ETEENPAIN)
    print(f"Haetaan keikat {alku} – {loppu}")

    kaikki = []
    for kaupunki in KAUPUNGIT:
        kaikki.extend(hae_kaupunki(kaupunki, alku, loppu))

    # Poistetaan tuplat (sama linkki) ja järjestetään päivän mukaan
    uniikit = {r["linkki"]: r for r in kaikki}
    rivit = sorted(uniikit.values(), key=lambda r: (r["paivamaara"], r["klo"], r["kaupunki"]))

    with open(TULOSTIEDOSTO, "w", newline="", encoding="utf-8-sig") as f:
        kirjoittaja = csv.DictWriter(f, fieldnames=list(rivit[0].keys()) if rivit else ["artisti"])
        kirjoittaja.writeheader()
        kirjoittaja.writerows(rivit)

    print(f"Valmis: {len(rivit)} keikkaa tallennettu tiedostoon {TULOSTIEDOSTO}")


if __name__ == "__main__":
    main()
