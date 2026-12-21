// Tulostaa sivun näkyvän tekstin oikeassa (näkymättömässä) selaimessa.
// Festivaalien viikkoseuranta käyttää tätä sivuille, jotka rakentuvat
// vasta selaimessa (lista.toml: selain = true).
// Käyttö:  node tyokalut/sivun_teksti.js <osoite>
const { chromium } = require('playwright');

(async () => {
  const selain = await chromium.launch();
  const sivu = await selain.newPage({ viewport: { width: 1200, height: 1600 } });
  await sivu.goto(process.argv[2], { waitUntil: 'load', timeout: 60000 });
  await sivu.waitForTimeout(6000); // sisältö latautuu viiveellä
  console.log(await sivu.evaluate(() => document.body.innerText));
  await selain.close();
})().catch(e => { console.error(e.message); process.exit(1); });
