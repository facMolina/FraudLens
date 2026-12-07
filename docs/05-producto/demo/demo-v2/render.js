const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const dir = __dirname;
  const out = path.join(dir, 'frames');
  fs.mkdirSync(out, { recursive: true });
  const fps = 30, dur = Number(process.argv[2] || 39.6);
  const only = process.argv[3] ? process.argv[3].split(',').map(Number) : null;
  const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  if (process.env.TIMES) await page.addInitScript(t => { window.T = JSON.parse(t); }, process.env.TIMES);
  await page.goto('file://' + path.join(dir, 'escena.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const total = Math.round(dur * fps);
  const list = only ? only.map(s => Math.round(s * fps)) : [...Array(total).keys()];
  for (const i of list) {
    await page.evaluate(t => window.render(t), i / fps);
    await page.screenshot({ path: path.join(out, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  const fam = await page.evaluate(() => getComputedStyle(document.querySelector('h1')).fontFamily + ' | plex cargada: ' + document.fonts.check('700 40px Plex'));
  console.log('frames', list.length, fam);
  await browser.close();
})();
