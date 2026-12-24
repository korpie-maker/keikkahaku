"""Lukee ja tarkistaa saitin sisällön ja tekee siitä esikatselun.

    python3 tyokalut/kortit.py                      tarkistus
    python3 tyokalut/kortit.py --esikatselu X.html  tarkistus + esikatselu

Kolme tyyppiä (muistiinpanot/saitti.md, "Korttien tietomalli"):
tapahtumat/*.toml, nostot/*.md, festivaalisivut/*.md. Ei muuta kortteja.
Paluukoodi 1, jos virheitä. Luonnoksen puute on huomautus, julkaistun virhe.
"""
import argparse
import base64
import html
import re
import sys
import tomllib
from datetime import date
from pathlib import Path

JUURI = Path(__file__).resolve().parent.parent
TYYPIT = {"keikka", "kotimaan-festari", "euroopan-festari"}
TILAT = {"julkistettu", "vapaa pääsy", "myynnissä", "vähissä", "loppuunmyyty", "peruttu", "siirretty", "tuntematon"}
JULKAISUTILAT = {"luonnos", "julkaistu", "piilotettu"}
RIVI_PAKOLLISET = ["tunnus", "nimi", "tyyppi", "alkaa", "paikka", "kaupunki", "maa",
                   "linkki", "tila", "tarkistettu", "julkaisutila"]
RIVI_VALINNAISET = ["paattyy", "julkaistu", "klo", "genre", "myynti_alkaa", "hinta", "ikaraja", "liput"]
NOSTO_PAKOLLISET = ["tunnus", "otsikko", "tapahtumat", "julkaisutila", "tiivistelma", "someteksti"]
NOSTO_VALINNAISET = ["julkaistu", "video", "video_kuvaus", "spotify", "kuva", "kuvatiedosto", "kuvateksti",
                     "kuva_lisenssi", "taustapaketti"]
SIVU_PAKOLLISET = ["tunnus", "nimi", "alaotsikko", "sijainti", "ajankohta", "sivusto", "julkaisutila"]
SIVU_VALINNAISET = ["julkaistu", "jarjestys", "kuva", "kuvatiedosto", "kuvateksti", "kuva_lisenssi",
                    "tapahtuma", "vuosiotsikko", "ohjelma", "muutokset", "muutokset_tarkistettu"]
SIVU_OSIOT = ["KK&F:n näkökulma", "Esittely"]
PAIVAKENTAT = {"alkaa", "paattyy", "tarkistettu", "julkaistu", "muutokset_tarkistettu"}
LINKKIKENTAT = {"linkki", "liput", "sivusto", "video", "spotify", "kuva", "kuva_lisenssi"}
SISAINEN = "Sisäinen (ei julkaista)"


def lue_kortti(polku):
    """TOML-otsake +++-rivien välissä, sitten ##-osiot."""
    osat = re.split(r"^\+\+\+\s*$", polku.read_text(encoding="utf-8"), maxsplit=2, flags=re.M)
    if len(osat) != 3:
        raise ValueError("otsakeosa (+++ ... +++) puuttuu")
    kortti = tomllib.loads(osat[1])
    palat = re.split(r"^## (.+?)\s*$", osat[2], flags=re.M)
    kortti["osiot"] = {n: t.strip() for n, t in zip(palat[1::2], palat[2::2])}
    return kortti


def lue_sisalto(juuri=JUURI):
    """Palauttaa (rivit, nostot, sivut, lukuvirheet). Jokaisella "tiedosto"."""
    rivit, nostot, sivut, virheet = [], [], [], []
    for p in sorted((juuri / "tapahtumat").glob("*.toml")):
        try:
            for r in tomllib.loads(p.read_text(encoding="utf-8")).get("tapahtuma", []):
                rivit.append(r | {"tiedosto": f"tapahtumat/{p.name}"})
        except tomllib.TOMLDecodeError as e:
            virheet.append(f"tapahtumat/{p.name}: {e}")
    for kansio, kohde in (("nostot", nostot), ("festivaalisivut", sivut)):
        for p in sorted((juuri / kansio).glob("*.md")):
            try:
                kohde.append(lue_kortti(p) | {"tiedosto": f"{kansio}/{p.name}"})
            except ValueError as e:   # myös TOMLDecodeError
                virheet.append(f"{kansio}/{p.name}: {e}")
    return rivit, nostot, sivut, virheet


