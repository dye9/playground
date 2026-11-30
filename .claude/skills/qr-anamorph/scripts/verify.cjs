// Render the sculpture headless, then decode with jsQR from the eye point and from the side.
//   node verify.cjs <page.html> "<query string>" <outDir>
// CDN requests (jsdelivr) are served from the local node_modules in NODE_PATH (see verify.sh).
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const { PNG } = require('pngjs'); const jsQR = require('jsqr');
const [page_, query = '', out = '.'] = process.argv.slice(2);
const mods = process.env.NODE_PATH.split(':')[0];

function decode(buf) {
  const png = PNG.sync.read(buf);
  const r = jsQR(new Uint8ClampedArray(png.data), png.width, png.height, { inversionAttempts: 'attemptBoth' });
  return r ? r.data : null;
}
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 900, height: 900 } });
  const errors = []; p.on('pageerror', e => errors.push(e.message)); p.on('console', m => m.type() === 'error' && errors.push(m.text()));
  await p.route('https://cdn.jsdelivr.net/npm/**', r => {
    const m = r.request().url().match(/npm\/([^@]+)@[^/]+\/(.*)$/);
    const f = m && path.join(mods, m[1], m[2]);
    return f && fs.existsSync(f) ? r.fulfill({ path: f, contentType: f.endsWith('.js') ? 'text/javascript' : undefined }) : r.abort();
  });
  await p.goto('file://' + path.resolve(page_) + (query ? '?' + query : ''));
  await p.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
  await p.waitForTimeout(800);
  // side view (default orbit pose, auto-rotate paused for a stable shot)
  await p.evaluate(() => { const c = document.querySelector('canvas'); });
  const side = await p.screenshot({ path: path.join(out, 'side.png') });
  await p.evaluate(() => window.__snap()); await p.waitForTimeout(600);
  const eye = await p.screenshot({ path: path.join(out, 'eye.png') });
  console.log(JSON.stringify({ query, eyeDecoded: decode(eye), sideDecoded: decode(side), errors: errors.slice(0, 3) }));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
