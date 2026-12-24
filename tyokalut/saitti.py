"""Rakentaa saitista esikatselun yhteen tiedostoon (sivut vaihtuvat #-linkeillä).

    python3 tyokalut/saitti.py X.html

Mukana ovat luonnokset, toisin kuin julkaistavalla saitilla. Piilotetut ja
menneet tapahtumat jäävät pois. Sisältö ja tarkistus: tyokalut/kortit.py.
Ulkoasu: saitti/tyyli.css ja saitti/fontit/ (vapaat fontit, OFL-lisenssi).
"""
import base64
import json
import sys
from datetime import date
from pathlib import Path

from kortit import JUURI, e, lue_sisalto, paivat, tarkista, teksti

NIMI = "Keikat, keikat ja festarit"
KUUT = ("Tammikuu Helmikuu Maaliskuu Huhtikuu Toukokuu Kesäkuu Heinäkuu "
        "Elokuu Syyskuu Lokakuu Marraskuu Joulukuu").split()
KAUPUNGIT = ["Helsinki", "Tampere", "Turku"]   # ensin nämä, muut aakkosissa
KARKI = "young-gun-silver-fox-2027"   # etusivun päänosto; jos mennyt, seuraava kuvallinen nosto
NAKOKULMA = "KK&F:n näkökulma"


def data_uri(polku, tyyppi):
    return f"data:{tyyppi};base64," + base64.b64encode((JUURI / polku).read_bytes()).decode()


def fontit():
    ulos = []
    for p in sorted((JUURI / "saitti/fontit").glob("*.woff2")):
        perhe, paino, tyyli, alue = p.stem.split("-", 3)
        ulos.append(
            "@font-face{font-family:'%s';font-weight:%s;font-style:%s;font-display:swap;src:url(%s) format('woff2');unicode-range:%s}" % (
                {"passionone": "Passion One", "worksans": "Work Sans"}[perhe], paino.replace("_", " "), tyyli,
                data_uri(p.relative_to(JUURI), "font/woff2"),
                "U+0000-00FF,U+2000-206F,U+20AC" if alue == "latin" else "U+0100-024F"))
    return "".join(ulos)