def tarkista(rivit, nostot, sivut):
    """Palauttaa (virheet, huomautukset)."""
    virheet, huomautukset = [], []
    julkiset = {t for n in nostot if n.get("julkaisutila") == "julkaistu" for t in n.get("tapahtumat", [])}
    julkiset |= {s.get("tapahtuma") for s in sivut if s.get("julkaisutila") == "julkaistu"}
    tunnukset = {r.get("tunnus"): r for r in rivit}

    def perus(k, pakolliset, valinnaiset, julki):
        nimi = f"{k['tiedosto']} ({k.get('tunnus', '?')})"
        virhe = lambda s: virheet.append(f"{nimi}: {s}")
        puute = virhe if julki else (lambda s: huomautukset.append(f"{nimi}: {s}"))
        for kentta in pakolliset:
            if not k.get(kentta):
                puute(f"puuttuu {kentta}")
        for kentta, arvo in k.items():
            if kentta not in pakolliset + valinnaiset + ["osiot", "tiedosto"]:
                virhe(f"tuntematon kenttä {kentta}")
            if kentta in PAIVAKENTAT and type(arvo) is not date:
                virhe(f"{kentta} ei ole päivämäärä")
            if kentta in LINKKIKENTAT and not str(arvo).startswith("https://"):
                virhe(f"{kentta} ei ole https-linkki")
        julkinen = " ".join(str(v) for a, v in k.items() if a not in ("osiot", "tiedosto"))
        julkinen += " ".join(t for n, t in k.get("osiot", {}).items() if n != SISAINEN)
        if "keikkalista.fi" in julkinen:
            virhe("julkisessa sisällössä viittaus keikkalista.fi:hin")
        if k.get("kuvatiedosto") and not (JUURI / k["kuvatiedosto"]).is_file():
            virhe(f"kuvatiedostoa {k['kuvatiedosto']} ei ole")
        if k.get("julkaisutila") not in JULKAISUTILAT:
            virhe("julkaisutila on luonnos, julkaistu tai piilotettu")
        if k.get("julkaisutila") == "julkaistu" and not k.get("julkaistu"):
            virhe("julkaisupäivä (julkaistu) puuttuu")
        return virhe, puute

    for ryhma in (rivit, nostot, sivut):
        nahdyt = set()
        for k in ryhma:
            if k.get("tunnus") in nahdyt:
                virheet.append(f"{k['tiedosto']}: tunnus {k['tunnus']} on kahdesti")
            nahdyt.add(k.get("tunnus"))

    for r in rivit:
        virhe, _ = perus(r, RIVI_PAKOLLISET, RIVI_VALINNAISET,
                         r.get("julkaisutila") == "julkaistu" or r.get("tunnus") in julkiset)
        if r.get("tyyppi") not in TYYPIT:
            virhe(f"tuntematon tyyppi {r.get('tyyppi')}")
        if r.get("tila") not in TILAT:
            virhe(f"tuntematon tila {r.get('tila')}")
        if type(r.get("alkaa")) is date and type(r.get("paattyy")) is date and r["paattyy"] < r["alkaa"]:
            virhe("päättyy ennen alkua")
        if r.get("tunnus") in julkiset and r.get("julkaisutila") == "piilotettu":
            virhe("rivi on piilotettu, mutta sitä käyttävä nosto tai sivu on julkaistu")

    for n in nostot:
        virhe, puute = perus(n, NOSTO_PAKOLLISET, NOSTO_VALINNAISET, n.get("julkaisutila") == "julkaistu")
        for osio in ("Kommentti", "Taustoitus"):
            if not n["osiot"].get(osio):
                puute(f"puuttuu osio {osio}")
        for t in n.get("tapahtumat", []):
            if t not in tunnukset:
                virhe(f"tapahtumariviä {t} ei ole")
        if n.get("kuva") and not (n.get("kuvateksti") and n.get("kuva_lisenssi")):
            puute("kuvalta puuttuu kuvateksti tai käyttöoikeus")

    for s in sivut:
        virhe, puute = perus(s, SIVU_PAKOLLISET, SIVU_VALINNAISET, s.get("julkaisutila") == "julkaistu")
        for osio in SIVU_OSIOT:
            if not s["osiot"].get(osio):
                puute(f"puuttuu osio {osio}")
        if not s.get("kuva"):
            huomautukset.append(f"{s['tiedosto']}: festivaalisivulta puuttuu kuva")
        elif not (s.get("kuvateksti") and s.get("kuva_lisenssi")):
            puute("kuvalta puuttuu kuvateksti tai käyttöoikeus")
        rivi = tunnukset.get(s.get("tapahtuma"))
        if s.get("tapahtuma") and not rivi:
            virhe(f"tapahtumariviä {s['tapahtuma']} ei ole")
        elif rivi and rivi.get("tyyppi") != "euroopan-festari":
            virhe("festivaalisivun rivin tyyppi pitää olla euroopan-festari")
    return virheet, huomautukset


