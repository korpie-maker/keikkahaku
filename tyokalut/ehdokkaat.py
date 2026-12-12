"""Ehdotusten esikarsinta /ehdota-komentoa varten (ei verkkohakuja).

Lukee keikat.csv:n, data/artistilista.md:n, data/valinnat.csv:n ja
festivaalikortit, ja tulostaa:
  1. keikkaehdokkaat halvoilla signaaleilla pisteytettyinä
  2. festivaalit järjestettynä artistilistan osumien mukaan

Pisteet ovat vain karsintaa varten: lopullisen arvion (vahva / mahdollinen /
epätodennäköinen) tekee Claude makuprofiilin pisteytysohjeella.

Käyttö: python3 tyokalut/ehdokkaat.py [--max 30] [--alkaen VVVV-KK-PP]
"""

import argparse
import datetime
import csv
import glob
import os
import re
import tomllib
import unicodedata

JUURI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Genrepisteet makuprofiilin linjoista (keikkalista.fi:n genret).
GENREPISTEET = {
    "jazz-blues": 3,     # UK-jazz ja jazz-funk: vahvin linja
    "elektroninen": 2,   # elektroninen liveshow (perusklubitekno ei varma)
    "rock": 2,           # live-energia, proge ja psykedelia, alternative
    "punk": 2,
    "hiphop": 2,         # räp livenä
    "pop": 1,
    "metal": 1,          # Havukruunu valittu, raskas ja hidas ei varma
    "blues": 1,
    "folk": 0,           # hiljainen indie-folk ei varma osuma
    "": 0,
    "muu": -1,
    "iskelma": -3,
}

# Festivaalien lyhyet nimet, joilla ne mainitaan artistilistassa.
ALIAKSET = {
    "bilbao-bbk-live": ["BBK Live", "BBK"],
    "primavera-barcelona": ["Primavera BCN", "Primavera Bits", "Primavera Barcelona"],
    "oya": ["Øya"],
}


def normalisoi(teksti):
    teksti = unicodedata.normalize("NFKD", teksti.lower())
    return "".join(m for m in teksti if not unicodedata.combining(m))


def sisaltaa_nimen(teksti, nimi, taivutus=False):
    """Koko nimi tekstissä. taivutus=True sallii suomen päätteet
    (esim. "Rock Werchteristä")."""
    loppu = "" if taivutus else r"(?!\w)"
    kuvio = r"(?<!\w)" + re.escape(normalisoi(nimi)) + loppu
    return re.search(kuvio, normalisoi(teksti)) is not None


def festivaalin_aliakset(tunnus, nimi, otsikko):
    aliakset = {nimi, re.sub(r"\s+\d{4}$", "", otsikko)} | set(ALIAKSET.get(tunnus, []))
    for a in list(aliakset):
        lyhyt = re.sub(r"\s+(Jazz\s+)?(Music\s+)?(Festival|Festivalen)$", "", a)
        aliakset.add(lyhyt)
    return [a for a in aliakset if len(a) >= 3]


def lue_taulukko(osio):
    """Markdown-taulukon rivit listoina (otsikkorivi ja erotin pois)."""
    rivit = []
    for rivi in osio.splitlines():
        if not rivi.startswith("|") or rivi.startswith("|---"):
            continue
        solut = [s.strip() for s in rivi.strip().strip("|").split("|")]
        if solut and solut[0] != "Artisti":
            rivit.append(solut)
    return rivit


def lue_artistilista():
    teksti = open(os.path.join(JUURI, "data/artistilista.md"), encoding="utf-8").read()
    osiot = re.split(r"\n## ", teksti)
    nostetut, ehka, ohi = [], [], []
    for osio in osiot:
        otsikko = osio.splitlines()[0]
        if otsikko.startswith("Ehkä"):
            ehka = lue_taulukko(osio)
        elif otsikko.startswith("Ehdotettu"):
            ohi = lue_taulukko(osio)
        elif otsikko.startswith("# Artistilista"):
            nostetut = lue_taulukko(osio)
    return nostetut, ehka, ohi


def lue_valinnat():
    polku = os.path.join(JUURI, "data/valinnat.csv")
    with open(polku, encoding="utf-8-sig") as f:
        return [r["artisti"] for r in csv.DictReader(f)]


