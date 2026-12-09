#!/usr/bin/env python3
"""Lab-tests ep06: lipid profile. 3 Sandy videos + notebook stills."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_lab_tests as B

B.A = os.path.join(B.ROOT, "assets", "lipids")
B.BUILD = os.path.join(B.A, "build")
os.makedirs(B.BUILD, exist_ok=True)
B.OUTNAME = "lab-tests-06-lipids.mp4"
GREEN, YELLOW, RED = "#2e9d4f", "#e0b400", "#c0392b"
Z = dict(z=(1.0, 1.0), c=((540, 960),) * 2)
ZS = dict(z=(1.0, 1.04), c=((540, 960),) * 2)


def board(box, title, items, y0, step, fs=42, tfs=54):
    L = [dict(t="glass", box=box, title=title, fs=tfs, at=0.0)]
    for i, (text, icon, at, *col) in enumerate(items):
        L.append(dict(t="gitem", box=box, y=y0 + i * step, text=text, icon=icon, at=at, fs=fs,
                      color=col[0] if col else None))
    return L


BOX = [40, 150, 580, 720]
GAUGE_BOX = [60, 1180, 960, 620]
scenes = [
    dict(vo="s01", shots=[dict(vid="v1pp.mp4", **Z, layers=board(BOX, "مين يعمله؟", [
        ("رفيع؟ برضه ⚠️", "🧍", 0.5), ("من سن ٢٠", "🎂", 6.0), ("سكر، ضغط، تدخين", "🚬", 8.5),
        ("جلطات في العيلة", "👨‍👩‍👧", 11.0)], 330, 130, fs=38))]),
    dict(vo="s02", shots=[dict(vid="v2pp.mp4", **Z, layers=board(BOX, "تحليل الدهون 🧈", [
        ("الكلي", "🧪", 2.6), ("LDL الوحش", "🔴", 4.2, RED), ("HDL الحلو", "🟢", 6.4, GREEN),
        ("الدهون الثلاثية", "🧈", 8.6)], 330, 130))]),
    dict(vo="s03", shots=[dict(vid="v3pp.mp4", **Z, layers=board(BOX, "تاريخ التحليل 📜", [
        ("١٧٦٩", "📅", 0.4), ("فرنسا 🇫🇷", "👨‍🔬", 1.6), ("حصوة المرارة", "🪨", 3.6),
        ("الصفرا الجامدة", "📖", 7.0)], 330, 130))]),
    dict(vo="s04", shots=[dict(img="s-ldl.png", **ZS, layers=[
        dict(t="card", text="LDL = الوحش 🔴", y=40, at=0.0, style="navy"),
        dict(t="card", text="بيضيّق الشريان ⚠️", y=1700, at=2.0, style="yellow")])]),
    dict(vo="s05", shots=[dict(img="s-hdl.png", **ZS, layers=[
        dict(t="card", text="HDL = الحلو 🟢", y=40, at=0.0, style="navy"),
        dict(t="card", text="بيرجّعه للكبد", y=1700, at=2.4, style="yellow")])]),
    dict(vo="s06", shots=[dict(img="s-gauge.png", **ZS, layers=[
        dict(t="card", text="الأرقام الطبيعية 📊", y=40, at=0.0, style="navy")] + board(
        GAUGE_BOX, None, [
            ("الكلي أقل من ٢٠٠", "🧪", 0.3),
            ("LDL أقل من ١٠٠", "🔴", 1.9, RED),
            ("HDL فوق ٤٠ رجالة / ٥٠ ستات", "🟢", 3.4, GREEN),
            ("الثلاثية أقل من ١٥٠", "🧈", 6.6)], 1220, 140, fs=42))]),
    dict(vo="s07", shots=[dict(img="s-prep.png", **ZS, layers=[
        dict(t="card", text="قبل التحليل 📋", y=40, at=0.0, style="navy"),
        dict(t="card", text="غالبًا مش محتاج صيام", y=1250, at=1.2, style="yellow"),
        dict(t="pill", text="⏰ لو الدكتور طلب: ٩–١٢ ساعة", at_pt=(540, 1460), raw=True, at=4.5),
        dict(t="pill", text="✅ المية مسموحة", at_pt=(300, 1580), raw=True, at=8.3),
        dict(t="pill", text="❌ أكل دسم بالليل", at_pt=(780, 1580), raw=True, at=9.6)])]),
    dict(vo="s08", shots=[dict(img="s-myth.png", **ZS, layers=[
        dict(t="myth", text="❌ خرافة: الكوليسترول نزل\n= أوقف الدوا", y=30, at=0.0),
        dict(t="fact", text="✅ حقيقة: الدوا هو اللي منزّله\nما توقفوش غير بكلام الدكتور", y=1560, at=3.0)])]),
    dict(vo="s09", outro=True, shots=[dict(img="sandy-a.png", z=(1.0, 1.06), c=((540, 960),) * 2, layers=[
        dict(t="card", text="الجاي: وظايف الكبد 🧪", y=60, at=0.1, style="yellow"),
        dict(t="card", text="تابعني عشان تستفيد\nوتعرف أكتر عن الطب", y=1380, at=1.2, style="navy"),
        dict(t="brand", text="Dr. Andro Malak", y=1680, at=1.6)])]),
]
B.scenes = scenes
if __name__ == "__main__":
    B.build()
