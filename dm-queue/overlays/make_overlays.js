// Renders transparent 720x1280 PNG overlays (mythic gold style) for each scene.
const { chromium } = require('playwright');
const path = require('path');

const S = {
  '01': { hook: 'مين لمين؟', sub: '8 مرضى سكر · 8 أدوية' },
  '02': { title: 'Metformin', ind: 'eGFR < 30', se: ['❌ CONTRAINDICATED', '⚠ Lactic acidosis'], danger: true },
  '03': { hook: 'كل دواء… لصاحبه' },
  '04': { title: 'Lifestyle', alt: 'Diet · Exercise', ind: 'Prediabetes', se: ['✔ −7% body weight', '✔ 150 min/week activity', 'T2DM at diagnosis → Lifestyle + Metformin'] },
  '05': { title: 'Metformin', alt: 'Biguanide · 1st line', ind: 'Newly diagnosed T2DM', se: ['⚠ GI upset', '⚠ ↓ Vitamin B12', '⛔ Stop if eGFR < 30'] },
  '06': { title: 'Empagliflozin', alt: 'SGLT2 inhibitor', ind: 'DM + Heart failure / CKD', se: ['✔ Heart & kidney protection', '⚠ Genital infections', '⚠ Euglycemic DKA'] },
  '07': { title: 'Semaglutide', alt: 'GLP-1 receptor agonist', ind: 'Obesity · ASCVD', se: ['✔ ↓ Weight · CV protection', '⚠ Nausea · Pancreatitis', '⛔ MTC / MEN2 history'] },
  '08': { title: 'Sitagliptin', alt: 'DPP-4 inhibitor', ind: 'Elderly · Hypoglycemia risk', se: ['✔ No hypoglycemia · weight neutral', '⚠ Modest potency'] },
  '09': { title: 'Gliclazide', alt: 'Sulfonylurea', ind: 'Low cost · Potent', se: ['⚠ Hypoglycemia', '⚠ Weight gain'] },
  '10': { title: 'Pioglitazone', alt: 'Thiazolidinedione', ind: 'NAFLD / MASH · Insulin resistance', se: ['⛔ Heart failure', '⚠ Edema · Fractures'] },
  '11': { title: 'Insulin', alt: 'Basal · 0.1–0.2 U/kg', ind: 'Pregnancy · T1DM · HbA1c >10% · BG ≥300', se: ['✔ Start 10 U basal at night', '✔ ↑ 2 U every 3 days to FBG goal', '⚠ Hypoglycemia'] },
  '12': { title: 'How to Choose', alt: '5 factors', ind: 'Heart · Kidney · Weight · Hypo · Cost', se: ['✔ Heart → SGLT2i / GLP-1', '✔ Kidney → SGLT2i  ·  Weight → GLP-1', '⚠ Hypo risk → avoid SU', '✔ Low cost → Metformin + SU'] },
  '13': { title: 'Dual Therapy', alt: 'From the start', ind: 'HbA1c ≥ 1.5% above target', se: ['✔ Start 2 drugs together'] },
  '14': { title: 'Basal Insulin', alt: 'Add-on', ind: 'Still not at goal', se: ['✔ Add basal insulin + continue orals'] },
  '15': { title: 'Tirzepatide', alt: 'Dual GIP / GLP-1', ind: 'Obesity · T2DM', se: ['✔ Strongest ↓ weight & HbA1c', '⚠ GI side effects'] },
  '16': { hook: 'انت القائد', sub: 'قلّل طبقك · حرّك جسمك · 150 دقيقة/أسبوع' },
  '17': { hook: 'الدواء الصح', sub: 'للمريض الصح', end: true },
};

