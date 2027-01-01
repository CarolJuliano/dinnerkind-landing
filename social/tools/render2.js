const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const shows = JSON.parse(fs.readFileSync(process.env.SHOWS||'/tmp/dk/c/shows.json','utf8'));
const ph = (p) => p.includes(':') ? `file:///tmp/lib/raw/${p.split(':')[0]}_${String(p.split(':')[1]).padStart(2,'0')}.jpg` : `${IMG}${p}`;
const IMG = 'file:///tmp/dk/img/';
const OUT = process.argv[2] || '/tmp/dk/out';
const only = process.argv[3];
const H0 = parseInt(process.argv[4] || '1920');
const SAFE = process.env.SAFE === '1' && H0 === 1920;
const H = SAFE ? 1350 : H0; // SAFE renders the 4:5 layout inside a 1920 page
const css45 = `
body{height:1350px}
.brand{top:56px;font-size:42px}
.brand img{width:76px;height:76px;border-radius:18px}
.count{top:82px}
.hook{top:200px}
.hook h1{font-size:92px}
.lh{font-size:80px}
.col{top:180px;bottom:70px}
.num{width:96px;height:96px;font-size:54px;margin-bottom:26px}
.photo{min-height:380px;margin-top:40px}
.ptext{top:170px}
.ptext h2{font-size:64px}
.ptext p{font-size:40px}
`;

const css = `
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:'Inter';color:#1d1a2b;background:#FFF7EE;position:relative}
em{font-style:normal;color:#5a4bf0}
.bg{position:absolute;inset:0;background-size:cover}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,14,10,.78) 0%,rgba(20,14,10,.55) 45%,rgba(20,14,10,.25) 75%,rgba(20,14,10,.55) 100%)}
.brand{position:absolute;top:120px;left:80px;display:flex;align-items:center;gap:18px;font:800 50px Inter;color:#fff}
.brand img{width:92px;height:92px;border-radius:22px}
.brand.dark{color:#1d1a2b}
.hook{position:absolute;left:80px;right:110px;top:300px}
.hook h1{font:900 108px/1.06 'Inter Display';color:#fff;letter-spacing:-1px}
.hook p{margin-top:44px;font:600 48px/1.3 Inter;color:#fff;opacity:.95}
.top{position:absolute;left:80px;right:120px;top:230px}
.num{display:inline-flex;align-items:center;justify-content:center;width:120px;height:120px;border-radius:60px;background:#F26A1B;color:#fff;font:900 68px 'Inter Display';margin-bottom:40px}
.top h2{font:800 80px/1.1 'Inter Display';letter-spacing:-.5px}
.top p{margin-top:30px;font:500 48px/1.32 Inter;color:#3b3650}
.col{position:absolute;left:80px;right:80px;top:240px;bottom:330px;display:flex;flex-direction:column}
.col h2{font:800 80px/1.1 'Inter Display';letter-spacing:-.5px;margin-right:40px}
.col p{margin-top:28px;font:500 48px/1.32 Inter;color:#3b3650;margin-right:40px}
.photo{flex:1;margin-top:56px;min-height:620px;border-radius:44px;background-size:cover;box-shadow:0 20px 50px rgba(60,30,10,.18)}
.lh{font:900 96px/1.05 'Inter Display';letter-spacing:-1px;margin-right:30px}
.count{position:absolute;right:80px;top:132px;font:600 34px Inter;color:#9a8f86}
.phonewrap{position:absolute;bottom:240px;right:110px}
.phone{width:500px;height:1086px;border-radius:72px;background:#111;padding:16px;box-shadow:0 30px 70px rgba(0,0,0,.45)}
.phone img{width:100%;height:100%;border-radius:58px;object-fit:cover;object-position:top}
.ptext{position:absolute;left:80px;right:110px;top:250px}
.ptext h2{font:800 76px/1.1 'Inter Display';color:#fff;letter-spacing:-.5px}
.ptext p{margin-top:26px;font:500 44px/1.32 Inter;color:#fff;opacity:.95}
.ptext.narrow{right:640px}
.url{display:inline-block;margin-top:44px;padding:22px 40px;border-radius:60px;background:#5B4CF5;color:#fff;font:700 46px Inter}
.store{margin-top:24px;font:600 38px Inter;color:#fff;opacity:.95}
`;


const cssLight = `
body{background:#fff;color:#17161f}
body:before{content:'';position:absolute;inset:0;z-index:-1;background:
 radial-gradient(900px 700px at 85% 0%,#e9e6fd 0%,rgba(233,230,253,0) 70%),
 radial-gradient(1000px 800px at 0% 100%,#ece9fd 0%,rgba(236,233,253,0) 70%),#fbfbff}
.brand{left:0;right:0;justify-content:center}
.brand.dark{color:#17161f}
.count{color:#77758a}
.num{background:#e8661e}
.col p,.top p{color:#4d4b5c}
.photo{box-shadow:0 20px 50px rgba(60,50,140,.16)}
.ctr{text-align:center;align-items:center}
.ctr h1,.ctr h2,.ctr p{margin-left:0;margin-right:0}
.ctr .photo{width:100%}
.url{background:#5a4bf0}
`;