def keikkaehdokkaat(nostetut, ehka, ohi, valitut, enintaan, alkaen):
    with open(os.path.join(JUURI, "keikat.csv"), encoding="utf-8-sig") as f:
        keikat = list(csv.DictReader(f))
    tulos = []
    for k in keikat:
        teksti = f"{k['artisti']} {k['tapahtuma']}"
        if k["paivamaara"] < alkaen or "PERUTTU" in teksti.upper():
            continue
        if any(sisaltaa_nimen(teksti, v) for v in valitut):
            continue  # jo valittu
        pisteet, syyt = 0, []
        for rivi in nostetut:
            if sisaltaa_nimen(teksti, rivi[0]):
                pisteet += 10
                syyt.append(f"artistilistalla: {rivi[0]}")
        for rivi in ehka:
            if sisaltaa_nimen(teksti, rivi[0]):
                pisteet += 5
                syyt.append(f"ehkä-listalla: {rivi[0]}")
        for rivi in ohi:
            if sisaltaa_nimen(teksti, rivi[0]):
                syyt.append(f"ohi mennyt aiemmin: {rivi[0]}")
        maat = re.findall(r"\(([A-Z]{2,3}(?:/[A-Z]{2,3})*)\)", k["tapahtuma"])
        if maat:
            pisteet += 3
            syyt.append("ulkomainen (" + ", ".join(maat) + ")")
        genrepisteet = GENREPISTEET.get(k["genre"], 0)
        pisteet += genrepisteet
        if k["genre"]:
            syyt.append(f"genre {k['genre']} ({genrepisteet:+d})")
        if k["osio"] == "kärki" and k["kaupunki"] == "Helsinki":
            pisteet += 2
            syyt.append("kärkivenue")
        if k["osio"] == "uusi julkistus" or k["nahty_ensin"] == k.get("paivamaara"):
            pisteet += 2
            syyt.append("uusi julkistus")
        if k["loppuunmyyty"]:
            syyt.append(f"loppuunmyyty: {k['loppuunmyyty']}")
        tulos.append((pisteet, k, syyt))
    tulos.sort(key=lambda t: (-t[0], t[1]["paivamaara"]))
    return tulos[:enintaan], len(keikat)


def festivaaliosumat(nostetut):
    lista = tomllib.load(open(os.path.join(JUURI, "festivaalit/lista.toml"), "rb"))
    nimet = {f["tunnus"]: f["nimi"] for f in lista["festivaali"]}
    tulos = []
    for polku in sorted(glob.glob(os.path.join(JUURI, "festivaalit/*.md"))):
        tunnus = os.path.basename(polku)[:-3]
        if tunnus == "yhteenveto":
            continue
        teksti = open(polku, encoding="utf-8").read()
        lineup = re.search(r"\n## Lineup.*?(?=\n## |\Z)", teksti, re.S)
        if not lineup:
            continue
        aliakset = festivaalin_aliakset(
            tunnus, nimet.get(tunnus, tunnus), teksti.splitlines()[0].lstrip("# "))
        uudet, tunnetut = [], []
        for rivi in nostetut:
            if sisaltaa_nimen(lineup.group(0), rivi[0]):
                huom = " ".join(rivi[1:])
                if any(sisaltaa_nimen(huom, a, taivutus=True) for a in aliakset):
                    tunnetut.append(rivi[0])
                else:
                    uudet.append(rivi[0])
        if uudet or tunnetut:
            tulos.append((tunnus, nimet.get(tunnus, tunnus), uudet, tunnetut))
    tulos.sort(key=lambda t: (-len(t[2]), -len(t[3])))
    return tulos


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max", type=int, default=30, help="keikkaehdokkaiden määrä")
    parser.add_argument("--alkaen", default=None,
                        help="ensimmäinen päivä (VVVV-KK-PP), oletus huominen")
    args = parser.parse_args()
    alkaen = args.alkaen or (datetime.date.today() + datetime.timedelta(days=1)).isoformat()

    nostetut, ehka, ohi = lue_artistilista()
    valitut = lue_valinnat()

    ehdokkaat, kaikki = keikkaehdokkaat(nostetut, ehka, ohi, valitut, args.max, alkaen)
    print(f"# Keikkaehdokkaat ({len(ehdokkaat)} / {kaikki} keikkaa)\n")
    for pisteet, k, syyt in ehdokkaat:
        klo = f" {k['klo']}" if k["klo"] else ""
        print(f"- [{pisteet}] {k['paivamaara']}{klo} {k['tapahtuma']} | {k['venue']}, "
              f"{k['kaupunki']} | {'; '.join(syyt)} | {k['linkki']}")

    print("\n# Festivaalit artistilistan osumien mukaan\n")
    print("uudet = artistia ei ole nostettu tältä festivaalilta (uusi yhteys)")
    print("tunnetut = nostettu tältä festivaalilta tai jo mainittu artistilistassa\n")
    for tunnus, nimi, uudet, tunnetut in festivaaliosumat(nostetut):
        print(f"- {nimi} ({tunnus}): uudet {len(uudet)}, tunnetut {len(tunnetut)}"
              f" | uudet: {', '.join(uudet) or '-'} | tunnetut: {', '.join(tunnetut) or '-'}")


if __name__ == "__main__":
    main()