class Saitti:
    def __init__(self, rivit, nostot, sivut, tanaan):
        nakyva = lambda k: k["julkaisutila"] != "piilotettu"
        self.rivit = {r["tunnus"]: r for r in rivit if nakyva(r) and (r.get("paattyy") or r["alkaa"]) >= tanaan}
        self.nostot = [n for n in nostot if nakyva(n) and self.ajat(n)]
        self.nostot.sort(key=lambda n: self.ajat(n)[0]["alkaa"])
        self.festarit = sorted(filter(nakyva, sivut), key=lambda s: s.get("jarjestys", 999))
        self.nostettu = {t: n for n in self.nostot for t in n["tapahtumat"]}
        self.kuvat = {}

    def ajat(self, n):
        return sorted((self.rivit[t] for t in n["tapahtumat"] if t in self.rivit), key=lambda r: r["alkaa"])

    def tyypin(self, tyyppi):
        return sorted((r for r in self.rivit.values() if r["tyyppi"] == tyyppi), key=lambda r: (r["alkaa"], r["nimi"]))

    def nostot_tyypista(self, tyyppi):
        return [n for n in self.nostot if self.ajat(n)[0]["tyyppi"] == tyyppi]

    # --- Palaset ---

    def kuva(self, k, nimi, vuoro=0):
        """Valokuva tai sen puuttuessa levykuvitus. Kuvat ovat CSS-luokkina, jotta kukin on tiedostossa kerran."""
        if not k.get("kuvatiedosto"):
            return f'<div class="juliste j{vuoro % 3}"></div>'
        self.kuvat[k["tunnus"]] = k["kuvatiedosto"]
        alt = nimi if k["kuvateksti"].startswith("Kuva:") else k["kuvateksti"].split(". Kuva:")[0]
        return f'<img class="kuva" data-kuva="{e(k["tunnus"])}" alt="{e(alt)}">'

    def kuvateksti(self, k):
        if not k.get("kuvatiedosto"):
            return ""
        return (f'<figcaption>{e(k["kuvateksti"])}. <a href="{e(k["kuva_lisenssi"])}">Käyttöoikeus</a> · '
                f'<a href="{e(k["kuva"])}">Alkuperäinen kuva</a></figcaption>')

    def lyhyt_nimi(self, n):
        return n["otsikko"].split(":")[0]

    def aikarivi(self, n):
        osat = {}
        for r in self.ajat(n):
            pvm = " ".join(paivat(r).split()[:-1] + [f"{r['alkaa'].day}.{r['alkaa'].month}."])
            osat.setdefault((r["paikka"], r["kaupunki"]), []).append(pvm)
        return " · ".join(f"{e(' ja '.join(dict.fromkeys(p)))} {e(paikka)}, {e(kaup)}" for (paikka, kaup), p in osat.items())

    def nostokortti(self, n, luokka="kortti", otsikko="h3"):
        return (f'<a class="{luokka}" href="#{n["tunnus"]}">{self.kuva(n, self.lyhyt_nimi(n), self.nostot.index(n))}'
                f'<{otsikko}>{e(n["otsikko"])}</{otsikko}><p class="aika">{self.aikarivi(n)}</p><p>{e(n["tiivistelma"])}</p></a>')

    def merkki(self, r):
        t = {"vähissä": "Liput vähissä", "loppuunmyyty": "Loppuunmyyty", "peruttu": "Peruttu",
             "siirretty": "Siirretty", "vapaa pääsy": "Vapaa pääsy"}.get(r["tila"])
        return f' <span class="merkki">{t}</span>' if t else ""

    def rivi(self, r):
        n = self.nostettu.get(r["tunnus"])
        top = f' <a class="merkki nosto" href="#{n["tunnus"]}">Top Pick</a>' if n else ""
        pvm = " ".join(paivat(r).rsplit(str(r["alkaa"].year), 1)).strip()
        return (f'<li><span class="pvm">{pvm}</span><span><strong>{e(r["nimi"])}</strong>{top}{self.merkki(r)}<br>'
                f'<span class="mista">{e(r["paikka"])}, {e(r["kaupunki"])}</span></span>'
                f'<a href="{e(r.get("liput") or r["linkki"])}" aria-label="Lisätiedot: {e(r["nimi"])}">Lisätiedot</a></li>')

    def lista(self, rivit):
        return f'<ul class="rivit">{"".join(map(self.rivi, rivit))}</ul>'

    def lipputiedot(self, r, nimi=False):
        tiedot = " · ".join(e(str(r[k])) for k in ("klo", "hinta", "ikaraja") if r.get(k))
        nappi = "Lisätiedot" if r["tila"] in ("vapaa pääsy", "loppuunmyyty", "peruttu", "tuntematon") else "Liput"
        otsikko = f'<p><strong>{e(r["nimi"])}</strong></p>' if nimi else ""
        return (f'<li>{otsikko}<p class="aika">{paivat(r)}{self.merkki(r)}</p><p>{e(r["paikka"])}, {e(r["kaupunki"])}</p>'
                f'<p>{tiedot}</p><a class="nappi" href="{e(r.get("liput") or r["linkki"])}">{nappi}</a></li>')

    def tilaus(self, tunnus):
        return (f'<form><label for="{tunnus}">Sähköposti</label><input id="{tunnus}" type="email" autocomplete="email" required>'
                '<button class="nappi">Tilaa uutiskirje</button></form><p role="status"></p>')

    # --- Sivut ---

    def etusivu(self):
        nostot = self.nostot_tyypista("keikka")
        karki = next((n for n in nostot if n["tunnus"] == KARKI),
                     next((n for n in nostot if n.get("kuvatiedosto")), nostot[0]))
        muut = [n for n in nostot if n is not karki][:9]
        return (f'<section class="vyo pinkki"><div class="avaus"><div><h1>Hyviä syitä lähteä keikalle</h1>'
                '<p>Henkilökohtaisia poimintoja kiinnostavista artisteista, keikoista ja festareista Suomessa ja Euroopassa.</p></div>'
                f'{self.nostokortti(karki, "karki", "h2")}</div></section>'
                f'<section class="vyo"><div class="otsake"><h2>Top Picks</h2><a href="#keikat">Kaikki nostot</a></div>'
                f'<div class="kortit">{"".join(map(self.nostokortti, muut))}</div></section>'
                '<section class="vyo" style="padding-top:0"><div class="otsake"><h2>Seuraavaksi keikkatutkassa</h2>'
                f'<a href="#keikkatutka">Koko keikkatutka</a></div>{self.lista(self.tyypin("keikka")[:8])}</section>'
                f'<section class="vyo tumma"><div class="otsake"><h2>Euroopan festariopas</h2><a href="#festariopas">Kaikki festarit</a></div>'
                f'{self.opaskortit()}</section>'
                f'<section class="vyo puna"><h2>Älä missaa seuraavaa hyvää keikkaa</h2><div>'
                f'<p>Uutiskirje kerran viikossa.</p>{self.tilaus("tilaus-etusivu")}</div></section>')

    def opaskortit(self):
        return '<div class="opas">' + "".join(
            f'<a class="kortti" href="#{s["tunnus"]}">{self.kuva(s, s["nimi"], i)}<h3>{e(s["nimi"])}</h3>'
            f'<p class="aika">{e(s["sijainti"])} · {e(s["ajankohta"])}</p><p>{e(s["alaotsikko"])}</p></a>'
            for i, s in enumerate(self.festarit)) + "</div>"

    def keikat(self):
        rivit = self.tyypin("keikka")
        muut = sorted({r["kaupunki"] for r in rivit} - set(KAUPUNGIT))
        ulos, hypyt = "", ""
        for i, k in enumerate(k for k in KAUPUNGIT + muut if any(r["kaupunki"] == k for r in rivit)):
            omat = [r for r in rivit if r["kaupunki"] == k]
            hypyt += f'<a href="#kaupunki-{i}">{e(k)}</a>'
            ulos += f'<h2 class="kaupunki" id="kaupunki-{i}">{e(k)}</h2>'
            for v, kk in dict.fromkeys((r["alkaa"].year, r["alkaa"].month) for r in omat):
                ulos += f'<h3 class="kk">{KUUT[kk - 1]} {v}</h3>' + self.lista(
                    r for r in omat if (r["alkaa"].year, r["alkaa"].month) == (v, kk))
        kortit = "".join(map(self.nostokortti, self.nostot_tyypista("keikka")))
        return (f'<section class="vyo pinkki"><h1>Keikat</h1><div class="hypyt"><a href="#top-picks">Top Picks</a><a href="#keikkatutka">Keikkatutka</a></div></section><section class="vyo" id="top-picks"><h2>Top Picks</h2>'
                f'<div class="kortit">{kortit}</div></section><section class="vyo" style="padding-top:0" id="keikkatutka">'
                f'<h2>Keikkatutka</h2><div class="hypyt">{hypyt}</div>{ulos}</section>')

    def suomi(self):
        nostot = "".join(map(self.nostokortti, self.nostot_tyypista("kotimaan-festari")))
        top = f'<h2>Top Picks</h2><div class="kortit">{nostot}</div>' if nostot else ""
        return (f'<section class="vyo pinkki"><h1>Suomen festarit</h1></section><section class="vyo">{top}'
                f'<h2>Festaritutka</h2>{self.lista(self.tyypin("kotimaan-festari"))}</section>')

    def opas(self):
        return (f'<section class="vyo tumma"><h1>Euroopan festariopas</h1>{self.opaskortit()}</section>')

    def nostosivu(self, n):
        o, vuoro = n["osiot"], self.nostot.index(n)
        linkit = "".join(f'<p><a href="{e(n[k])}">{t}</a></p>' for k, t in (
            ("video", f"Katso livenä: {e(n.get('video_kuvaus', ''))}"), ("spotify", "Kuuntele Spotifyssa")) if n.get(k))
        tark = min(r["tarkistettu"] for r in self.ajat(n))
        return (f'<section class="vyo pinkki"><h1>{e(n["otsikko"])}</h1></section><section class="vyo"><div class="nosto-sivu"><div>'
                f'<figure>{self.kuva(n, self.lyhyt_nimi(n), vuoro)}{self.kuvateksti(n)}</figure>'
                f'<div class="kommentti">{teksti(o.get("Kommentti", ""))}</div></div>'
                f'<div><ul class="liput">{"".join(map(self.lipputiedot, self.ajat(n)))}</ul>'
                f'<p class="pieni">Tiedot tarkistettu {tark.day}.{tark.month}.{tark.year}</p>'
                f'<h3 style="margin-top:32px">Taustaa</h3>{teksti(o.get("Taustoitus", ""))}{linkit}</div></div></section>')

    def festarisivu(self, s):
        nako = s["osiot"].get(NAKOKULMA)
        nako = (f'<div class="kommentti">{teksti(nako)}</div>' if nako
                else '<p class="puuttuu">Tähän tulee KK&amp;F:n näkökulma. Teksti puuttuu vielä.</p>')
        r, nyt = self.rivit.get(s.get("tapahtuma")), ""
        if r:
            tark = min(r["tarkistettu"], s.get("muutokset_tarkistettu", r["tarkistettu"]))
            nyt = (f'<h2 style="margin-bottom:16px">{e(s.get("vuosiotsikko", "Tänä vuonna"))}</h2><ul class="liput">{self.lipputiedot(r)}</ul>'
                   f'<p>{e(s.get("ohjelma", ""))}</p><p>{e(s.get("muutokset", ""))}</p>'
                   f'<p class="pieni">Tiedot tarkistettu {tark.day}.{tark.month}.{tark.year}</p>')
        return (f'<section class="vyo tumma"><h1>{e(s["nimi"])}</h1><p style="font-size:21px">{e(s["alaotsikko"])}</p>'
                f'<p>{e(s["sijainti"])} · {e(s["ajankohta"])} · <a href="{e(s["sivusto"])}">Virallinen sivusto</a></p></section>'
                f'<section class="vyo"><div class="nosto-sivu"><div><figure>{self.kuva(s, s["nimi"], self.festarit.index(s))}{self.kuvateksti(s)}</figure>'
                f'{nako}{teksti(s["osiot"].get("Esittely", ""))}</div><div>{nyt}</div></div></section>')

    def uutiskirje(self):
        return ('<section class="vyo pinkki"><h1>Uutiskirje</h1><div><p style="font-size:21px">Älä missaa seuraavaa hyvää keikkaa. '
                f'Uutiskirje ilmestyy kerran viikossa.</p>{self.tilaus("tilaus-sivu")}</div></section>'
                '<section class="vyo"><h2>Arkisto</h2><p class="puuttuu">Lähetetyt kirjeet tulevat tähän. Ensimmäistä kirjettä ei ole vielä tehty.</p></section>')

    def tietoa(self):
        return ('<section class="vyo pinkki"><h1>Tietoa</h1></section><section class="vyo"><div>'
                '<p style="font-size:21px">Etsimme, valikoimme ja esittelemme kiinnostavia artisteja, keikkoja ja festivaaleja Suomessa ja Euroopassa.</p>'
                '<p class="puuttuu">Esittelyteksti ja yhteystiedot puuttuvat vielä.</p></div></section>')

    def tietosuoja(self):
        return ('<section class="vyo pinkki"><h1>Tietosuoja</h1></section><section class="vyo">'
                '<p class="puuttuu">Tietosuojaseloste puuttuu. Se tehdään ennen julkaisua.</p></section>')

    def kokoa(self):
        sivut = [("etusivu", "", self.etusivu()), ("keikat", "keikat", self.keikat()),
                 ("suomen-festarit", "suomen-festarit", self.suomi()), ("festariopas", "festariopas", self.opas()),
                 ("uutiskirje", "uutiskirje", self.uutiskirje()), ("tietoa", "", self.tietoa()), ("tietosuoja", "", self.tietosuoja())]
        sivut += [(n["tunnus"], "keikat", self.nostosivu(n)) for n in self.nostot]
        sivut += [(s["tunnus"], "festariopas", self.festarisivu(s)) for s in self.festarit]
        valikko = "".join(f'<a href="#{t}">{o}</a>' for t, o in (
            ("keikat", "Keikat"), ("suomen-festarit", "Suomen festarit"), ("festariopas", "Euroopan festariopas"), ("uutiskirje", "Uutiskirje")))
        mainit = "".join(f'<main id="{t}" data-osio="{o}"{"" if t == "etusivu" else " hidden"}>{h}</main>' for t, o, h in sivut)
        kuvat = json.dumps({t: data_uri(p, "image/jpeg") for t, p in self.kuvat.items()})
        return (f'<!DOCTYPE html><html lang="fi"><head><meta charset="utf-8"><title>{NIMI}</title>'
                '<meta name="claude:search" content="Suomenkielisen keikka- ja festarisivuston esikatselu. Etusivu, keikkanostot, keikkatutka, '
                'Suomen festarit, Euroopan festariopas ja uutiskirje. Pinkki, punainen ja tumma värimaailma, julistemaiset otsikot.">'
                '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
                f'<style>{fontit()}{(JUURI / "saitti/tyyli.css").read_text(encoding="utf-8")}</style></head><body>'
                '<p class="luonnos">Esikatselu: sisältö on luonnoksina, eikä mitään ole julkaistu.</p>'
                f'<header><div><a class="logo" href="#etusivu">{NIMI}</a><nav aria-label="Päävalikko">{valikko}</nav></div></header>{mainit}'
                f'<footer class="vyo"><div class="logo">{NIMI}</div><p>Enemmän livemusiikkia elämään.</p><ul><li><a href="#tietoa">Tietoa ja yhteystiedot</a></li>'
                '<li><a href="https://www.instagram.com/keikatkeikatjafestarit/">Instagram</a></li><li><a href="#tietosuoja">Tietosuoja</a></li></ul></footer>'
                f'<script>{{const kuvat={kuvat};document.querySelectorAll("[data-kuva]").forEach(i=>i.src=kuvat[i.dataset.kuva]);'
                'const nayta=()=>{const k=document.getElementById(location.hash.slice(1))||document.getElementById("etusivu"),m=k.closest("main")||document.getElementById("etusivu");'
                'document.querySelectorAll("main").forEach(x=>x.hidden=x!==m);'
                'document.querySelectorAll("nav a").forEach(a=>a.hash==="#"+m.dataset.osio?a.setAttribute("aria-current","true"):a.removeAttribute("aria-current"));'
                'k===m?scrollTo(0,0):k.scrollIntoView()};addEventListener("hashchange",nayta);nayta();'
                'document.querySelectorAll("form").forEach(f=>f.addEventListener("submit",t=>{t.preventDefault();'
                'f.nextElementSibling.textContent="Tämä on esikatselu: tilaus ei ole vielä käytössä, eikä osoitetta tallennettu."}))}</script></body></html>')


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    rivit, nostot, sivut, lukuvirheet = lue_sisalto()
    virheet = lukuvirheet + tarkista(rivit, nostot, sivut)[0]
    if virheet:
        sys.exit("\n".join(["Sisällössä on virheitä:"] + virheet))
    s = Saitti(rivit, nostot, sivut, date.today())
    Path(sys.argv[1]).write_text(s.kokoa(), encoding="utf-8")
    print(f"{len(s.rivit)} tapahtumaa, {len(s.nostot)} nostoa, {len(s.festarit)} festivaalisivua, kuvia {len(s.kuvat)}: {sys.argv[1]}")


if __name__ == "__main__":
    main()
