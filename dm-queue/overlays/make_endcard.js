// End card: screenshot-friendly summary + Dr.Andro Malak + follow call, 720x1280.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const bg = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '..', '17.png')).toString('base64');
const rows = [
  ['Prediabetes', 'Lifestyle: −7% wt · 150 min/wk', 'Start here'],
  ['New T2DM', 'Metformin + Lifestyle', 'GI · ↓B12 · ⛔ eGFR<30'],
  ['HF / CKD', 'SGLT2i (Empagliflozin)', 'Genital inf. · eu-DKA'],
  ['Obesity / ASCVD', 'GLP-1 RA · Tirzepatide', 'Nausea · ⛔ MTC'],
  ['Elderly · hypo risk', 'DPP-4i (Sitagliptin)', 'Weak potency'],
  ['Low cost', 'Sulfonylurea (Gliclazide)', 'Hypo · ↑weight'],
  ['NAFLD', 'Pioglitazone', '⛔ HF · edema'],
  ['Preg · T1DM · A1c>10%', 'Basal insulin 10 U ↑2/3d', 'Hypoglycemia'],
  ['A1c ≥1.5% above goal', 'Dual therapy', 'Then add insulin'],
  ['EVERY patient', 'Less food · less sugar · move', 'You are the leader'],
];

const html = `<html><head><style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=Cinzel+Decorative:wght@900&family=Reem+Kufi:wght@700&family=Inter:wght@600;700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{width:720px;height:1280px;overflow:hidden;background:#000 url(${bg}) center/cover;position:relative}
.dim{position:absolute;inset:0;background:rgba(6,4,2,.78);backdrop-filter:blur(3px)}
.gold{background:linear-gradient(180deg,#fff6c9,#f5d36b 35%,#c8962b 60%,#fbe7a1 80%,#a8741c);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 8px rgba(255,190,60,.6)) drop-shadow(0 2px 2px #000)}
.wrap{position:absolute;inset:0;padding:150px 34px 0;display:flex;flex-direction:column;align-items:center}
h1{font-family:'Cinzel',serif;font-weight:900;font-size:40px;letter-spacing:2px;text-align:center}
.sub{font-family:'Reem Kufi',sans-serif;font-size:24px;color:#f3e3b0;direction:rtl;margin:6px 0 14px}
table{width:100%;border-collapse:collapse;font-family:'Inter',sans-serif;font-size:17px;color:#fff;border:2px solid #c8962b;box-shadow:0 0 20px rgba(245,211,107,.35)}
th{font-family:'Cinzel',serif;font-size:16px;color:#1a1206;background:linear-gradient(180deg,#f8e08e,#c8962b);padding:8px 6px}
td{padding:8px 8px;border-top:1px solid rgba(200,150,43,.45);vertical-align:middle;line-height:1.25}
tr:nth-child(even) td{background:rgba(255,215,120,.06)}
td:first-child{color:#f5d36b;font-weight:700;width:30%}
td:nth-child(2){font-weight:700;width:40%}
td:last-child{color:#ffb9a8;font-size:15px}
.logo{margin-top:26px;text-align:center}
.logo .n{font-family:'Cinzel Decorative',serif;font-weight:900;font-size:50px;letter-spacing:2px}
.cta{font-family:'Reem Kufi',sans-serif;font-size:30px;color:#fff;direction:rtl;margin-top:6px;text-shadow:0 2px 6px #000}
</style></head><body><div class="dim"></div><div class="wrap">
<h1 class="gold">Diabetes · Who Gets What?</h1><div class="sub">📸 خد سكرين شوت</div>
<table><tr><th>Patient</th><th>Drug</th><th>Watch out</th></tr>
${rows.map(r => `<tr><td>${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td></tr>`).join('')}
</table>
<div class="logo"><div class="n gold">Dr.Andro Malak</div><div class="cta">تابعني عشان تعرف أكتر</div></div>
</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 720, height: 1280 } });
  await p.setContent(html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, '..', 'endcard-summary.png') });
  await b.close();
  console.log('ok');
})();
