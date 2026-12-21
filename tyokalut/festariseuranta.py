"""Festivaalien viikkoseuranta (malli A, sovittu 21.12.2026).

Hakee seurattavien festivaalien viralliset sivut, poimii niistä näkyvän
tekstin ja vertaa edelliseen kertaan. Tulos on raportti
`festivaalit/seuranta.md`: mitkä festivaalit muuttuivat ja mitä rivejä
tuli lisää. Skripti ei käytä tekoälyä; Claude päivittää kortit vain niille
festivaaleille, jotka käyttäjä raportista valitsee.

Seurataan: muun Euroopan festivaalit ja Suomen kori 1 joka viikko, Suomen
kori 2 joka toinen viikko (`festivaalit/lista.toml`). Festivaalille voi antaa listassa kentän
`seuranta = ["url", ...]`, jolloin seurataan niitä sivuja etusivun sijaan
(esim. lineup- ja lippusivu).

Käyttö:
    python3 tyokalut/festariseuranta.py            # hakee sivut verkosta
    python3 tyokalut/festariseuranta.py --valimuisti DIR
        # käyttää DIR:iin tallennettuja sivuja (testaus) ja tallentaa
        # sinne uudet haut
"""

import argparse
import datetime
import hashlib
import html.parser
import os
import re
import subprocess
import sys
import time
import tomllib
import urllib.error
import urllib.request

JUURI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTA = os.path.join(JUURI, "festivaalit", "lista.toml")
KUVAT = os.path.join(JUURI, "data", "festariseuranta")
RAPORTTI = os.path.join(JUURI, "festivaalit", "seuranta.md")
USER_AGENT = ("keikkahaku-festariseuranta/1.0 "
              "(https://github.com/korpie-maker/keikkahaku)")

# Rivit, joissa on näitä sanoja, nostetaan raportissa kärkeen.
AVAINSANAT = re.compile(
    r"line-?up|artist|esiinty|ohjelma|programm|cartel|announce|julkist|"
    r"ticket|lippu|liput|billet|entrad|karten|bilet|sold.?out|loppuunmyy|"
    r"€|eur\b|£|kr\b|dkk|nok|sek|zł|pln|tier|early.?bird|ennakko",
    re.I)
# Toistuvaa sivuroskaa, jota ei verrata.
ROSKA = re.compile(
    r"cookie|eväste|privacy|tietosuoja|newsletter|uutiskirje|©|copyright|"
    r"all rights reserved|javascript", re.I)
LOHKOT = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "br", "tr",
          "td", "th", "section", "article", "header", "footer", "a", "span",
          "dt", "dd", "option", "button", "figcaption", "title"}
OHITA = {"script", "style", "noscript", "svg", "template", "iframe"}
OHUT_RAJA = 15  # rivejä vähemmän: sivu luultavasti vaatii selaimen


class Tekstiksi(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.osat, self.syvyys = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in OHITA:
            self.syvyys += 1
        elif tag in LOHKOT:
            self.osat.append("\n")

    def handle_endtag(self, tag):
        if tag in OHITA:
            self.syvyys = max(0, self.syvyys - 1)
        elif tag in LOHKOT:
            self.osat.append("\n")

    def handle_data(self, data):
        if not self.syvyys:
            self.osat.append(data)


def rivit(html_teksti: str) -> list[str]:
    p = Tekstiksi()
    p.feed(html_teksti)
    return siivoa("".join(p.osat))


def siivoa(teksti: str) -> list[str]:
    tulos, nahty = [], set()
    for rivi in teksti.split("\n"):
        rivi = " ".join(rivi.split())
        if len(rivi) < 3 or ROSKA.search(rivi) or rivi in nahty:
            continue
        nahty.add(rivi)
        tulos.append(rivi)
    return tulos


def hae(url: str, valimuisti: str | None) -> str:
    if valimuisti:
        polku = os.path.join(valimuisti, hashlib.sha1(url.encode()).hexdigest() + ".html")
        if os.path.exists(polku):
            return open(polku, encoding="utf-8").read()
    pyynto = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT, "Accept-Language": "fi,en;q=0.8"})
    tauot = [10, 30]
    for yritys in range(len(tauot) + 1):
        try:
            with urllib.request.urlopen(pyynto, timeout=30) as v:
                teksti = v.read().decode(v.headers.get_content_charset() or "utf-8", "replace")
            break
        except urllib.error.HTTPError as virhe:
            if virhe.code < 500 or yritys == len(tauot):
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if yritys == len(tauot):
                raise
        time.sleep(tauot[yritys])
    if valimuisti:
        os.makedirs(valimuisti, exist_ok=True)
        open(polku, "w", encoding="utf-8").write(teksti)
    return teksti


def hae_selaimella(url: str, valimuisti: str | None) -> str:
    """Sivut, jotka rakentuvat vasta selaimessa (lista.toml: selain = true)."""
    if valimuisti:
        polku = os.path.join(valimuisti, hashlib.sha1(("selain:" + url).encode()).hexdigest() + ".txt")
        if os.path.exists(polku):
            return open(polku, encoding="utf-8").read()
    teksti = subprocess.run(
        ["node", os.path.join(JUURI, "tyokalut", "sivun_teksti.js"), url],
        capture_output=True, text=True, timeout=120, check=True).stdout
    if valimuisti:
        os.makedirs(valimuisti, exist_ok=True)
        open(polku, "w", encoding="utf-8").write(teksti)
    return teksti


def seurattavat(kori2: bool) -> list[dict]:
    lista = tomllib.load(open(LISTA, "rb"))["festivaali"]
    return [f for f in lista
            if f.get("tila") == "aktiivinen" and (f.get("sivu") or f.get("seuranta"))
            and (f["maa"] != "Suomi" or f.get("kori") == 1 or (kori2 and f.get("kori") == 2))]


