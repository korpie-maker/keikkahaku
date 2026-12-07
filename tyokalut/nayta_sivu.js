// Avaa sivun oikeassa (näkymättömässä) selaimessa ja tulostaa sen näkyvän
// tekstin sekä lippujen värimerkit (esim. Tiketin vihreät pisteet).
// Tarvitaan, koska lipunmyyjien lippuosiot latautuvat vasta selaimessa.
//
// Käyttö:  node tyokalut/nayta_sivu.js <osoite> [kuvatiedosto.png]
// Vaatii Playwrightin (valmiina Clauden pilviympäristössä).
const { chromium } = require('playwright');

(async () => {
  const [osoite, kuva] = process.argv.slice(2);
  if (!osoite) { console.error('Anna sivun osoite.'); process.exit(1); }
  const selain = await chromium.launch();
  const sivu = await selain.newPage({ viewport: { width: 1200, height: 1600 } });
  await sivu.goto(osoite, { waitUntil: 'networkidle', timeout: 60000 });
  await sivu.waitForTimeout(4000); // lippuosio latautuu viiveellä
  console.log(await sivu.evaluate(() => document.body.innerText));
  const merkit = await sivu.evaluate(() =>
    [...document.querySelectorAll('[class*="indicator"]')]
      .map(e => e.className.toString()).filter(c => /indicator-(?!wrap)\w+/.test(c)));
  console.log('\n=== LIPPUJEN VÄRIMERKIT ===');
  console.log(merkit.length ? merkit.join('\n') : '(ei värimerkkejä)');
  if (kuva) await sivu.screenshot({ path: kuva });
  await selain.close();
})();
