# Notebook-still scenes for the CBC episode (exec'd by build_cbc.py; ZS and RED provided).
# Coordinates are in the 1080x1920 image; "at" times come from word timestamps of each voice clip.
scenes = [
    dict(vo="c06", shots=[dict(img="s-hb.png", **ZS, layers=[
        dict(t="card", text="الهيموجلوبين = شيّال الأكسجين", y=40, at=0.3, style="navy"),
        dict(t="arrow", frm=(300, 520), to=(560, 330), at=1.6),
        dict(t="pill", text="O₂ أكسجين", at_pt=(250, 560), raw=True, at=1.6),
        dict(t="arrow", frm=(420, 1250), to=(700, 1050), at=2.8),
        dict(t="pill", text="لكل جسمك", at_pt=(330, 1290), raw=True, at=2.8)])]),
    dict(vo="c07", shots=[dict(img="s-anemia.png", **ZS, layers=[
        dict(t="card", text="الهيموجلوبين الطبيعي", y=40, at=0.1, style="navy"),
        dict(t="pill", text="رجالة ١٣ – ١٧", at_pt=(300, 1460), raw=True, at=1.2),
        dict(t="pill", text="ستات ١٢ – ١٥", at_pt=(780, 1460), raw=True, at=3.3),
        dict(t="arrow", frm=(560, 1200), to=(350, 1290), at=5.2),
        dict(t="arrow", frm=(960, 520), to=(826, 760), at=6.1),
        dict(t="pill", text="أنيميا", at_pt=(930, 470), raw=True, at=6.1),
        dict(t="card", text="تعب – دوخة – شحوب", y=1660, at=6.6, style="yellow")])]),
    dict(vo="c08", shots=[dict(img="s-mcv.png", **ZS, layers=[
        dict(t="card", text="MCV = حجم الكرة الحمرا", y=40, at=1.1, style="navy"),
        dict(t="pill", text="صغيرة = نقص حديد", at_pt=(336, 1130), raw=True, at=3.0),
        dict(t="pill", text="كبيرة = B12 أو فوليك", at_pt=(720, 1260), raw=True, at=5.2)])]),
    dict(vo="c09", shots=[dict(img="s-wbc.png", **ZS, layers=[
        dict(t="card", text="الكرات البيضا = الجيش 🛡️", y=40, at=0.2, style="navy"),
        dict(t="card", text="الطبيعي ٤ – ١١ ألف", y=1660, at=1.5, style="yellow"),
        dict(t="pill", text="⬆ زادت: التهاب أو عدوى", at_pt=(540, 250), raw=True, at=3.7),
        dict(t="pill", text="⬇ قلت: المناعة بتضعف", at_pt=(540, 375), raw=True, at=6.1)])]),
    dict(vo="c10", shots=[dict(img="s-plt.png", **ZS, layers=[
        dict(t="card", text="الصفايح بتقفل الجرح", y=40, at=0.2, style="navy"),
        dict(t="arrow", frm=(930, 1100), to=(600, 870), at=0.9),
        dict(t="pill", text="سدادة صفايح", at_pt=(880, 1160), raw=True, at=0.9),
        dict(t="card", text="الطبيعي ١٥٠ – ٤٥٠ ألف", y=1620, at=2.5, style="yellow")])]),
    dict(vo="c11", shots=[dict(img="s-myth.png", **ZS, layers=[
        dict(t="myth", text="❌ خرافة: لازم تكون صايم", y=30, at=0.0),
        dict(t="fact", text="✅ حقيقة: مش محتاجة صيام\nإلا لو معاها سكر أو دهون", y=1580, at=2.8)])]),
    dict(vo="c12", shots=[dict(img="s-report.png", **ZS, layers=[
        dict(t="card", text="الأرقام بتختلف من معمل للتاني", y=40, at=0.3, style="navy"),
        dict(t="arrow", frm=(620, 1580), to=(925, 1240), at=3.7),
        dict(t="pill", text="المدى الطبيعي", at_pt=(560, 1620), raw=True, at=3.7),
        dict(t="card", text="واعرضها على دكتورك 🩺", y=1700, at=5.3, style="yellow")])]),
    dict(vo="c13", outro=True, shots=[dict(img="sandy-a.png", z=(1.0, 1.06), c=((540, 960),) * 2, layers=[
        dict(t="card", text="الجاي: تحليل السكر 🩸", y=60, at=0.1, style="yellow"),
        dict(t="card", text="تابعني عشان تستفيد\nوتعرف أكتر عن الطب", y=1380, at=1.6, style="navy"),
        dict(t="brand", text="Dr. Andro Malak", y=1680, at=2.0)])]),
]