# --- Esikatselu (sisältö, ei lopullinen ulkoasu) ---

e = html.escape


def teksti(t):
    kpl = [e(p).replace("\n", " ") for p in re.split(r"\n\s*\n", t.strip())]
    return "".join("<p>" + re.sub(r"[*](.+?)[*]", r"<em>\1</em>", p) + "</p>" for p in kpl)


def paivat(r):
    a, b = r["alkaa"], r.get("paattyy")
    vk = ["ma", "ti", "ke", "to", "pe", "la", "su"]
    if b and b != a:
        alku = f"{a.day}." if a.month == b.month else f"{a.day}.{a.month}."
        return f"{vk[a.weekday()]}–{vk[b.weekday()]} {alku}–{b.day}.{b.month}.{b.year}"
    return f"{vk[a.weekday()]} {a.day}.{a.month}.{a.year}"


def merkit(r, tanaan):
    m = []
    if r["tila"] in ("vähissä", "loppuunmyyty", "peruttu", "siirretty"):
        m.append({"vähissä": "liput vähissä"}.get(r["tila"], r["tila"]))
    if (r.get("paattyy") or r["alkaa"]) < tanaan:
        m.append("mennyt")
    return "".join(f' <span class="merkki">{e(x)}</span>' for x in m)


def rivi_html(r, tanaan, nostossa=False, hinta=False):
    loppu = " · ".join(e(str(r[k])) for k in ("klo", "hinta", "ikaraja") if hinta and r.get(k))
    nimi = "" if hinta else f"<strong>{e(r['nimi'])}</strong> "
    tahti = ' <span class="merkki nosto">Top Pick</span>' if nostossa else ""
    genre = f'<br><small>{e(r["genre"])}</small>' if r.get("genre") and not hinta else ""
    return (f'<li><span class="pvm">{paivat(r)}</span><span>{nimi}{e(r["paikka"])}, {e(r["kaupunki"])}'
            f'{f" · {loppu}" if loppu else ""}{tahti}{merkit(r, tanaan)}{genre}</span>'
            f'<a href="{e(r.get("liput") or r["linkki"])}">{"Liput" if (r.get("liput") or hinta) and r["tila"] != "vapaa pääsy" else "Lisätiedot" if hinta else "Linkki"}</a></li>')


