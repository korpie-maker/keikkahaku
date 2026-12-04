"""Hakee keikkalista.fi:stä tulevat keikat valituista kaupungeista,
rajaa ne rajaukset.toml-tiedoston mukaan ja tallentaa CSV-tiedostoon.

Ajo:  python keikkahaku.py
Tulos: keikat.csv
"""

import csv
import json
import re
import time
import tomllib
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

# --- Asetukset -------------------------------------------------------------

KAUPUNGIT = ["helsinki", "tampere", "turku"]
PAIVIA_ETEENPAIN = 14          # kuinka monen päivän keikat haetaan
TULOSTIEDOSTO = "keikat.csv"
RAJAUSTIEDOSTO = Path(__file__).with_name("rajaukset.toml")
TAUKO_SEKUNTIA = 1.0           # tauko sivuhakujen välissä (ei kuormiteta sivustoa)
MAKS_SIVUJA = 60               # turvaraja, ettei haku jää ikuiseen silmukkaan

PERUS_URL = "https://www.keikkalista.fi"
USER_AGENT = "Mozilla/5.0 (keikkahaku)"

# ---------------------------------------------------------------------------
# 1. Haku ja jäsennys
# ---------------------------------------------------------------------------


def hae_sivu(url: str) -> str:
    """Hakee yhden sivun HTML:n."""
    pyynto = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(pyynto, timeout=30) as vastaus:
        return vastaus.read().decode("utf-8")


def _kay_lapi(olio, tulos: list):
    """Kerää sisäkkäisestä JSON-rakenteesta kaikki MusicEvent-objektit."""
    if isinstance(olio, dict):
        if olio.get("@type") == "MusicEvent":
            tulos.append(olio)
        for arvo in olio.values():
            _kay_lapi(arvo, tulos)
    elif isinstance(olio, list):
        for arvo in olio:
            _kay_lapi(arvo, tulos)


def jsonld_keikat(html: str) -> list[dict]:
    """Sivun JSON-LD-data: keikkalista.fi-linkki, esiintyjät, myyntitilanne."""
    keikat: list[dict] = []
    for lohko in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', html, re.S
    ):
        try:
            _kay_lapi(json.loads(lohko), keikat)
        except json.JSONDecodeError:
            continue
    return keikat


def lisatiedot(html: str) -> dict:
    """Sivun sisäinen data, jossa on mm. genre, hinta ja kellonaika.

    Palauttaa sanakirjan, jonka avain on (nimi, päivä, venue).
    """
    osat = re.findall(r'self\.__next_f\.push\(\[1,(".*?")\]\)</script>', html, re.S)
    teksti = "".join(json.loads(o) for o in osat)
    dekooderi = json.JSONDecoder()
    tiedot = {}
    for osuma in re.finditer(r'\{"title"', teksti):
        try:
            olio, _ = dekooderi.raw_decode(teksti, osuma.start())
        except json.JSONDecodeError:
            continue
        if "start_date" in olio:
            avain = (olio["title"], olio["start_date"], olio.get("venue_name", ""))
            tiedot.setdefault(avain, olio)
    return tiedot


def lue_paiva(arvo: str) -> date:
    """startDate voi olla '2026-12-04' tai '2026-12-04T20:00:00+03:00'."""
    return datetime.fromisoformat(arvo).date() if "T" in arvo else date.fromisoformat(arvo)


def on_loppuunmyyty(keikka: dict, lisa: dict) -> bool:
    tarjous = keikka.get("offers") or {}
    if isinstance(tarjous, list):
        tarjous = tarjous[0] if tarjous else {}
    return (
        "SoldOut" in str(tarjous.get("availability", ""))
        or "loppuunmyyty" in str(lisa.get("price", "")).lower()
        or "loppuunmyyty" in keikka.get("name", "").lower()
    )


