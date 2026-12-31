"""Kokoaa keikkalista.fi:stä kuratoidun keikkalistan uutiskirjettä varten.

Ajo:  python keikkahaku.py

Tulokset:
  lista.html          luettava lista: uudet julkistukset + seuraavat 14 päivää
  keikat.csv          sama taulukkona
  data/nahdyt.json    muisti: milloin kukin keikka nähtiin ensimmäisen kerran
"""

import csv
import difflib
import html as htmllib
import json
import re
import time
import tomllib
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path

# --- Asetukset -------------------------------------------------------------

KAUPUNGIT = ["helsinki", "tampere", "turku",          # alkuperäiset (10.12.2026)
             "espoo", "vantaa", "jyvaskyla", "kuopio",  # lisätty 21.12.2026
             "lahti", "joensuu", "pori"]
SUURI_ERA_OSUUS = 0.12         # yhden ajon uudet yli tämän osuuden muistista = lähde laajeni
SUURI_ERA_LISA_PV = 0.02       # raja nousee näin paljon jokaista lisäpäivää kohti, kun edellisistä uusista on aikaa
KAUPUNKI_TASAUS_PV = 7         # uuden kaupungin keikat eivät ole julkistuksia näin monena päivänä
                               # ensimmäisestä hausta (lähteen määrät vaihtelevat ajosta toiseen)
PAIVIA_ETEENPAIN = 14          # kuinka monen päivän keikat näytetään listassa
UUSI_PAIVAA = 7                # näin monen päivän sisällä ilmestyneet ovat "uusia"
UUSI_LAHDE_RAJA = 3            # näin monta keikkaa ennen näkemättömältä venuelta kerralla = uusi lähde, ei julkistuksia

KANSIO = Path(__file__).parent
RAJAUSTIEDOSTO = KANSIO / "rajaukset.toml"
MUISTI = KANSIO / "data" / "nahdyt.json"
KAUPUNKIMUISTI = KANSIO / "data" / "kaupungit.json"
UUSIEN_PAIVA = KANSIO / "data" / "uusien_paiva.txt"   # milloin haku viimeksi löysi uusia keikkoja
HTML_TIEDOSTO = KANSIO / "lista.html"
CSV_TIEDOSTO = KANSIO / "keikat.csv"

TAUKO_SEKUNTIA = 1.0           # tauko sivuhakujen välissä (ei kuormiteta sivustoa)
UUSINTATAUOT = [300, 600]      # tauot (s) ennen kaupungin uutta läpikäyntiä, jos sivuja jäi väliin
MAKS_SIVUJA = 100              # turvaraja, ettei haku jää ikuiseen silmukkaan
PERUS_URL = "https://www.keikkalista.fi"
USER_AGENT = "Mozilla/5.0 (keikkahaku)"

GENRENIMET = {
    "iskelma": "iskelmä", "jazz-blues": "jazz/blues", "metal": "metalli",
    "hiphop": "hiphop", "elektroninen": "elektroninen", "klassinen": "klassinen",
}
VIIKONPAIVAT = ["ma", "ti", "ke", "to", "pe", "la", "su"]

# ---------------------------------------------------------------------------
# 1. Haku ja jäsennys
# ---------------------------------------------------------------------------


def hae_sivu(url: str) -> str | None:
    """Hakee yhden sivun HTML:n. Palauttaa None, jos sivua ei ole (404).

    Tilapäiset verkkovirheet (aikakatkaisu, yhteyskatkos, palvelimen 5xx)
    yritetään uudelleen kasvavin tauoin, jotta yksi hidas hetki ei kaada
    koko aamun ajoa (näin kävi 10.12.2026).
    """
    pyynto = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    tauot = [10, 30, 90]  # sekunteja yritysten välissä
    for yritys in range(len(tauot) + 1):
        try:
            with urllib.request.urlopen(pyynto, timeout=30) as vastaus:
                return vastaus.read().decode("utf-8")
        except urllib.error.HTTPError as virhe:
            if virhe.code == 404:
                return None
            if virhe.code < 500 or yritys == len(tauot):
                raise
            syy = f"HTTP {virhe.code}"
        except (urllib.error.URLError, TimeoutError, ConnectionError) as virhe:
            if yritys == len(tauot):
                raise
            syy = str(virhe)
        print(f"  Haku epäonnistui ({syy}), uusi yritys {tauot[yritys]} s päästä: {url}")
        time.sleep(tauot[yritys])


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
    paiva = lue_paiva(alku)
    klo = lisa.get("start_time") or (alku[11:16] if "T" in alku else "")
    # Lähteessä on joskus päivämäärä luettu kellonajaksi (11.12. -> "11:12")
    if klo == f"{paiva.day:02d}:{paiva.month:02d}":
        klo = ""

    return {
        "artisti": (artisti or nimi).replace("­", ""),
        "tapahtuma": nimi,
        "venue": paikka.get("name", ""),
        "kaupunki": osoite.get("addressLocality", "") or lisa.get("venue_city", ""),
        "paiva": paiva,
        "klo": klo,
        "genre": lisa.get("genre") or "",
        "hinta": lisa.get("price") or "",
        "loppuunmyyty": on_loppuunmyyty(keikka, lisa),
        "linkki": keikka.get("url", ""),
    }