def nosto_html(n, rivit, tanaan):
    o = n["osiot"]
    linkit = [f'<a href="{e(n[k])}">{t}</a>' for k, t in (
        ("video", f"Katso livenä: {e(n.get('video_kuvaus', ''))}"), ("spotify", "Kuuntele Spotifyssa")) if n.get(k)]
    kuva = f'<div class="kuva">[kuvan paikka]<br>{e(n["kuvateksti"])}</div>' if n.get("kuvateksti") else ""
    return (f'<article>{kuva}<h3>{e(n["otsikko"])}</h3><ul class="rivit">'
            + "".join(rivi_html(rivit[t], tanaan, hinta=True) for t in n["tapahtumat"] if t in rivit)
            + f'</ul><div class="kommentti">{teksti(o.get("Kommentti", ""))}</div>{teksti(o.get("Taustoitus", ""))}'
            f'<p>{" · ".join(linkit)}</p><details><summary>Tiivistelmä ja Instagram-teksti</summary>'
            f'<p><strong>Tiivistelmä:</strong> {e(n.get("tiivistelma", ""))}</p>'
            f'<p class="some">{e(n.get("someteksti", "").strip())}</p></details></article>')


def sivu_html(s, rivit, tanaan):
    nako = s["osiot"].get("KK&F:n näkökulma")
    nako = (f'<div class="kommentti">{teksti(nako)}</div>' if nako
            else '<p class="puuttuu">KK&amp;F:n näkökulma: odottaa tekstiäsi</p>')
    kuva = ""
    if s.get("kuvatiedosto"):
        data = base64.b64encode((JUURI / s["kuvatiedosto"]).read_bytes()).decode()
        kuva = (f'<figure><img alt="" src="data:image/jpeg;base64,{data}">'
                f'<figcaption>{e(s.get("kuvateksti", ""))}</figcaption></figure>')
    r, nyt = rivit.get(s.get("tapahtuma")), ""
    if r:
        tark = min(r["tarkistettu"], s.get("muutokset_tarkistettu", r["tarkistettu"]))
        nyt = (f'<div class="nyt"><h4>{e(s.get("vuosiotsikko", "Tänä vuonna"))}</h4>'
               f'<ul class="rivit">{rivi_html(r, tanaan, hinta=True)}</ul>'
               f'<p>{e(s.get("ohjelma", ""))}</p><p>{e(s.get("muutokset", ""))}</p>'
               f'<p><small>Tiedot tarkistettu {tark.day}.{tark.month}.{tark.year}</small></p></div>')
    return (f'<article>{kuva}<h3>{e(s["nimi"])}</h3><p class="ala">{e(s.get("alaotsikko", ""))}</p>'
            f'<p><small>{e(s["sijainti"])} · {e(s["ajankohta"])} · '
            f'<a href="{e(s["sivusto"])}">Virallinen sivusto</a></small></p>'
            f'{nako}{teksti(s["osiot"].get("Esittely", ""))}{nyt}</article>')


TYYLI = """:root{color-scheme:light}body{font:16px/1.55 system-ui,sans-serif;max-width:44rem;margin:0 auto;
padding:1.5rem 1rem 4rem;color:#1c1c1c;background:#fff}h1{font-size:1.5rem}h2{margin-top:3rem;
border-bottom:2px solid;padding-bottom:.3rem}h3{font-size:1.3rem;margin:.2rem 0}h4{margin:1.1rem 0 .2rem}
p{margin:.5rem 0}article{border:1px solid #ccc;border-radius:8px;padding:1rem 1.2rem;margin:1rem 0}
.rivit{list-style:none;padding:0;margin:.4rem 0}.rivit li{display:grid;grid-template-columns:9.5rem 1fr auto;
gap:.2rem .8rem;padding:.5rem 0;border-bottom:1px solid #e4e4e4}.merkki{font-size:.78rem;border:1px solid #777;
border-radius:4px;padding:0 .35rem;white-space:nowrap}.merkki.nosto{background:#1c1c1c;color:#fff}
.kommentti{font-size:1.08rem}.kuva{background:#eee;padding:2.2rem 1rem;text-align:center;font-size:.85rem;
border-radius:5px;margin-bottom:.8rem}.nyt{background:#f3f3f3;border-radius:6px;padding:.1rem 1rem .5rem;
margin-top:1.2rem}.some{white-space:pre-line;background:#f3f3f3;padding:.8rem;border-radius:6px}
figure{margin:0 0 1rem}img{width:100%;border-radius:5px;display:block}
figcaption{font-size:.8rem;color:#555;margin-top:.3rem}.ala{font-size:1.15rem}
.puuttuu{color:#a33;font-style:italic}small,.huom{color:#555}a{color:#0b4fa8}
@media(max-width:34rem){.rivit li{grid-template-columns:1fr auto}.pvm{grid-column:1/-1}}"""