def muunna(keikka: dict, lisa: dict) -> dict:
    """Yhdistää JSON-LD:n ja lisätiedot yhdeksi keikaksi."""
    paikka = keikka.get("location") or {}
    osoite = paikka.get("address") or {}
    esiintyjat = keikka.get("performer") or []
    if isinstance(esiintyjat, dict):
        esiintyjat = [esiintyjat]
    artisti = ", ".join(e.get("name", "") for e in esiintyjat if e.get("name"))
    alku = keikka.get("startDate", "")
    nimi = keikka.get("name", "").replace("­", "")   # näkymättömät tavutusmerkit pois

    return {
        "artisti": (artisti or nimi).replace("­", ""),
        "tapahtuma": nimi,
        "venue": paikka.get("name", ""),
        "kaupunki": osoite.get("addressLocality", "") or lisa.get("venue_city", ""),
        "paiva": lue_paiva(alku),
        "klo": lisa.get("start_time") or (alku[11:16] if "T" in alku else ""),
        "genre": lisa.get("genre") or "",
        "hinta": lisa.get("price") or "",
        "loppuunmyyty": on_loppuunmyyty(keikka, lisa),
        "linkki": keikka.get("url", ""),
    }


def hae_kaupunki(kaupunki: str, alku: date, loppu: date) -> list[dict]:
    """Käy kaupungin sivuja läpi, kunnes keikat menevät aikarajan yli."""
    tulos = []
    for sivu in range(1, MAKS_SIVUJA + 1):
        url = f"{PERUS_URL}/{kaupunki}" + (f"/sivu/{sivu}" if sivu > 1 else "")
        html = hae_sivu(url)
        keikat = jsonld_keikat(html)
        if not keikat:
            break
        lisat = lisatiedot(html)

        ohi_aikarajan = False
        for keikka in keikat:
            if not keikka.get("startDate"):
                continue
            paiva = lue_paiva(keikka["startDate"])
            if paiva > loppu:
                ohi_aikarajan = True
                continue
            if paiva >= alku:
                avain = (
                    keikka.get("name", ""),
                    paiva.isoformat(),
                    (keikka.get("location") or {}).get("name", ""),
                )
                tulos.append(muunna(keikka, lisat.get(avain, {})))

        print(f"  {kaupunki} sivu {sivu}: {len(keikat)} keikkaa")
        if ohi_aikarajan:
            break
        time.sleep(TAUKO_SEKUNTIA)
    return tulos


# ---------------------------------------------------------------------------
# 2. Rajaukset
# ---------------------------------------------------------------------------


def lue_rajaukset() -> dict:
    with open(RAJAUSTIEDOSTO, "rb") as f:
        return tomllib.load(f)


def _sisaltaa(teksti: str, sanat: list[str]) -> str | None:
    """Palauttaa ensimmäisen sanan, joka löytyy tekstistä (kirjainkoolla ei väliä)."""
    pieni = teksti.lower()
    for sana in sanat:
        if sana.lower() in pieni:
            return sana
    return None


def poiston_syy(k: dict, r: dict) -> str | None:
    """Kertoo miksi keikka rajataan pois, tai None jos se pidetään."""
    nimi = f"{k['tapahtuma']} {k['artisti']}"
    if _sisaltaa(k["venue"], r.get("poistettavat_venuet", [])):
        return "venue"
    if _sisaltaa(k["venue"], r.get("laivat", [])):
        return "laiva"
    if _sisaltaa(k["venue"], r.get("kirkot", [])):
        return "kirkko"
    if k["genre"] in r.get("poistettavat_genret", []):
        return f"genre: {k['genre']}"
    if not k["genre"] and "klassinen" in r.get("poistettavat_genret", []):
        if any(re.search(rf"\b{re.escape(s)}", nimi, re.I) for s in r.get("klassinen_sanat", [])):
            return "genre: klassinen (nimen perusteella)"
    if _sisaltaa(nimi, r.get("karaoke", [])):
        return "karaoke"
    if any(re.search(m, nimi, re.I) for m in r.get("joulu", [])):
        return "joulu"
    if _sisaltaa(nimi, r.get("opiskelijakonsertit", [])):
        return "opiskelijakonsertti"
    return None


# ---------------------------------------------------------------------------
# 3. Peräkkäisten esitysten yhdistäminen
# ---------------------------------------------------------------------------


def perusnimi(tapahtuma: str) -> str:
    """'Loppuunmyyty X: Show (klo 19:00)' -> 'x: show'"""
    nimi = re.sub(r"\(klo \d{1,2}[:.]\d{2}\)", "", tapahtuma, flags=re.I)
    nimi = re.sub(r"^loppuunmyyty\s*", "", nimi.strip(), flags=re.I)
    return re.sub(r"\s+", " ", nimi).strip().lower()


