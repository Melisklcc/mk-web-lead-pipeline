// Mobilde (390px) yatay taşma var mı. Kullanım: node mobil-kontrol.js dosya.html [...]
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  let bad = 0;
  for (const f of process.argv.slice(2)) {
    const pg = await b.newPage({ viewport: { width: 390, height: 800 } });
    await pg.goto('file://' + require('path').resolve(f), { waitUntil: 'load' }).catch(()=>{});
    const r = await pg.evaluate(() => {
      const w = document.documentElement.clientWidth;
      const off = [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > w + 2 && getComputedStyle(e).position !== 'fixed').slice(0,5).map(e => e.tagName + '.' + e.className);
      return { sw: document.documentElement.scrollWidth, w, off };
    });
    const ok = r.sw <= r.w + 2;
    console.log((ok ? 'TAMAM ' : 'HATA  ') + f + ` scrollWidth=${r.sw}/${r.w}` + (ok ? '' : ' taşan: ' + r.off.join(', ')));
    if (!ok) bad = 1;
    await pg.close();
  }
  await b.close(); process.exit(bad);
})();
