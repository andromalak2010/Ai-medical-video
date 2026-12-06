// Render transparent 1080x1920 overlay PNGs (Arabic cards, pills, red arrows) for each shot.
// Usage: node render_overlays.js overlays.json outDir
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const [, , specPath, outDir] = process.argv;
const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const W = 1080, H = 1920;
const NAVY = '#14315c', RED = '#d32f2f', YEL = '#ffe066';

const css = `
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;background:transparent;overflow:hidden}
body{font-family:'Noto Kufi Arabic','Noto Sans Arabic',sans-serif;direction:rtl}
.abs{position:absolute}
.card{left:70px;right:70px;text-align:center;font-weight:800;font-size:60px;line-height:1.45;
  padding:26px 34px;border-radius:34px;background:#fff;color:${NAVY};border:5px solid ${RED};
  box-shadow:0 10px 28px rgba(0,0,0,.28);white-space:pre-line}
.card.navy{background:${NAVY};color:#fff;border-color:${YEL}}
.card.yellow{background:${YEL};color:${NAVY};border-color:${NAVY}}
.pill{transform:translate(50%,-50%);background:${NAVY};color:#fff;font-weight:800;font-size:40px;
  padding:10px 30px;border-radius:999px;border:4px solid ${YEL};white-space:nowrap;box-shadow:0 6px 16px rgba(0,0,0,.3)}
.side{transform:translate(50%,-50%);background:#fff;color:${NAVY};font-weight:800;font-size:48px;
  padding:14px 34px;border-radius:26px;border:5px solid ${RED};white-space:nowrap;box-shadow:0 8px 20px rgba(0,0,0,.3)}
.tl{transform:translate(50%,-100%);background:#fff;font-weight:800;font-size:34px;padding:8px 18px;
  border-radius:20px;border:5px solid;white-space:nowrap;color:${NAVY};box-shadow:0 6px 14px rgba(0,0,0,.3)}
.lbl{transform:translate(0,-50%);background:#fff;font-weight:800;font-size:40px;padding:8px 22px;border-radius:20px;
  border:5px solid;white-space:nowrap;box-shadow:0 6px 14px rgba(0,0,0,.3)}
.myth,.fact{left:60px;right:60px;text-align:center;font-weight:800;font-size:56px;line-height:1.5;padding:34px 30px;
  border-radius:36px;background:#fff;white-space:pre-line;box-shadow:0 12px 30px rgba(0,0,0,.35)}
.myth{border:7px solid ${RED};color:${RED}}
.fact{border:7px solid #2e7d32;color:#1b5e20}
.brand{left:0;right:0;text-align:center;font-family:'DejaVu Sans',sans-serif;font-weight:800;font-size:68px;color:#fff;
  direction:ltr;text-shadow:0 4px 14px rgba(0,0,0,.7)}
.glass{border-radius:36px;background:linear-gradient(135deg,rgba(255,255,255,.38),rgba(220,240,250,.18));
  border:3px solid rgba(255,255,255,.85);box-shadow:0 10px 40px rgba(0,40,70,.25), inset 0 0 40px rgba(255,255,255,.35);backdrop-filter:blur(2px)}
.gtitle{text-align:center;font-weight:800;color:${NAVY};text-shadow:0 2px 6px rgba(255,255,255,.9)}
.gitem{display:flex;align-items:center;gap:18px;font-weight:800;color:${NAVY};background:rgba(255,255,255,.82);
  border-radius:22px;padding:10px 22px;border-right:10px solid ${RED};box-shadow:0 6px 16px rgba(0,40,70,.22);white-space:nowrap;overflow:hidden}
.gitem .ic{font-family:'Noto Color Emoji';}
.dim{left:0;top:0;width:${W}px;height:${H}px;background:rgba(255,250,240,.35)}
`;