def keikkakortit(html: str) -> list[dict]:
    """Sivun keikkakortit ("Kaikki keikat" -osio).

    Kortit ovat ainoa paikka, jossa on sivun KAIKKI keikat linkkeineen:
    JSON-LD-datassa on vain 30 ensimmäistä, vaikka sivulla voi olla yli 70.
    Sivun alun "suosittuja"-nostot jätetään pois (ne ovat muilta päiviltä).
    """
    alku = html.find('id="kaikki-gigs"')
    if alku < 0:
        return []
    kortit = []
    for linkki, sisalto in re.findall(
        r'<a class="gcell" href="(/keikat/[^"]+)"(.*?)</a>', html[alku:], re.S
    ):
        paiva = re.search(r"(\d{4}-\d{2}-\d{2})$", linkki)
        nimi = re.search(r'<h3 class="gcn">(.*?)</h3>', sisalto, re.S)
        if not (paiva and nimi):
            continue
        venue = re.search(r'<div class="gcvenue">(.*?)</div>', sisalto, re.S)
        venue = htmllib.unescape(re.sub(r"<!-- -->", "", venue.group(1))) if venue else ""
        kortit.append({
            "url": PERUS_URL + linkki,
            "name": htmllib.unescape(nimi.group(1)),
            "paiva": paiva.group(1),
            "venue": venue.rsplit(", ", 1)[0],
        })
    return kortit


def hae_kaupunki(kaupunki: str) -> list[dict]:
    """Hakee kaupungin kaikki tulevat keikat.

    Lähteen sivut ovat välimuistissa tunteja, kukin eri-ikäisenä. Vuorokauden
    vaihduttua osa on vielä eilisen sivujaolla, jolloin yksi sivu toistuu ja
    toinen jää väliin (28.12.2026: Helsinki 1.-2.1. ja 9.-11.1.). Silloin
    kaupunki käydään myöhemmin uudelleen läpi ja tulokset yhdistetään.
    """
    keikat, ehea = _kay_sivut(kaupunki)
    for tauko in UUSINTATAUOT:
        if ehea:
            break
        print(f"  {kaupunki}: sivuja jäi väliin, uusi läpikäynti {tauko} s päästä")
        time.sleep(tauko)
        uudet, ehea = _kay_sivut(kaupunki)
        keikat = list({k["linkki"]: k for k in keikat + uudet}.values())
    if not ehea:
        print(f"  VAROITUS: {kaupunki}: keikkoja voi puuttua")
    return keikat


