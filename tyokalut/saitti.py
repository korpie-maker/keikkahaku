"""Rakentaa saitista esikatselun yhteen tiedostoon (sivut vaihtuvat #-linkeillä).

    python3 tyokalut/saitti.py X.html

Mukana ovat luonnokset, toisin kuin julkaistavalla saitilla. Piilotetut ja
menneet tapahtumat jäävät pois. Sisältö ja tarkistus: tyokalut/kortit.py.
Ulkoasu: saitti/tyyli.css, ohje muistiinpanot/visuaalinen-ohje.md. Otsikkofontti Archivo (OFL).
"""
import base64
import json
import sys
from datetime import date
from pathlib import Path

from kortit import JUURI, e, lue_sisalto, paivat, tarkista, teksti

NIMI = "Keikat, keikat & festarit"
KUUT = ("Tammikuu Helmikuu Maaliskuu Huhtikuu Toukokuu Kesäkuu Heinäkuu "
        "Elokuu Syyskuu Lokakuu Marraskuu Joulukuu").split()
KAUPUNGIT = ["Helsinki", "Tampere", "Turku"]   # ensin nämä, muut aakkosissa
NAKOKULMA = "KK&F:n näkökulma"
PAIKKAKUVAT = "saitti/paikkakuvat"   # vain prototyyppiin, ei GitHubissa (saitti/paikkakuvat.md)