const css = `
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&family=Cinzel+Decorative:wght@900&family=Reem+Kufi:wght@700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:720px;height:1280px;background:transparent;overflow:hidden}
.gold{background:linear-gradient(180deg,#fff6c9 0%,#f5d36b 35%,#c8962b 60%,#fbe7a1 80%,#a8741c 100%);
 -webkit-background-clip:text;background-clip:text;color:transparent;
 filter:drop-shadow(0 0 10px rgba(255,190,60,.75)) drop-shadow(0 3px 2px rgba(0,0,0,.95))}
.top{position:absolute;top:120px;left:0;right:0;text-align:center}
.title{font-family:'Cinzel',serif;font-weight:900;font-size:68px;letter-spacing:2px;line-height:1.05}
.alt{font-family:'Cinzel',serif;font-weight:700;font-size:28px;color:#f3e3b0;margin-top:8px;text-shadow:0 2px 6px #000,0 0 12px rgba(0,0,0,.8)}
.line{width:420px;height:3px;margin:16px auto;background:linear-gradient(90deg,transparent,#f5d36b,transparent);box-shadow:0 0 12px #f5d36b}
.ind{display:inline-block;font-family:'Cinzel',serif;font-weight:700;font-size:30px;color:#fff;padding:10px 26px;
 border:2px solid #d9aa45;border-radius:6px;background:rgba(10,8,4,.55);box-shadow:0 0 18px rgba(245,211,107,.45);text-shadow:0 2px 4px #000}
.bottom{position:absolute;bottom:230px;left:0;right:0;display:flex;flex-direction:column;align-items:center;gap:12px}
.se{font-family:'Cinzel','Reem Kufi',serif;font-weight:700;font-size:28px;color:#ffe6d6;padding:10px 24px;border-radius:6px;
 background:linear-gradient(90deg,rgba(90,10,10,.0),rgba(90,10,10,.75) 15%,rgba(90,10,10,.75) 85%,rgba(90,10,10,0));
 border-top:1px solid rgba(255,120,90,.6);border-bottom:1px solid rgba(255,120,90,.6);text-shadow:0 2px 4px #000}
.se.ok{background:linear-gradient(90deg,rgba(10,60,30,0),rgba(10,60,30,.75) 15%,rgba(10,60,30,.75) 85%,rgba(10,60,30,0));border-color:rgba(120,255,170,.6);color:#e3ffe9}
.ar{font-family:'Reem Kufi',sans-serif;direction:rtl}
.hook{position:absolute;top:150px;left:0;right:0;text-align:center}
.hook .h{font-family:'Reem Kufi',sans-serif;font-weight:700;font-size:96px;direction:rtl}
.hook .s{font-family:'Reem Kufi',sans-serif;font-weight:700;font-size:40px;color:#f3e3b0;margin-top:14px;direction:rtl;text-shadow:0 2px 6px #000}
.danger .title{background:linear-gradient(180deg,#ffd0c0,#ff5a3c 45%,#a4120a 70%,#ff8a6a);-webkit-background-clip:text;background-clip:text;filter:drop-shadow(0 0 14px rgba(255,60,30,.9)) drop-shadow(0 3px 2px #000)}
.logo{position:absolute;bottom:70px;left:0;right:0;text-align:center}
.logo .n{font-family:'Cinzel Decorative',serif;font-weight:900;font-size:30px;letter-spacing:3px}
.logo .r{font-family:'Cinzel',serif;font-size:14px;letter-spacing:8px;color:#e9d9a8;margin-top:2px;text-shadow:0 1px 3px #000}
.logo.big{bottom:330px}.logo.big .n{font-size:56px}.logo.big .r{font-size:22px}
.cta{position:absolute;bottom:250px;left:0;right:0;text-align:center;font-family:'Reem Kufi',sans-serif;font-weight:700;font-size:34px;color:#fff;direction:rtl;text-shadow:0 2px 6px #000}
`;

function html(d) {
  const shade = (d.hook) ? `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(0,0,0,.0) 25%,rgba(0,0,0,.55) 100%),linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0) 30%,rgba(0,0,0,0) 55%,rgba(0,0,0,.6))"></div>` : '';
  const logo = d.end
    ? `<div class="logo big"><div class="n gold">Dr. Andro Malak</div><div class="r">MEDICAL · MYTHS · MEDICINE</div></div><div class="cta">تابعنا للحلقة الجاية ⚔️</div>`
    : `<div class="logo"><div class="n gold">Dr. Andro Malak</div></div>`;
  if (d.hook) return shade + `<div class="hook"><div class="h gold">${d.hook}</div>${d.sub ? `<div class="s">${d.sub}</div>` : ''}</div>${logo}`;
  const ses = (d.se || []).map(t => {
    const ok = t.startsWith('✔') || t.startsWith('Step');
    const ar = /[؀-ۿ]/.test(t);
    return `<div class="se ${ok ? 'ok' : ''} ${ar ? 'ar' : ''}">${t}</div>`;
  }).join('');
  return `<div class="top ${d.danger ? 'danger' : ''}"><div class="title gold">${d.title}</div>
   ${d.alt ? `<div class="alt">${d.alt}</div>` : ''}<div class="line"></div><div class="ind">${d.ind}</div></div>
   <div class="bottom">${ses}</div>${logo}`;
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 720, height: 1280 } });
  for (const [k, d] of Object.entries(S)) {
    await p.setContent(`<html><head><style>${css}</style></head><body>${html(d)}</body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, `${k}.png`), omitBackground: true });
  }
  await b.close();
  console.log('ok');
})();