def _kay_sivut(kaupunki: str) -> tuple[list[dict], bool]:
    """Käy kaupungin sivut kerran läpi. Palauttaa keikat ja tiedon, saatiinko
    jokaiselta sivulta uusia keikkoja (False = jokin sivu vain toisti)."""
    tulos, ehea = [], True
    nahdyt_linkit: set[str] = set()
    for sivu in range(1, MAKS_SIVUJA + 1):
        url = f"{PERUS_URL}/{kaupunki}" + (f"/sivu/{sivu}" if sivu > 1 else "")
        # Lähde antaa joskus edellisen sivun uudelleen, jolloin yhden sivun
        # keikat jäisivät pois (24.12.2026: Helsinki 16.-19.1.). Haetaan silloin
        # sama sivu uudelleen.
        for tauko in (10, 30, None):
            html = hae_sivu(url)
            kortit = keikkakortit(html) if html else []
            if not kortit or any(k["url"] not in nahdyt_linkit for k in kortit):
                break
            print(f"  HUOM: {kaupunki} sivu {sivu} toisti jo haetut keikat"
                  + (f", uusi yritys {tauko} s päästä" if tauko else ""))
            if tauko:
                time.sleep(tauko)
            else:
                ehea = False
        nahdyt_linkit.update(k["url"] for k in kortit)
        if not kortit:
            break
        lisat = lisatiedot(html)
        jsonld = {k.get("url", ""): k for k in jsonld_keikat(html)}
        for kortti in kortit:
            lisa = lisat.get((kortti["name"], kortti["paiva"], kortti["venue"]))
            if lisa is None:   # varalla: haku pelkällä nimellä ja päivällä
                lisa = next((v for (n, p, _), v in lisat.items()
                             if n == kortti["name"] and p == kortti["paiva"]), {})
            # JSON-LD (esiintyjät, myyntitilanne) on vain osalle keikoista;
            # muille rakennetaan sama muoto kortin ja lisätietojen pohjalta.
            keikka = jsonld.get(kortti["url"]) or {
                "name": kortti["name"],
                "url": kortti["url"],
                "startDate": kortti["paiva"],
                "location": {"name": lisa.get("venue_name") or kortti["venue"]},
            }
            if lisa.get("artist") and not keikka.get("performer"):
                keikka["performer"] = {"name": lisa["artist"]}
            tulos.append(muunna(keikka, lisa) | {"hakukaupunki": kaupunki})
        time.sleep(TAUKO_SEKUNTIA)
    print(f"  {kaupunki}: {sivu - 1} sivua, {len(tulos)} keikkaa")
    return tulos, ehea


# ---------------------------------------------------------------------------
# 2. Muisti: milloin keikka nähtiin ensimmäisen kerran
# ---------------------------------------------------------------------------


def venueavain(venue: str) -> str:
    """Venuen nimi vertailukelpoiseksi: 'Linna-Bar' ja 'Linnabar' ovat sama."""
    return re.sub(r"[^a-z0-9åäö]", "", venue.lower())