def esitysteksti(k: dict) -> str:
    teksti = f"{k['paiva'].day}.{k['paiva'].month}."
    if k["klo"]:
        teksti += f" klo {k['klo']}"
    if k["loppuunmyyty"]:
        teksti += " LOPPUUNMYYTY"
    return teksti


def yhdista_perakkaiset(keikat: list[dict]) -> list[dict]:
    """Yhdistää saman esityksen peräkkäiset (enintään päivän välein olevat)
    esitykset samassa kaupungissa yhdeksi riviksi."""
    keikat = sorted(keikat, key=lambda k: (k["kaupunki"], perusnimi(k["tapahtuma"]), k["paiva"], k["klo"]))
    ryhmat: list[list[dict]] = []
    for k in keikat:
        edellinen = ryhmat[-1][-1] if ryhmat else None
        if (
            edellinen
            and edellinen["kaupunki"] == k["kaupunki"]
            and perusnimi(edellinen["tapahtuma"]) == perusnimi(k["tapahtuma"])
            and (k["paiva"] - edellinen["paiva"]).days <= 1
        ):
            ryhmat[-1].append(k)
        else:
            ryhmat.append([k])

    rivit = []
    for ryhma in ryhmat:
        eka = ryhma[0]
        loppuunmyytyja = sum(k["loppuunmyyty"] for k in ryhma)
        if loppuunmyytyja == 0:
            tilanne = ""
        elif loppuunmyytyja == len(ryhma):
            tilanne = "kaikki" if len(ryhma) > 1 else "kyllä"
        else:
            tilanne = f"{loppuunmyytyja}/{len(ryhma)}"
        venuet = list(dict.fromkeys(k["venue"] for k in ryhma))
        rivit.append({
            "paivamaara": eka["paiva"].isoformat(),
            "klo": eka["klo"],
            "artisti": eka["artisti"],
            "tapahtuma": re.sub(r"\s*\(klo \d{1,2}[:.]\d{2}\)", "", eka["tapahtuma"]),
            "venue": " / ".join(venuet),
            "kaupunki": eka["kaupunki"],
            "genre": eka["genre"],
            "esityksia": len(ryhma),
            "esitykset": ", ".join(esitysteksti(k) for k in ryhma),
            "loppuunmyyty": tilanne,
            "hinta": eka["hinta"],
            "linkki": eka["linkki"],
        })
    return sorted(rivit, key=lambda r: (r["paivamaara"], r["klo"], r["kaupunki"]))


# ---------------------------------------------------------------------------


def main():
    alku = date.today()
    loppu = alku + timedelta(days=PAIVIA_ETEENPAIN)
    print(f"Haetaan keikat {alku} – {loppu}")

    kaikki = []
    for kaupunki in KAUPUNGIT:
        kaikki.extend(hae_kaupunki(kaupunki, alku, loppu))
    kaikki = list({k["linkki"]: k for k in kaikki}.values())   # tuplat pois

    rajaukset = lue_rajaukset()
    pidetyt, syyt = [], {}
    for k in kaikki:
        syy = poiston_syy(k, rajaukset)
        if syy:
            syyt[syy] = syyt.get(syy, 0) + 1
        else:
            pidetyt.append(k)

    rivit = yhdista_perakkaiset(pidetyt)

    with open(TULOSTIEDOSTO, "w", newline="", encoding="utf-8-sig") as f:
        kenttanimet = list(rivit[0].keys()) if rivit else ["artisti"]
        kirjoittaja = csv.DictWriter(f, fieldnames=kenttanimet)
        kirjoittaja.writeheader()
        kirjoittaja.writerows(rivit)

    print(f"\nHaettu {len(kaikki)} keikkaa, rajattu pois {len(kaikki) - len(pidetyt)}:")
    for syy, maara in sorted(syyt.items(), key=lambda x: -x[1]):
        print(f"  {syy}: {maara}")
    print(f"Jäljelle {len(pidetyt)} esitystä -> {len(rivit)} riviä tiedostoon {TULOSTIEDOSTO}")


if __name__ == "__main__":
    main()