function arrowSVG(fx, fy, tx, ty, color = RED) {
  // curved arrow ending exactly on (tx,ty)
  const mx = (fx + tx) / 2 + (ty - fy) * 0.25, my = (fy + ty) / 2 - (tx - fx) * 0.25;
  const ang = Math.atan2(ty - my, tx - mx), L = 38;
  const a1 = [tx - L * Math.cos(ang - 0.45), ty - L * Math.sin(ang - 0.45)];
  const a2 = [tx - L * Math.cos(ang + 0.45), ty - L * Math.sin(ang + 0.45)];
  return `<svg class="abs" style="left:0;top:0" width="${W}" height="${H}">
   <path d="M${fx},${fy} Q${mx},${my} ${tx},${ty}" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round"/>
   <path d="M${fx},${fy} Q${mx},${my} ${tx},${ty}" stroke="${color}" stroke-width="9" fill="none" stroke-linecap="round"/>
   <polygon points="${tx},${ty} ${a1[0]},${a1[1]} ${a2[0]},${a2[1]}" fill="${color}" stroke="#fff" stroke-width="3"/>
   <circle cx="${tx}" cy="${ty}" r="14" fill="none" stroke="${color}" stroke-width="5"/></svg>`;
}

function layerHTML(L, idx) {
  const r = (x) => W - x; // CSS right offset for an x position (rtl-safe placement)
  switch (L.t) {
    case 'card': return `<div class="abs card ${L.style || ''}" style="top:${L.y}px">${L.text}</div>`;
    case 'pill': return `<div class="abs pill" style="right:${r(L.at_pt[0])}px;top:${L.at_pt[1]}px">${L.text}</div>`;
    case 'side': return `<div class="abs side" style="right:${r(L.at_pt[0])}px;top:${L.at_pt[1]}px">${L.text}</div>`;
    case 'arrow': return arrowSVG(L.frm[0], L.frm[1], L.to[0], L.to[1]);
    case 'tubelabel': {
      // label above the cap, arrow down onto the cap of THAT tube; stagger heights so labels never overlap
      const [tx, ty] = L.tube; const lift = [170, 300, 170][idx % 3];
      return `<div class="abs tl" style="right:${r(tx)}px;top:${ty - lift}px;border-color:${L.color}">${L.text}</div>`
        + arrowSVG(tx + 1, ty - lift + 6, tx, ty - 8, L.color);
    }
    case 'label': {
      const [tx, ty] = L.to;
      if (L.side === 'left') return arrowSVG(tx - 210, ty, tx - 18, ty, L.color)
        + `<div class="abs lbl" style="right:${W - (tx - 215)}px;top:${ty}px;border-color:${L.color};color:${L.color}">${L.text}</div>`;
      return arrowSVG(tx + 210, ty, tx + 18, ty, L.color)
        + `<div class="abs lbl" style="left:${tx + 215}px;top:${ty}px;border-color:${L.color};color:${L.color}">${L.text}</div>`;
    }
    case 'glass': return `<div class="abs glass" style="left:${L.box[0]}px;top:${L.box[1]}px;width:${L.box[2]}px;height:${L.box[3]}px"></div>`
      + (L.title ? `<div class="abs gtitle" style="left:${L.box[0]}px;width:${L.box[2]}px;top:${L.box[1] + 26}px;font-size:${L.fs || 54}px">${L.title}</div>` : '');
    case 'gitem': return `<div class="abs gitem" style="left:${L.box[0] + 18}px;width:${L.box[2] - 36}px;top:${L.y}px;font-size:${L.fs || 44}px;${L.color ? 'border-right-color:' + L.color : ''}"><span class="ic">${L.icon || ''}</span><span>${L.text}</span></div>`;
    case 'myth': return `<div class="abs myth" style="top:${L.y}px">${L.text}</div>`;
    case 'fact': return `<div class="abs fact" style="top:${L.y}px">${L.text}</div>`;
    case 'brand': return `<div class="abs brand" style="top:${L.y}px">${L.text}</div>`;
  }
  throw new Error('unknown layer ' + L.t);
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  for (const shot of spec) {
    const tubeIdx = { n: 0 };
    for (let j = 0; j < shot.layers.length; j++) {
      const L = shot.layers[j];
      const i = L.t === 'tubelabel' ? tubeIdx.n++ : 0;
      const html = `<html><head><meta charset="utf-8"><style>${css}</style></head><body>${shot.dim && j === 0 ? '<div class="abs dim"></div>' : ''}${layerHTML(L, i)}</body></html>`;
      await page.setContent(html);
      await page.evaluate(() => document.fonts.ready);
      const name = `ov_${String(shot.id).padStart(2, '0')}_${String(j).padStart(2, '0')}_${(L.at || 0).toFixed(2)}.png`;
      await page.screenshot({ path: path.join(outDir, name), omitBackground: true });
    }
  }
  await browser.close();
})();