def _slug(teksti: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", teksti.lower()).strip("-")


def _samat_venuet(a: str, b: str) -> bool:
    """'olympiastadion' ja 'helsinginolympiastadionclubstadion' ovat sama paikka."""
    return not a or not b or a in b or b in a or a[:6] == b[:6]


def _vastaava_linkki(k: dict, ehdokkaat: list[tuple[str, dict]]) -> str | None:
    """Etsii muistista saman päivän keikan, joka on sama kuin uusi keikka k.

    Sama keikka, jos osoite on lähes sama (venuen nimi vaihtui) tai jos
    artistin nimi esiintyy vanhassa osoitteessa ja venue on sama
    (keikkalista.fi toi saman keikan toisesta lähteestä eri osoitteella).
    """
    def osa(l: str) -> str:   # osoitteen loppu ilman päivämäärää
        return re.sub(r"-\d{4}-\d{2}-\d{2}$", "", l.rsplit("/", 1)[-1])
    uusi = osa(k["linkki"])
    artisti = _slug(k["artisti"])
    venue = venueavain(k["venue"])
    paras, paras_suhde = None, 0.0
    for linkki, tieto in ehdokkaat:
        vanha = osa(linkki)
        if (len(artisti) >= 4 and f"-{artisti}-" in f"-{vanha}-"
                and _samat_venuet(venue, tieto.get("venue", ""))):
            return linkki
        suhde = difflib.SequenceMatcher(None, uusi, vanha).ratio()
        if suhde > paras_suhde:
            paras, paras_suhde = linkki, suhde
    return paras if paras_suhde >= 0.85 else None


def paivita_muisti(keikat: list[dict], tanaan: date, rajatut: set[str] = frozenset()) -> None:
    """Lisää jokaiseen keikkaan kentän 'nahty' (ensimmäinen havaintopäivä).

    Rajattujen keikkojen osoitteet (rajatut) poistetaan muistista.

    Ensimmäisellä ajokerralla kaikki keikat merkitään 'alkuperäisiksi', jotta
    niitä ei näytetä uusina julkistuksina.

    Tilanteet, joissa uusi osoite EI ole uusi julkistus (11.12.2026 listalle
    tuli 95 "uutta", joista valtaosa oli vanhoja):
    - Keikan osoite vaihtuu (esim. venuen nimi muuttui "linna-bar" ->
      "linnabar") tai sama keikka tulee toisesta lähteestä eri osoitteella
      ("foo-fighters-take-cover-tour-2027-olympiastadion" ja
      "foo-fighters-helsingin-olympiastadion"). Tunnistetaan: samana päivänä
      on muistissa sama artisti samassa venuessa tai lähes sama osoite.
      Uusi osoite perii vanhan havaintopäivän.
    - Haku laajenee uuteen kaupunkiin (KAUPUNGIT): kaupungin keikat
      merkitään jo nähdyiksi KAUPUNKI_TASAUS_PV päivän ajan ensimmäisestä
      hausta, koska lähteen keikkamäärät vaihtelevat ajosta toiseen.
    - keikkalista.fi alkaa seurata uutta venueta, jolloin sen koko kalenteri
      ilmestyy kerralla (esim. M/S Victoria 22 keikkaa). Tunnistetaan: venueta
      ei ole nähty ennen ja siltä tulee kerralla vähintään UUSI_LAHDE_RAJA
      keikkaa. Nämä merkitään jo nähdyiksi.
    """
    ensimmainen_ajo = not MUISTI.exists()
    muisti = {} if ensimmainen_ajo else json.loads(MUISTI.read_text(encoding="utf-8"))

    muisti = {l: t for l, t in muisti.items() if l not in rajatut}

    # Venuet, jotka on nähty aiemmin: muistiin tallennetut sekä tämän haun
    # keikat, jotka olivat jo muistissa.
    tutut_venuet = {t["venue"] for t in muisti.values() if t.get("venue")}
    tutut_venuet |= {venueavain(k["venue"]) for k in keikat if k["linkki"] in muisti}

    # Kaupungin ensimmäinen hakupäivä (data/kaupungit.json). Alkuperäiset
    # kolme kaupunkia ovat mukana alusta (10.12.2026).
    kaupungit = (json.loads(KAUPUNKIMUISTI.read_text(encoding="utf-8")) if KAUPUNKIMUISTI.exists()
                 else {c: "2026-12-10" for c in ("helsinki", "tampere", "turku")})
    for c in KAUPUNGIT:
        if c not in kaupungit:
            kaupungit[c] = tanaan.isoformat()
            print(f"  Uusi kaupunki haussa: {c} (keikat eivät ole julkistuksia {KAUPUNKI_TASAUS_PV} päivään).")
    KAUPUNKIMUISTI.write_text(json.dumps(kaupungit, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    uudet_kaupungit = {c for c, pv in kaupungit.items()
                       if (tanaan - date.fromisoformat(pv)).days < KAUPUNKI_TASAUS_PV}

    uudet = [k for k in keikat if k["linkki"] not in muisti]
    # Tunnettujen keikkojen venuet talteen ennen vertailua
    for k in keikat:
        if k["linkki"] in muisti:
            muisti[k["linkki"]]["venue"] = venueavain(k["venue"])
    paivittain = {}   # päivä -> muistissa jo olevat keikat
    for linkki, tieto in muisti.items():
        paivittain.setdefault(tieto["paiva"], []).append((linkki, tieto))

    uusien_maara = {}
    for k in uudet:
        v = venueavain(k["venue"])
        uusien_maara[v] = uusien_maara.get(v, 0) + 1
    uudet_lahteet = {
        v for v, n in uusien_maara.items()
        if v not in tutut_venuet and n >= UUSI_LAHDE_RAJA
    }

    # Jos yhdellä ajolla tulee tunnetuista kaupungeista ja venueista
    # epätavallisen paljon uusia keikkoja, lähde on laajentunut tai sivutus
    # muuttunut (19.12.2026: 430 "uutta" kerralla). Niitä ei merkitä julkistuksiksi.
    ehdokkaat = [k for k in uudet if k["hakukaupunki"] not in uudet_kaupungit
                 and venueavain(k["venue"]) not in uudet_lahteet]
    # Raja nousee tauon mukana: 31.12.2026 jouluviikon 304 uutta tulivat kerralla,
    # koska lähde ei ollut päivittynyt viikkoon.
    tauko = ((tanaan - date.fromisoformat(UUSIEN_PAIVA.read_text().strip())).days
             if UUSIEN_PAIVA.exists() else 1)
    raja = SUURI_ERA_OSUUS + SUURI_ERA_LISA_PV * max(0, tauko - 1)
    lahde_laajeni = bool(muisti) and len(ehdokkaat) > raja * len(muisti)
    if ehdokkaat:
        UUSIEN_PAIVA.parent.mkdir(exist_ok=True)
        UUSIEN_PAIVA.write_text(tanaan.isoformat() + "\n")
    if lahde_laajeni:
        print(f"  Poikkeuksellisen paljon uusia keikkoja ({len(ehdokkaat)}): "
              "lähde laajeni, ei merkitty julkistuksiksi.")

    vaihtuneet = 0
    for k in uudet:
        paiva = k["paiva"].isoformat()
        nahty = "" if ensimmainen_ajo or lahde_laajeni else tanaan.isoformat()
        vanha = _vastaava_linkki(k, paivittain.get(paiva, []))
        if vanha:
            nahty = muisti[vanha]["nahty"]
            vaihtuneet += 1
        elif venueavain(k["venue"]) in uudet_lahteet or k["hakukaupunki"] in uudet_kaupungit:
            nahty = ""
        muisti[k["linkki"]] = {"nahty": nahty, "paiva": paiva}

    for k in keikat:
        muisti[k["linkki"]]["venue"] = venueavain(k["venue"])

        k["nahty"] = muisti[k["linkki"]]["nahty"]

    if vaihtuneet:
        print(f"  Jo tunnettu keikka uudella osoitteella: {vaihtuneet} (ei merkitty uusiksi).")
    for v in sorted(uudet_lahteet):
        print(f"  Uusi venue lähteessä: {v} ({uusien_maara[v]} keikkaa, ei merkitty uusiksi).")

    # Menneet keikat pois muistista
    muisti = {
        linkki: tieto for linkki, tieto in muisti.items()
        if tieto["paiva"] >= tanaan.isoformat()
    }
    MUISTI.parent.mkdir(exist_ok=True)
    # Yksi keikka per rivi, jotta muutokset näkyvät GitHubissa selkeästi
    rivit = [
        f"{json.dumps(linkki, ensure_ascii=False)}: {json.dumps(tieto, ensure_ascii=False)}"
        for linkki, tieto in sorted(muisti.items())
    ]
    MUISTI.write_text("{\n" + ",\n".join(rivit) + "\n}\n", encoding="utf-8")
    if ensimmainen_ajo:
        print("  Ensimmäinen ajo: kaikki nykyiset keikat merkitty jo nähdyiksi.")


# ---------------------------------------------------------------------------
# 3. Rajaukset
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
    if (any(re.search(m, k["venue"], re.I) for m in r.get("baarit", []))
            and not _sisaltaa(k["venue"], r.get("baarit_poikkeukset", []))):
        return "baari"
    if _sisaltaa(k["venue"], r.get("laivat", [])):
        return "laiva"
    if _sisaltaa(k["venue"], r.get("hotellit", [])):
        return "hotelli"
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


def on_karjessa(rivi: dict, r: dict) -> bool:
    """Onko keikka kaupungin kärkivenueissa. Jos kaupungille ei ole
    kärkilistaa, kaikki keikat ovat kärjessä."""
    karki = r.get("karki", {}).get(rivi["kaupunki"].lower())
    if not karki:
        return True
    return _sisaltaa(rivi["venue"], karki) is not None


# ---------------------------------------------------------------------------
# 4. Peräkkäisten esitysten yhdistäminen
# ---------------------------------------------------------------------------


def perusnimi(tapahtuma: str) -> str:
    """'Loppuunmyyty X: Show (klo 19:00)' -> 'x: show'"""
    nimi = re.sub(r"\(klo \d{1,2}[:.]\d{2}\)", "", tapahtuma, flags=re.I)
    nimi = re.sub(r"^loppuunmyyty\s*", "", nimi.strip(), flags=re.I)
    return re.sub(r"\s+", " ", nimi).strip().lower()


def paivateksti(p: date) -> str:
    return f"{VIIKONPAIVAT[p.weekday()]} {p.day}.{p.month}."


def esitysteksti(k: dict) -> str:
    teksti = paivateksti(k["paiva"])
    if k["klo"]:
        teksti += f" {k['klo']}"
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
        nahdyt = [k["nahty"] for k in ryhma if k.get("nahty")]
        rivit.append({
            "paiva": eka["paiva"],
            "klo": eka["klo"],
            "artisti": eka["artisti"],
            "tapahtuma": re.sub(r"\s*\(klo \d{1,2}[:.]\d{2}\)", "", eka["tapahtuma"]),
            "venue": " / ".join(dict.fromkeys(k["venue"] for k in ryhma)),
            "kaupunki": eka["kaupunki"],
            "genre": eka["genre"],
            "esityksia": len(ryhma),
            "esitykset": ", ".join(esitysteksti(k) for k in ryhma),
            "loppuunmyyty": tilanne,
            "hinta": eka["hinta"],
            "nahty": max(nahdyt) if nahdyt else "",
            "linkki": eka["linkki"],
        })
    return sorted(rivit, key=lambda r: (r["paiva"], r["klo"], r["kaupunki"]))


# ---------------------------------------------------------------------------
# 5. Tulosteet
# ---------------------------------------------------------------------------

CSS = """
body{font:15px/1.45 -apple-system,Segoe UI,Roboto,sans-serif;max-width:860px;margin:0 auto;padding:16px;color:#1d1d1f;background:#fafafa}
h1{font-size:24px;margin:0 0 4px}
.info{color:#666;font-size:13px;margin-bottom:20px}
nav a{margin-right:12px;font-size:14px}
h2{font-size:20px;margin:32px 0 6px;padding-bottom:4px;border-bottom:2px solid #1d1d1f}
h3{font-size:15px;margin:22px 0 4px;color:#444;text-transform:uppercase;letter-spacing:.04em}
h4{font-size:13px;margin:14px 0 2px;color:#888;font-weight:600}
.k{display:flex;gap:10px;padding:6px 0;border-bottom:1px solid #e5e5e5}
.aika{flex:0 0 46px;color:#888;font-size:13px;padding-top:2px}
.sis{flex:1;min-width:0}
.nimi a{color:#1d1d1f;font-weight:600;text-decoration:none}
.nimi a:hover{text-decoration:underline}
.lisa{font-size:13px;color:#666}
.t{display:inline-block;font-size:11px;font-weight:700;padding:1px 6px;border-radius:3px;margin-left:6px;vertical-align:1px}
.uusi{background:#d7f5dd;color:#0b6b22}
.loppu{background:#fde0e0;color:#a30000}
.g{background:#eee;color:#555;font-weight:500}
.tiivis .k{padding:3px 0}
.tiivis .nimi a{font-weight:500}
.tyhja{color:#888;font-style:italic}
.myoh{margin:18px 0 2px;padding:3px 8px;background:#d7f5dd;color:#0b6b22;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;border-radius:3px}
"""


def _rivi_html(r: dict, tanaan: date, nayta_paiva: bool = False) -> str:
    e = htmllib.escape
    merkit = ""
    if r["nahty"] and (tanaan - date.fromisoformat(r["nahty"])).days < UUSI_PAIVAA:
        merkit += '<span class="t uusi">UUSI</span>'
    if r["loppuunmyyty"]:
        merkit += f'<span class="t loppu">LOPPUUNMYYTY{"" if r["loppuunmyyty"] in ("kyllä", "kaikki") else " " + r["loppuunmyyty"]}</span>'
    if r["genre"]:
        merkit += f'<span class="t g">{e(GENRENIMET.get(r["genre"], r["genre"]))}</span>'

    lisa = [e(r["venue"])]
    if r["tapahtuma"] != r["artisti"]:
        lisa.insert(0, e(r["tapahtuma"]))
    if r["esityksia"] > 1:
        lisa.append(f'{r["esityksia"]} esitystä: {e(r["esitykset"])}')
    if r["hinta"] and "loppuunmyyty" not in r["hinta"].lower():
        lisa.append(e(r["hinta"]))

    aika = paivateksti(r["paiva"]) if nayta_paiva else (r["klo"] or "")
    return (
        f'<div class="k"><div class="aika">{e(aika)}</div><div class="sis">'
        f'<div class="nimi"><a href="{e(r["linkki"])}" target="_blank">{e(r["artisti"])}</a>{merkit}</div>'
        f'<div class="lisa">{" · ".join(lisa)}</div></div></div>'
    )


def _paivittain(rivit: list[dict], tanaan: date, loppu: date | None = None) -> str:
    """Rivit päivä kerrallaan. Jos loppu on annettu, sitä myöhemmät rivit
    (uudet julkistukset kauempana) erotetaan omaksi jaksokseen."""
    osat, edellinen = [], None
    for r in rivit:
        if loppu and r["paiva"] > loppu and (edellinen is None or edellinen <= loppu):
            osat.append('<div class="myoh">Myöhemmin: uudet julkistukset</div>')
        if r["paiva"] != edellinen:
            osat.append(f"<h4>{paivateksti(r['paiva'])}</h4>")
            edellinen = r["paiva"]
        osat.append(_rivi_html(r, tanaan))
    return "".join(osat) or '<p class="tyhja">Ei keikkoja.</p>'


def kirjoita_html(uudet: list[dict], lista: list[dict], rajaukset: dict, tanaan: date, loppu: date) -> None:
    kaupungit = list(dict.fromkeys(r["kaupunki"] for r in lista + uudet))
    def ascii(c: str) -> str:
        return c.lower().replace("ä", "a").replace("ö", "o")
    kaupungit.sort(key=lambda c: KAUPUNGIT.index(ascii(c)) if ascii(c) in KAUPUNGIT else 99)

    osat = [
        f"<h1>Keikkalista</h1><div class='info'>Päivitetty {paivateksti(tanaan)}{tanaan.year} · "
        f"keikat {paivateksti(tanaan)} – {paivateksti(loppu)} · "
        f"{len(uudet)} uutta julkistusta lähipäiville · "
        f"{sum(r['paiva'] > loppu for r in lista)} uutta myöhemmin · "
        f"{sum(r['paiva'] <= loppu for r in lista)} keikkaa listalla</div>",
        "<nav><a href='#uudet'>Uudet julkistukset</a>"
        + "".join(f"<a href='#{c.lower()}'>{c}</a>" for c in kaupungit) + "</nav>",
        f"<h2 id='uudet'>Uudet julkistukset</h2>"
        f"<div class='info'>Viimeisen {UUSI_PAIVAA} päivän aikana ilmestyneet keikat seuraavalle "
        f"{PAIVIA_ETEENPAIN} päivälle, kärkivenuet ensin. Myöhemmät uudet julkistukset ovat "
        f"kaupunkien listoissa UUSI-merkinnällä.</div>",
    ]
    for c in kaupungit:
        omat = [r for r in uudet if r["kaupunki"] == c]
        if not omat:
            continue
        karki = sorted((r for r in omat if on_karjessa(r, rajaukset)), key=lambda r: (r["paiva"], r["klo"]))
        muut = sorted((r for r in omat if not on_karjessa(r, rajaukset)), key=lambda r: (r["paiva"], r["klo"]))
        osat.append(f"<h3>{c}</h3>")
        if muut:
            osat.append(f"<h4>Kärkivenuet ({len(karki)})</h4>")
        osat.extend(_rivi_html(r, tanaan, nayta_paiva=True) for r in karki)
        if muut:
            osat.append(f"<h4>Muut ({len(muut)})</h4><div class='tiivis'>"
                        + "".join(_rivi_html(r, tanaan, nayta_paiva=True) for r in muut) + "</div>")
    if not uudet:
        osat.append('<p class="tyhja">Ei uusia julkistuksia.</p>')

    for c in kaupungit:
        omat = [r for r in lista if r["kaupunki"] == c]
        karki = [r for r in omat if on_karjessa(r, rajaukset)]
        muut = [r for r in omat if not on_karjessa(r, rajaukset)]
        osat.append(f"<h2 id='{c.lower()}'>{c} <small style='font-weight:400;color:#888'>({len(omat)})</small></h2>")
        if muut:
            osat.append(f"<h3>Kärkivenuet ({len(karki)})</h3>" + _paivittain(karki, tanaan, loppu))
            osat.append(f"<h3>Muut ({len(muut)})</h3><div class='tiivis'>" + _paivittain(muut, tanaan, loppu) + "</div>")
        else:
            osat.append(_paivittain(karki, tanaan, loppu))

    sivu = (
        "<!DOCTYPE html><html lang='fi'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        "<meta name='robots' content='noindex,nofollow'>"   # ei hakukoneisiin
        f"<title>Keikkalista {tanaan.day}.{tanaan.month}.</title><style>{CSS}</style></head><body>"
        + "".join(osat) + "</body></html>"
    )
    HTML_TIEDOSTO.write_text(sivu, encoding="utf-8")


def kirjoita_csv(uudet: list[dict], lista: list[dict], rajaukset: dict) -> None:
    kentat = ["osio", "paivamaara", "klo", "artisti", "tapahtuma", "venue", "kaupunki",
              "genre", "esityksia", "esitykset", "loppuunmyyty", "hinta", "nahty_ensin", "linkki"]
    with open(CSV_TIEDOSTO, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=kentat)
        w.writeheader()
        for osio, rivit in (("uusi julkistus", uudet), ("lista", lista)):
            for r in rivit:
                if osio == "lista":
                    osio_nimi = "kärki" if on_karjessa(r, rajaukset) else "muut"
                else:
                    osio_nimi = osio
                w.writerow({
                    "osio": osio_nimi, "paivamaara": r["paiva"].isoformat(), "klo": r["klo"],
                    "artisti": r["artisti"], "tapahtuma": r["tapahtuma"], "venue": r["venue"],
                    "kaupunki": r["kaupunki"], "genre": r["genre"], "esityksia": r["esityksia"],
                    "esitykset": r["esitykset"], "loppuunmyyty": r["loppuunmyyty"],
                    "hinta": r["hinta"], "nahty_ensin": r["nahty"], "linkki": r["linkki"],
                })


# ---------------------------------------------------------------------------


def main():
    tanaan = date.today()
    loppu = tanaan + timedelta(days=PAIVIA_ETEENPAIN)
    print(f"Haetaan kaikki tulevat keikat ({tanaan})")

    kaikki = []
    for kaupunki in KAUPUNGIT:
        kaikki.extend(hae_kaupunki(kaupunki))
    kaikki = [k for k in {k["linkki"]: k for k in kaikki}.values() if k["paiva"] >= tanaan]

    # Rajatut pois heti: niitä ei lasketa, seurata eikä tallenneta muistiin.
    rajaukset = lue_rajaukset()
    pidetyt, syyt = [], {}
    for k in kaikki:
        syy = poiston_syy(k, rajaukset)
        if syy:
            syyt[syy] = syyt.get(syy, 0) + 1
        else:
            pidetyt.append(k)
    pidetyt_linkit = {k["linkki"] for k in pidetyt}
    paivita_muisti(pidetyt, tanaan, {k["linkki"] for k in kaikki} - pidetyt_linkit)

    rivit = yhdista_perakkaiset(pidetyt)

    def on_uusi(r: dict) -> bool:
        return bool(r["nahty"]) and (tanaan - date.fromisoformat(r["nahty"])).days < UUSI_PAIVAA

    # Uudet julkistukset -osioon vain lähipäivien uutuudet; myöhemmät uutuudet
    # näytetään kaupunkien listoissa 14 päivän keikkojen perässä.
    uudet = [r for r in rivit if on_uusi(r) and r["paiva"] <= loppu]
    lista = [r for r in rivit if r["paiva"] <= loppu or on_uusi(r)]
    myohemmat = sum(r["paiva"] > loppu for r in lista)

    kirjoita_html(uudet, lista, rajaukset, tanaan, loppu)
    kirjoita_csv(uudet, lista, rajaukset)

    print(f"\nTulevia keikkoja rajausten jälkeen {len(pidetyt)}. Rajattu pois {len(kaikki) - len(pidetyt)}:")
    for syy, maara in sorted(syyt.items(), key=lambda x: -x[1]):
        print(f"  {syy}: {maara}")
    print(f"Uusia julkistuksia seuraavalle {PAIVIA_ETEENPAIN} päivälle: {len(uudet)}")
    print(f"Listalla seuraavat {PAIVIA_ETEENPAIN} päivää: {len(lista) - myohemmat} riviä "
          f"+ {myohemmat} myöhempää uutta julkistusta")
    print(f"Tallennettu: {HTML_TIEDOSTO.name}, {CSV_TIEDOSTO.name}")


if __name__ == "__main__":
    main()