# Ranneleima ja festariranneke: määritellään kerran, käytetään <use>-viittauksilla.
TUNNISTEET = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="muste" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="4" result="a"/>
<feDisplacementMap in="SourceGraphic" in2="a" scale="2.6" result="b"/><feTurbulence type="fractalNoise" baseFrequency=".11" numOctaves="2" seed="9"/>
<feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -7 5.1"/><feComposite in="b" operator="in"/></filter>
<path id="kaari" d="M100 100m-76 0a76 76 0 1 1 152 0a76 76 0 1 1-152 0"/>
<symbol id="leima" viewBox="0 0 200 200"><g filter="url(#muste)" fill="none" stroke="currentColor"><circle cx="100" cy="100" r="94" stroke-width="5"/><circle cx="100" cy="100" r="66" stroke-width="2.5"/>
<g fill="currentColor" stroke="none" font-family="Archivo,Helvetica,Arial,sans-serif" font-weight="900"><text font-size="17.5" letter-spacing="1.1"><textPath href="#kaari" textLength="470">KEIKAT, KEIKAT &amp; FESTARIT ·</textPath></text>
<text x="100" y="116" font-size="45" text-anchor="middle" letter-spacing="-2.5">KK&amp;F</text></g><path d="M58 76h84M58 129h84" stroke-width="3"/></g></symbol></defs></svg>"""


def data_uri(polku, tyyppi):
    return f"data:{tyyppi};base64," + base64.b64encode((JUURI / polku).read_bytes()).decode()


def fontit():
    alueet = {"latin": "U+0000-00FF,U+2000-206F,U+20AC", "latin-ext": "U+0100-024F"}
    return "".join("@font-face{font-family:Archivo;font-weight:100 900;font-stretch:62%% 125%%;font-display:swap;"
                   "src:url(%s) format('woff2');unicode-range:%s}" % (data_uri(f"saitti/fontit/archivo-{a}.woff2", "font/woff2"), u)
                   for a, u in alueet.items())


def leima():
    return '<svg class="leima" viewBox="0 0 200 200" aria-hidden="true"><use href="#leima"/></svg>'


def ranneke(vari, teksti_):
    """Festariranneke: kangasnauha, painettu teksti ja muovilukko."""
    return (f'<svg class="ranneke" viewBox="0 0 680 76" aria-hidden="true"><path d="M0 11 L676 7 L680 63 L0 67Z" fill="var(--{vari})"/>'
            '<path d="M0 17.5L676 13.5M0 60.5L679 56.5" stroke="currentColor" stroke-width="1.5" stroke-dasharray="7 5" fill="none"/>'
            '<g transform="rotate(-.34 0 40)" fill="currentColor" font-family="Archivo,Helvetica,Arial,sans-serif" font-weight="900">'
            f'<text x="22" y="52" font-size="37" letter-spacing="-2">KK&amp;F</text><text x="142" y="50" font-size="29" letter-spacing=".5" textLength="{min(392, len(teksti_) * 22)}" lengthAdjust="spacingAndGlyphs">{e(teksti_)}</text></g>'
            '<rect x="566" y="1" width="62" height="72" rx="7" fill="currentColor"/><path d="M580 17v40M597 17v40M614 17v40" stroke="var(--paperi)" stroke-width="3" opacity=".75"/></svg>')


SUOMI = lambda: ranneke("keltainen", "SUOMEN FESTARIT")
EUROOPPA = lambda: ranneke("pinkki", "EUROOPAN FESTARIOPAS")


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

    def kuvatiedosto(self, k, nro=""):
        if k.get("kuvatiedosto") and not nro:
            return k["kuvatiedosto"]
        paikka = f"{PAIKKAKUVAT}/{k['tunnus']}{nro}.jpg"
        return paikka if (JUURI / paikka).is_file() else None

    def img(self, k, nimi, nro=""):
        """Kuva tai None. Tiedosto upotetaan sivulle kerran, vaikka kuva näkyy monessa kohdassa."""
        polku = self.kuvatiedosto(k, nro)
        if not polku:
            return None
        self.kuvat[k["tunnus"] + nro] = polku
        oma = k.get("kuvatiedosto") and not nro and not k["kuvateksti"].startswith("Kuva:")
        return f'<img data-kuva="{e(k["tunnus"] + nro)}" alt="{e(k["kuvateksti"].split(". Kuva:")[0] if oma else nimi)}">'

    def korttikuva(self, k, nimi, alarivi, luokka=""):
        kuva = self.img(k, nimi)
        if kuva:
            return f'<div class="painokuva">{kuva}</div>'
        pisin = max(len(x) for x in nimi.split())
        return (f'<div class="juliste {luokka}" aria-hidden="true"><b style="--n:{max(pisin, 5)}">{e(nimi)}</b><small>{alarivi}</small>'
                f'{"" if luokka else leima()}</div>')

    def kuvateksti(self, k, nro=""):
        if nro or not k.get("kuvatiedosto"):
            return "<figcaption>Paikkakuva (YouTube-video). Vain prototyyppiin, ei julkaista.</figcaption>"
        return (f'<figcaption>{e(k["kuvateksti"])}. <a href="{e(k["kuva_lisenssi"])}">Käyttöoikeus</a> · '
                f'<a href="{e(k["kuva"])}">Alkuperäinen kuva</a></figcaption>')

    def figure(self, k, nimi, nro="", luokka=""):
        kuva = self.img(k, nimi, nro)
        return f'<figure class="{luokka}">{kuva}{self.kuvateksti(k, nro)}</figure>' if kuva else ""

    def lyhyt_nimi(self, n):
        return n["otsikko"].split(":")[0]

    def aikarivi(self, n):
        osat = {}
        for r in self.ajat(n):
            pvm = " ".join(paivat(r).split()[:-1] + [f"{r['alkaa'].day}.{r['alkaa'].month}."])
            osat.setdefault((r["paikka"], r["kaupunki"]), []).append(pvm)
        return " · ".join(f"{e(' ja '.join(dict.fromkeys(p)))} {e(paikka)}, {e(kaup)}" for (paikka, kaup), p in osat.items())

    def nostokortti(self, n, karki=False):
        aika = self.aikarivi(n)
        return (f'<a class="nosto{" karki" if karki else ""}" href="#{n["tunnus"]}">{self.korttikuva(n, self.lyhyt_nimi(n), aika)}'
                f'<div><h3>{e(n["otsikko"])}</h3><p class="aika">{aika}</p><p>{e(n["tiivistelma"])}</p></div></a>')

    def nostoruudukko(self, nostot, karki=False):
        return '<div class="nostot">' + "".join(self.nostokortti(n, karki and i == 0) for i, n in enumerate(nostot)) + "</div>"

    def merkki(self, r):
        t = {"vähissä": "Liput vähissä", "loppuunmyyty": "Loppuunmyyty", "peruttu": "Peruttu",
             "siirretty": "Siirretty", "vapaa pääsy": "Vapaa pääsy"}.get(r["tila"])
        loppu = " loppu" if r["tila"] in ("loppuunmyyty", "peruttu", "siirretty") else ""
        return f' <span class="merkki{loppu}">{t}</span>' if t else ""

    def rivi(self, r):
        n = self.nostettu.get(r["tunnus"])
        top = f' <a class="merkki" href="#{n["tunnus"]}">Top Pick</a>' if n else ""
        vk, pvm = paivat(r).rsplit(str((r.get("paattyy") or r["alkaa"]).year), 1)[0].split()
        return (f'<li><span class="pvm"><small>{vk}</small>{pvm}</span><span class="kuka"><strong>{e(r["nimi"])}</strong>{top}{self.merkki(r)}</span>'
                f'<span class="missa">{e(r["paikka"])}, {e(r["kaupunki"])}</span>'
                f'<a class="ulos" href="{e(r.get("liput") or r["linkki"])}" aria-label="Lisätiedot: {e(r["nimi"])}">Lisätiedot</a></li>')

    def lista(self, rivit):
        rivit = list(rivit)
        pitka = " pitka" if any(r.get("paattyy") for r in rivit) else ""
        return f'<ul class="rivit{pitka}">{"".join(map(self.rivi, rivit))}</ul>'

    def lipputiedot(self, r, nimi=False):
        tiedot = " · ".join(e(str(r[k])) for k in ("klo", "hinta", "ikaraja") if r.get(k))
        nappi = "Lisätiedot" if r["tila"] in ("vapaa pääsy", "loppuunmyyty", "peruttu", "tuntematon") else "Liput"
        otsikko = f'<p><strong>{e(r["nimi"])}</strong></p>' if nimi else ""
        return (f'<li>{otsikko}<p class="aika">{paivat(r)}{self.merkki(r)}</p><p>{e(r["paikka"])}, {e(r["kaupunki"])}</p>'
                f'<p>{tiedot}</p><a class="nappi" href="{e(r.get("liput") or r["linkki"])}">{nappi}</a></li>')

    def tilaus(self, tunnus, otsikko="h2"):
        return (f'<section class="tilaus"><div class="rajat osio"><div><{otsikko}>Älä missaa seuraavaa hyvää keikkaa</{otsikko}>'
                '<p>Viikon kiinnostavimmat keikat ja festarilöydöt suoraan sähköpostiisi.</p></div>'
                f'<div><form><label for="{tunnus}">Sähköpostiosoite</label><input id="{tunnus}" type="email" autocomplete="email" required>'
                '<button>Tilaa</button></form><p role="status"></p></div></div></section>')

    def opaskortit(self):
        return '<div class="oppaassa">' + "".join(
            f'<a class="nosto" href="#{s["tunnus"]}">{self.korttikuva(s, s["nimi"], e(s["sijainti"]), "pinkki")}<div><h3>{e(s["nimi"])}</h3>'
            f'<p class="ala">{e(s["alaotsikko"])}</p><p class="meta">{e(s["sijainti"])}, {e(s["ajankohta"])}</p></div></a>'
            for s in self.festarit) + "</div>"

    # --- Sivut ---

    def etusivu(self):
        nostot, rivit, suomi = self.nostot[:4], self.tyypin("keikka"), self.tyypin("kotimaan-festari")
        osio = lambda tunniste, otsikko, linkki, teksti_, sisalto: (
            f'<section class="rajat osio"><div class="otsake">{tunniste}<h2>{otsikko}</h2><a href="#{linkki}" aria-label="{teksti_}: {otsikko}">{teksti_}</a></div>{sisalto}</section>')
        ulos = osio("", "Tuoreimmat nostot", "top-picks", "Kaikki", self.nostoruudukko(nostot, True)) if nostot else ""
        ulos += self.tilaus("tilaus-etusivu")
        ulos += osio(leima(), "Keikkatutka", "keikkatutka", "Kaikki", self.lista(rivit[:8])) if rivit else ""
        ulos += osio(SUOMI(), "Suomen festarit", "suomen-festarit", "Kaikki", self.lista(suomi[:6])) if suomi else ""
        ulos += osio(EUROOPPA(), "Euroopan festariopas", "festariopas", "Kaikki", self.opaskortit()) if self.festarit else ""
        return ulos

    def keikat(self):
        rivit, ulos, hypyt = self.tyypin("keikka"), "", ""
        muut = sorted({r["kaupunki"] for r in rivit} - set(KAUPUNGIT))
        for i, k in enumerate(k for k in KAUPUNGIT + muut if any(r["kaupunki"] == k for r in rivit)):
            omat = [r for r in rivit if r["kaupunki"] == k]
            hypyt += f'<a href="#kaupunki-{i}">{e(k)}</a>'
            ulos += f'<h2 class="kaupunki" id="kaupunki-{i}">{e(k)}</h2>'
            for v, kk in dict.fromkeys((r["alkaa"].year, r["alkaa"].month) for r in omat):
                ulos += f'<h3 class="kk">{KUUT[kk - 1]} {v}</h3>' + self.lista(
                    r for r in omat if (r["alkaa"].year, r["alkaa"].month) == (v, kk))
        return (f'<div class="rajat"><div class="sivuotsake"><div><h1>Keikat</h1><p>Mitä kiinnostavaa on tulossa?</p><div class="hypyt"><a href="#top-picks">Top Picks</a>'
                f'<a href="#keikkatutka">Keikkatutka</a></div></div>{leima()}</div>'
                f'<section class="osio" id="top-picks"><div class="otsake"><h2>Top Picks</h2></div>{self.nostoruudukko(self.nostot_tyypista("keikka"))}</section>'
                f'<section class="osio" id="keikkatutka" style="padding-top:0"><h2>Keikkatutka</h2><div class="hypyt">{hypyt}</div>{ulos}</section></div>')

    def suomi(self):
        nostot = self.nostot_tyypista("kotimaan-festari")
        top = f'<div class="otsake"><h2>Top Picks</h2></div>{self.nostoruudukko(nostot)}' if nostot else ""
        return (f'<div class="rannekerivi">{SUOMI()}</div><div class="rajat"><div class="sivuotsake"><div><h1>Suomen festarit</h1>'
                f'<p>Mille festareille lähtisi?</p></div></div><section class="osio">{top}<h2>Festaritutka</h2>{self.lista(self.tyypin("kotimaan-festari"))}</section></div>')

    def opas(self):
        return (f'<div class="rannekerivi">{EUROOPPA()}</div><div class="rajat"><div class="sivuotsake"><div><h1>Euroopan festariopas</h1>'
                f'<p>Festivaaleja, jotka haluaisi kokea joskus.</p></div></div><section class="osio">{self.opaskortit()}</section></div>')

    def nostosivu(self, n):
        o = n["osiot"]
        linkit = "".join(f'<p><a href="{e(n[k])}">{t}</a></p>' for k, t in (
            ("video", f"Katso livenä: {e(n.get('video_kuvaus', ''))}"), ("spotify", "Kuuntele Spotifyssa")) if n.get(k))
        tark = min(r["tarkistettu"] for r in self.ajat(n))
        kuva = self.figure(n, self.lyhyt_nimi(n))
        kommentti = teksti(o.get("Kommentti", ""))
        return (f'<article class="rajat"><div class="sivuotsake"><div><h1 class="nimi">{e(n["otsikko"])}</h1><p class="ingressi">{e(n["tiivistelma"])}</p></div></div>'
                f'<div class="artikkeli osio"><div class="teksti">{kuva}<div class="kommentti">{kommentti}</div>'
                f'<h2>Taustaa</h2>{teksti(o.get("Taustoitus", ""))}</div>'
                f'<aside class="faktat"><ul>{"".join(map(self.lipputiedot, self.ajat(n)))}</ul>{linkit}'
                f'<p class="pieni">Tiedot tarkistettu {tark.day}.{tark.month}.{tark.year}</p></aside></div></article>')

    def festarisivu(self, s):
        nako = s["osiot"].get(NAKOKULMA)
        nako = (f'<div class="kommentti">{teksti(nako)}</div>' if nako
                else '<p class="puuttuu">Tähän tulee oma näkökulmasi: miksi festivaali on tutkalla. Teksti puuttuu vielä.</p>')
        r, nyt = self.rivit.get(s.get("tapahtuma")), ""
        if r:
            tark = min(r["tarkistettu"], s.get("muutokset_tarkistettu", r["tarkistettu"]))
            nyt = (f'<aside class="faktat"><h2>{e(s.get("vuosiotsikko", "Tänä vuonna"))}</h2><ul>{self.lipputiedot(r)}</ul>'
                   f'<p>{e(s.get("ohjelma", ""))}</p><p>{e(s.get("muutokset", ""))}</p><p><a href="{e(s["sivusto"])}">Virallinen sivusto</a></p>'
                   f'<p class="pieni">Tiedot tarkistettu {tark.day}.{tark.month}.{tark.year}</p></aside>')
        return (f'<div class="rannekerivi">{EUROOPPA()}</div><article class="rajat pinkit"><div class="sivuotsake"><div><h1 class="nimi">{e(s["nimi"])}</h1>'
                f'<p class="ingressi">{e(s["alaotsikko"])}</p><p class="meta">{e(s["sijainti"])}, {e(s["ajankohta"])}</p></div></div>'
                f'{self.figure(s, s["nimi"], luokka="leveakuva")}<div class="artikkeli" style="padding-bottom:56px"><div class="teksti"><h2 style="margin-top:0">Miksi tutkalla?</h2>{nako}'
                f'<h2>Millainen festivaali</h2>{teksti(s["osiot"].get("Esittely", ""))}{self.figure(s, s["nimi"], "-2")}</div>{nyt}</div></article>')

    def uutiskirje(self):
        return (self.tilaus("tilaus-sivu", "h1") + '<section class="rajat osio"><h2>Arkisto</h2>'
                '<p class="puuttuu">Lähetetyt kirjeet tulevat tähän. Ensimmäistä kirjettä ei ole vielä tehty.</p></section>')

    def tekstisivu(self, otsikko, sisalto):
        return f'<section class="rajat osio"><h1>{otsikko}</h1>{sisalto}</section>'

    def kokoa(self):
        sivut = [("etusivu", "", self.etusivu()), ("keikat", "keikat", self.keikat()),
                 ("suomen-festarit", "suomen-festarit", self.suomi()), ("festariopas", "festariopas", self.opas()),
                 ("uutiskirje", "uutiskirje", self.uutiskirje()),
                 ("tietoa", "", self.tekstisivu("Tietoa", '<p>Etsimme, valikoimme ja esittelemme kiinnostavia artisteja, keikkoja ja festivaaleja '
                                                'Suomessa ja Euroopassa.</p><p class="puuttuu">Esittelyteksti ja yhteystiedot puuttuvat vielä.</p>')),
                 ("tietosuoja", "", self.tekstisivu("Tietosuoja", '<p class="puuttuu">Tietosuojaseloste puuttuu. Se tehdään ennen julkaisua.</p>'))]
        sivut += [(n["tunnus"], "keikat", self.nostosivu(n)) for n in self.nostot]
        sivut += [(s["tunnus"], "festariopas", self.festarisivu(s)) for s in self.festarit]
        nav = '<nav aria-label="Päävalikko"><div class="rajat">' + "".join(f'<a href="#{t}">{o}</a>' for t, o in (
            ("keikat", "Keikat"), ("suomen-festarit", "Suomen festarit"), ("festariopas", "Festariopas"), ("uutiskirje", "Uutiskirje"))) + "</div></nav>"
        masthead = ('<header class="rajat masthead"><h1 style="all:unset"><a href="#etusivu"><span>KEIKAT,</span> <span>KEIKAT &amp;</span> <span>FESTARIT</span></a></h1>'
                    f'<p>Kiinnostavaa livemusiikkia läheltä ja kaukaa.</p>{leima()}</header>')
        kompakti = f'<header class="rajat"><a class="kompakti" href="#etusivu">{e(NIMI.upper())}</a></header>'
        mainit = "".join(f'<div class="sivu" id="{t}" data-osio="{o}"{"" if t == "etusivu" else " hidden"}>{masthead if t == "etusivu" else kompakti}{nav}<main>{h}</main></div>'
                         for t, o, h in sivut)
        kuvat = json.dumps({t: data_uri(p, "image/jpeg") for t, p in self.kuvat.items()})
        return (f'<!DOCTYPE html><html lang="fi"><head><meta charset="utf-8"><title>{e(NIMI)}</title>'
                '<meta name="claude:search" content="Suomenkielisen keikka- ja festarisivuston prototyyppi. Julistemainen etusivu, keikkanostot, keikkatutka, '
                'Suomen festarit, Euroopan festariopas ja uutiskirje. Paperinsävyinen tausta, mustesininen typografia, ranneleima ja festarirannekkeet.">'
                '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
                f'<style>{fontit()}{(JUURI / "saitti/tyyli.css").read_text(encoding="utf-8")}</style></head><body>{TUNNISTEET}'
                f'<p class="esikatselu">Prototyyppi: luonnostekstejä ja paikkakuvia, ei julkaistu.</p>{mainit}'
                f'<footer class="rajat"><a class="kompakti" href="#etusivu">{e(NIMI.upper())}</a><p>Enemmän livemusiikkia elämään.</p><ul><li><a href="#tietoa">Tietoa ja yhteystiedot</a></li>'
                '<li><a href="https://www.instagram.com/keikatkeikatjafestarit/">Instagram</a></li><li><a href="#tietosuoja">Tietosuoja</a></li></ul></footer>'
                f'<script>{{const kuvat={kuvat};document.querySelectorAll("[data-kuva]").forEach(i=>i.src=kuvat[i.dataset.kuva]);'
                'const koti=document.getElementById("etusivu"),nayta=()=>{const k=document.getElementById(location.hash.slice(1))||koti,m=k.closest(".sivu")||koti;'
                'document.querySelectorAll(".sivu").forEach(x=>x.hidden=x!==m);'
                'm.querySelectorAll("nav a").forEach(a=>a.hash==="#"+m.dataset.osio&&a.setAttribute("aria-current","true"));'
                'k===m?scrollTo(0,0):k.scrollIntoView()};addEventListener("hashchange",nayta);nayta();'
                'document.querySelectorAll("form").forEach(f=>f.addEventListener("submit",t=>{t.preventDefault();'
                'f.nextElementSibling.textContent="Tämä on prototyyppi: tilaus ei ole vielä käytössä, eikä osoitetta tallennettu."}))}</script></body></html>')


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
