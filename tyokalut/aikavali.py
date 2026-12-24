"""Keikat valitulta aikaväliltä kaikista kaupungeista yhdeksi selainsivuksi.

    python3 tyokalut/aikavali.py --alkaen 2027-01-11 --asti 2027-02-28 \
        --ulos sivu.html [--ehdotukset ehdotukset/X.toml] [--valimuisti X.json]

Samat haut ja rajaukset kuin keikkahaku.py:ssä, mutta ei muuta muistia,
lista.html:ää eikä keikat.csv:tä. Sivulla on suodattimet, kiertueet ja
A/B-merkinnät (tallentuvat käyttäjän selaimeen). Välimuisti estää turhat
haut, kun sivua tehdään uudelleen.
"""
import argparse
import json
import re
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

JUURI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(JUURI))
import keikkahaku as kh  # noqa: E402


def hae(valimuisti: Path | None) -> list[dict]:
    if valimuisti and valimuisti.exists():
        return [k | {"paiva": date.fromisoformat(k["paiva"])}
                for k in json.loads(valimuisti.read_text(encoding="utf-8"))]
    with ThreadPoolExecutor(2) as p:   # vain kaksi kaupunkia kerrallaan
        kaikki = [k for lista in p.map(kh.hae_kaupunki, kh.KAUPUNGIT) for k in lista]
    if valimuisti:
        valimuisti.write_text(json.dumps(kaikki, default=str, ensure_ascii=False), encoding="utf-8")
    return kaikki


def paaesiintyja(r: dict) -> str:
    return re.sub(r"\s+", " ", re.split(r"[,(+/–]| - | & friends", r["artisti"])[0]).strip().lower()


def merkitse_kiertueet(rivit: list[dict]) -> None:
    """Sama pääesiintyjä vähintään kahdessa kaupungissa."""
    ryhmat: dict[str, list[dict]] = {}
    for r in rivit:
        ryhmat.setdefault(paaesiintyja(r), []).append(r)
    for r in rivit:
        ryhma = ryhmat[paaesiintyja(r)]
        r["kiertue"] = ([f"{m['kaupunki']} {m['paiva'].day}.{m['paiva'].month}." for m in ryhma if m is not r]
                        if len({m["kaupunki"] for m in ryhma}) > 1 else [])


def merkitse_ehdotukset(rivit: list[dict], tiedosto: Path) -> None:
    for e in tomllib.loads(tiedosto.read_text(encoding="utf-8"))["ehdotus"]:
        osumat = [r for r in rivit if e.get("kaupunki") in (None, r["kaupunki"]) and (paaesiintyja(r) == e["artisti"] if e.get("tarkka")
                  else e["artisti"] in f"{r['artisti']} {r['tapahtuma']}".lower())]
        if not osumat:
            print(f"HUOM: ehdotukselle ei löytynyt keikkaa: {e['artisti']}")
        for r in osumat:
            r["ehdotus"], r["syy"] = e["luokka"], e["syy"]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--alkaen", type=date.fromisoformat, required=True)
    a.add_argument("--asti", type=date.fromisoformat, required=True)
    a.add_argument("--ulos", type=Path, required=True)
    a.add_argument("--ehdotukset", type=Path)
    a.add_argument("--valimuisti", type=Path)
    a = a.parse_args()

    rajaukset = kh.lue_rajaukset()
    keikat = {k["linkki"]: k for k in hae(a.valimuisti) if a.alkaen <= k["paiva"] <= a.asti}
    pidetyt = [k for k in keikat.values() if not kh.poiston_syy(k, rajaukset)]
    rivit = kh.yhdista_perakkaiset(pidetyt)
    merkitse_kiertueet(rivit)
    if a.ehdotukset:
        merkitse_ehdotukset(rivit, a.ehdotukset)

    data = [{
        "p": r["paiva"].isoformat(), "k": r["klo"], "a": r["artisti"],
        "t": r["tapahtuma"] if r["tapahtuma"] != r["artisti"] else "",
        "v": r["venue"], "c": r["kaupunki"], "g": kh.GENRENIMET.get(r["genre"], r["genre"]) or "ei genreä",
        "e": r["esitykset"] if r["esityksia"] > 1 else "", "l": r["loppuunmyyty"],
        "h": r["hinta"][:140], "u": r["linkki"], "x": r["kiertue"],
        "q": r.get("ehdotus", ""), "s": r.get("syy", ""),
        "o": bool(rajaukset["karki"].get(r["kaupunki"].lower())) and kh.on_karjessa(r, rajaukset),
    } for r in rivit]
    vali = f"{a.alkaen.day}.{a.alkaen.month}.–{a.asti.day}.{a.asti.month}.{a.asti.year}"
    pohja = (Path(__file__).parent / "aikavali_pohja.html").read_text(encoding="utf-8")
    a.ulos.write_text(
        pohja.replace("__VALI__", vali).replace("__HAETTU__", f"{date.today().day}.{date.today().month}.{date.today().year}")
        .replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")),
        encoding="utf-8")
    print(f"{len(keikat)} keikkaa, rajattu pois {len(keikat) - len(pidetyt)}, sivulla {len(data)} riviä, "
          f"ehdotuksia {sum(bool(d['q']) for d in data)}, kiertuerivejä {sum(bool(d['x']) for d in data)}")


if __name__ == "__main__":
    main()