def esikatselu(rivit, nostot, sivut, tanaan):
    nakyvat = [k for k in nostot if k["julkaisutila"] != "piilotettu"]
    hakemisto = {r["tunnus"]: r for r in rivit}
    nostetut = {t for n in nakyvat for t in n["tapahtumat"]}

    def tutka(tyyppi):
        valitut = sorted((r for r in rivit if r["tyyppi"] == tyyppi and r["julkaisutila"] != "piilotettu"),
                         key=lambda r: r["alkaa"])
        return ('<ul class="rivit">' + "".join(rivi_html(r, tanaan, r["tunnus"] in nostetut) for r in valitut)
                + "</ul>")

    def top(tyyppi):
        osuvat = [n for n in nakyvat if any(hakemisto.get(t, {}).get("tyyppi") == tyyppi for t in n["tapahtumat"])]
        return "".join(nosto_html(n, hakemisto, tanaan) for n in osuvat) or '<p class="huom">Ei vielä nostoja.</p>'

    festarisivut = sorted((s for s in sivut if s["julkaisutila"] != "piilotettu"), key=lambda s: s.get("jarjestys", 999))
    return (f'<!DOCTYPE html><html lang="fi"><head><meta charset="utf-8"><meta name="viewport" '
            f'content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
            f"<title>Sisällön esikatselu</title><style>{TYYLI}</style></head><body><h1>Sisällön esikatselu</h1>"
            '<p class="huom">Näyttää sisällön ja järjestyksen, ei lopullista ulkoasua. Mukana ovat luonnokset '
            "ja menneet tapahtumat, jotka eivät näkyisi saitilla.</p>"
            f'<h2>Keikat</h2><h3>Keikkatutka</h3>{tutka("keikka")}<h3>Top Picks</h3>{top("keikka")}'
            f'<h2>Suomen festarit</h2><h3>Festaritutka</h3>{tutka("kotimaan-festari")}<h3>Top Picks</h3>'
            f'{top("kotimaan-festari")}<h2>Euroopan festariopas</h2>'
            + "".join(sivu_html(s, hakemisto, tanaan) for s in festarisivut) + "</body></html>")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--esikatselu", type=Path, metavar="TIEDOSTO")
    a = p.parse_args()
    rivit, nostot, sivut, lukuvirheet = lue_sisalto()
    virheet, huomautukset = tarkista(rivit, nostot, sivut)
    virheet = lukuvirheet + virheet
    print(f"{len(rivit)} tapahtumariviä, {len(nostot)} nostoa, {len(sivut)} festivaalisivua")
    for h in huomautukset:
        print("  huomautus:", h)
    for v in virheet:
        print("  VIRHE:", v)
    if virheet:
        return 1
    if a.esikatselu:
        a.esikatselu.write_text(esikatselu(rivit, nostot, sivut, date.today()), encoding="utf-8")
        print("Esikatselu:", a.esikatselu)
    return 0


if __name__ == "__main__":
    sys.exit(main())