function slideHTML(s, i, n) {
  const LIGHTCSS = process.env.LIGHT === '1' ? cssLight : '';
  const bg = (p, pos, z) => `background-image:url('${ph(p)}');background-position:${pos || '50% 50%'}${z ? `;background-size:${z}%` : ''}`;
  const brand = (dark) => `<div class="brand ${dark ? 'dark' : ''}"><img src="${IMG}icon.png">Dinnerkind</div>`;
  let body = '';
  const LIGHT = process.env.LIGHT === '1';
  if (LIGHT && s.type === 'hook') {
    body = `${brand(true)}<div class="col ctr"><h1 class="lh">${s.title}</h1>${s.sub ? `<p>${s.sub}</p>` : ''}
      <div class="photo" style="${bg(s.photo, s.pos)}"></div></div>`;
  } else if (LIGHT && (s.type === 'phone' || s.type === 'cta')) {
    const cta = s.type === 'cta';
    const DLc = cta && process.env.DL === '1'; const pw = DLc ? (H===1350?270:430) : (H===1350?310:500), phh = Math.round(pw*2.17);
    body = `${cta ? brand(true) : `${brand(true)}<div class="count">${i + 1} / ${n}</div>`}
      <div class="col ${cta?'ctr':''}" style="bottom:auto"><h2 style="font-size:${H===1350?60:74}px">${s.title}</h2>
      ${cta ? (process.env.DL === '1' ? `<div style="margin-top:${H===1350?28:40}px;font:800 ${H===1350?44:54}px/1.15 'Inter Display';color:#17161f">Download free on<br><em>iPhone and Android</em></div><div class="url" style="margin-top:${H===1350?22:30}px">dinnerkindapp.com</div>` : `<div style="display:flex;align-items:center;justify-content:center;gap:30px;margin-top:36px"><div class="url" style="margin-top:0">dinnerkindapp.com</div><div class="store" style="margin-top:0;color:#3b3650">Free on iPhone<br>and Android</div></div>`) : (s.body ? `<p>${s.body}</p>` : '')}</div>
      <div class="phonewrap" style="top:${DLc ? (H===1350?640:840) : (H===1350?560:760)}px;bottom:auto;left:50%;right:auto;transform:translateX(-50%)"><div class="phone" style="width:${pw}px;height:${phh}px;border-radius:64px;box-shadow:0 30px 70px rgba(60,30,10,.25)"><img src="${IMG}${s.screen}" style="border-radius:50px"></div></div>`;
  } else if (s.type === 'hook') {
    body = `<div class="bg" style="${bg(s.photo, s.pos)}"></div><div class="shade"></div>${brand()}
      <div class="hook"><h1>${s.title}</h1>${s.sub ? `<p>${s.sub}</p>` : ''}</div>`;
  } else if (s.type === 'item' || s.type === 'text') {
    const long = s.title.replace(/<[^>]+>/g, '').length;
    const fs = long > 60 ? 70 : long > 40 ? 78 : 86;
    body = `${brand(true)}<div class="count">${i + 1} / ${n}</div>
      <div class="col">${s.num ? `<div class="num">${s.num}</div>` : ''}<h2 style="font-size:${fs}px">${s.title}</h2>${s.body ? `<p>${s.body}</p>` : ''}
      <div class="photo" style="${bg(s.photo, s.pos, s.zoom)}"></div></div>`;
  } else if (s.type === 'phone') {
    body = `<div class="bg" style="${bg(s.photo, s.pos)}"></div><div class="shade"></div>
      <div class="ptext"><h2>${s.title}</h2>${s.body ? `<p>${s.body}</p>` : ''}</div>
      <div class="phonewrap" style="bottom:${H===1350?50:200}px;right:110px"><div class="phone" style="width:${H===1350?330:440}px;height:${H===1350?717:956}px;border-radius:64px"><img src="${IMG}${s.screen}" style="border-radius:50px"></div></div>`;
  } else if (s.type === 'cta') {
    body = `<div class="bg" style="${bg(s.photo, s.pos)}"></div><div class="shade"></div>${brand()}
      <div class="ptext" style="top:${H===1350?170:250}px"><h2 style="font-size:${H===1350?60:72}px">${s.title}</h2>
      <div style="display:flex;align-items:center;gap:30px;margin-top:40px"><div class="url" style="margin-top:0">dinnerkindapp.com</div><div class="store" style="margin-top:0">Free on iPhone<br>and Android</div></div></div>
      <div class="phonewrap" style="bottom:${H===1350?50:300}px;left:${H===1350?360:310}px;right:auto"><div class="phone" style="width:${H===1350?360:460}px;height:${H===1350?782:1000}px;border-radius:66px"><img src="${IMG}${s.screen}" style="border-radius:52px"></div></div>`;
  }
  if (SAFE) {
    // SAFE=1 (9:16 only): lay the slide out as the compact 4:5 design, shrink it and center it
    // between Instagram/TikTok's top bar (search, tabs) and the caption/buttons at the bottom.
    const sc = parseFloat(process.env.SAFE_SCALE || '0.92'), top = parseInt(process.env.SAFE_TOP || '285');
    return `<!doctype html><html><head><meta charset="utf-8"><style>${css}${css45}${LIGHTCSS}
body{height:1920px}.stage{position:absolute;left:0;top:${top}px;width:1080px;height:1350px;transform:scale(${sc});transform-origin:50% 0}.brand{font-size:50px}.brand img{width:88px;height:88px}</style></head><body><div class="stage">${body}</div></body></html>`;
  }
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css}${H===1350?css45:''}${LIGHTCSS}</style></head><body>${body}</body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: H0 }, deviceScaleFactor: 1 });
  for (const show of shows) {
    if (only && !only.split(',').includes(String(show.n))) continue;
    const dir = path.join(OUT, show.file);
    fs.mkdirSync(dir, { recursive: true });
    for (let i = 0; i < show.slides.length; i++) {
      fs.writeFileSync('/tmp/dk/slide.html', slideHTML(show.slides[i], i, show.slides.length)); await page.goto('file:///tmp/dk/slide.html', { waitUntil: 'load' });
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: path.join(dir, `Slide ${String(i + 1).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 92 });
    }
    fs.writeFileSync(path.join(dir, 'Caption.txt'), show.caption + '\n');
  }
  await browser.close();
})();