def lyhenna(rivi: str, n: int = 140) -> str:
    return rivi if len(rivi) <= n else rivi[:n - 1] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--valimuisti")
    ap.add_argument("--kori2", action="store_true",
                    help="ota Suomen kori 2 mukaan (oletus: parillisilla viikoilla)")
    args = ap.parse_args()
    os.makedirs(KUVAT, exist_ok=True)
    tanaan = datetime.date.today()
    # Kakkoskori joka toinen viikko (käyttäjä 21.12.2026; rytmiä voi muuttaa)
    kori2 = args.kori2 or tanaan.isocalendar().week % 2 == 0

    muuttuneet, ennallaan, uudet, ohuet, virheet = [], [], [], [], []
    for f in seurattavat(kori2):
        tunnus = f["tunnus"]
        urlit = f.get("seuranta") or [f["sivu"]]
        nyt, virhe = [], None
        for url in urlit:
            try:
                uudet_rivit = (siivoa(hae_selaimella(url, args.valimuisti)) if f.get("selain")
                               else rivit(hae(url, args.valimuisti)))
                nyt += [r for r in uudet_rivit if r not in nyt]
            except Exception as e:  # yksi festivaali ei kaada koko ajoa
                virhe = f"{url}: {e}"
            if not args.valimuisti:
                time.sleep(1)
        if virhe and not nyt:
            virheet.append((f, virhe))
            continue
        polku = os.path.join(KUVAT, tunnus + ".txt")
        vanha = open(polku, encoding="utf-8").read().splitlines() if os.path.exists(polku) else None
        open(polku, "w", encoding="utf-8").write("\n".join(nyt) + "\n")
        if len(nyt) < OHUT_RAJA:
            ohuet.append((f, len(nyt)))
        if vanha is None:
            uudet.append(f)
            continue
        vanhat = set(vanha)
        lisatty = [r for r in nyt if r not in vanhat]
        poistettu = [r for r in vanha if r not in set(nyt)]
        if not lisatty and not poistettu:
            ennallaan.append(f)
            continue
        tarkeat = [r for r in lisatty if AVAINSANAT.search(r)]
        muuttuneet.append((f, lisatty, poistettu, tarkeat))

    # Pienet muutokset (enintään 2 uutta riviä, ei avainsanoja) ovat usein
    # vaihtuva uutisnosto tai sivun tekninen rivi: ne vain mainitaan.
    pienet = [t for t in muuttuneet if len(t[1]) <= 2 and not t[3]]
    muuttuneet = [t for t in muuttuneet if t not in pienet]
    muuttuneet.sort(key=lambda t: (-len(t[3]), -len(t[1])))
    o = [f"# Festivaalien viikkoseuranta {tanaan.day}.{tanaan.month}.{tanaan.year}", "",
         "Skriptin tuottama (`tyokalut/festariseuranta.py`). Vertailu edelliseen "
         "ajoon; aiemmat raportit löytyvät gitin historiasta. Valitse "
         "kiinnostavat, niin Claude päivittää niiden kortit.", "",
         f"Seurattu {len(muuttuneet) + len(pienet) + len(ennallaan) + len(uudet) + len(virheet)}: "
         f"muuttui {len(muuttuneet)}, pieniä muutoksia {len(pienet)}, ennallaan {len(ennallaan)}, "
         f"ensimmäinen kerta {len(uudet)}, virhe {len(virheet)}. "
         + ("Suomen kakkoskori mukana (joka toinen viikko)." if kori2
            else "Suomen kakkoskori ei mukana tällä viikolla."), ""]
    if muuttuneet:
        o += ["## Muuttuneet", ""]
        for f, lis, pois, tarkeat in muuttuneet:
            o.append(f"### {f['nimi']} ({f.get('kaupunki', '')}, {f['maa']})"
                     + (" · kakkoskori" if f.get("kori") == 2 else ""))
            o.append(f"+{len(lis)} / −{len(pois)} riviä · "
                     f"[sivu]({(f.get('seuranta') or [f['sivu']])[0]})")
            nayta = tarkeat[:8] + [r for r in lis if r not in tarkeat][:max(0, 8 - len(tarkeat))]
            o += [f"- {lyhenna(r)}" for r in nayta]
            if len(lis) > len(nayta):
                o.append(f"- … ja {len(lis) - len(nayta)} muuta uutta riviä")
            o.append("")
    if pienet:
        o += ["## Pienet muutokset (luultavasti ei uutta)", ""]
        o += [f"- {f['nimi']}: " + (" · ".join(lyhenna(r, 80) for r in lis)
                                      or f"vain poistuneita rivejä ({len(pois)})")
              for f, lis, pois, _ in pienet] + [""]
    if virheet:
        o += ["## Haku epäonnistui", ""]
        o += [f"- {f['nimi']}: {lyhenna(v, 200)}" for f, v in virheet] + [""]
    if ohuet:
        o += ["## Ohuet sivut (tarkista; tarvittaessa `seuranta`-osoite tai `selain = true`)", ""]
        o += [f"- {f['nimi']}: {n} riviä" for f, n in ohuet] + [""]
    if uudet:
        o += ["## Ensimmäinen kerta (ei vertailukohtaa)", "",
              ", ".join(f["nimi"] for f in uudet), ""]
    if ennallaan:
        o += ["## Ennallaan", "", ", ".join(f["nimi"] for f in ennallaan), ""]
    open(RAPORTTI, "w", encoding="utf-8").write("\n".join(o))
    print("\n".join(o[:6]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
