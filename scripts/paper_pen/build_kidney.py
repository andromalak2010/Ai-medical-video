#!/usr/bin/env python3
"""Lab-tests ep03: kidney function (blood only). 3 Sandy videos + notebook stills.
Overlay times from Cartesia STT word timestamps of vo/sXX.wav."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_lab_tests as B

B.A = os.path.join(B.ROOT, "assets", "kidney")
B.BUILD = os.path.join(B.A, "build")
os.makedirs(B.BUILD, exist_ok=True)
B.OUTNAME = "lab-tests-03-kidney.mp4"
GREEN, YELLOW, RED = "#2e9d4f", "#e0b400", "#c0392b"
Z = dict(z=(1.0, 1.0), c=((540, 960),) * 2)
ZS = dict(z=(1.0, 1.04), c=((540, 960),) * 2)


def board(box, title, items, y0, step, fs=42, tfs=54):
    L = [dict(t="glass", box=box, title=title, fs=tfs, at=0.0)]
    for i, (text, icon, at, *col) in enumerate(items):
        L.append(dict(t="gitem", box=box, y=y0 + i * step, text=text, icon=icon, at=at, fs=fs,
                      color=col[0] if col else None))
    return L


GAUGE_BOX = [60, 1290, 960, 470]
BOX = [40, 150, 580, 720]
scenes = [
    dict(vo="s01", shots=[dict(vid="v1.mp4", **Z, layers=board(BOX, "مين يعمله؟", [
        ("السكر", "🩸", 0.6), ("الضغط", "💓", 1.4), ("أدوية كتير", "💊", 2.3)], 330, 150))]),
    dict(vo="s02", shots=[dict(vid="v2pp.mp4", **Z, layers=board(BOX, "وظايف الكلى 🫘", [
        ("كرياتينين", "🧪", 6.3), ("يوريا", "🧪", 7.4), ("eGFR", "⚡", 8.2)], 330, 150) + [
        dict(t="card", text="سرعة فلترة الكلى", y=1640, at=10.6, style="yellow")])]),
    dict(vo="s03", shots=[dict(vid="v3pp.mp4", **Z, layers=board(BOX, "تاريخ التحليل 📜", [
        ("١٨٨٦", "📅", 0.4), ("ماكس ياف 🇩🇪", "👨‍🔬", 3.2), ("لسه بيتستخدم", "🧪", 6.8)], 330, 150))]),
    dict(vo="s04", shots=[dict(img="s-filter.png", **ZS, layers=[
        dict(t="card", text="فلتر الجسم 🫘", y=40, at=0.0, style="navy")])]),
    dict(vo="s05", shots=[dict(img="s-creat.png", **ZS, layers=[
        dict(t="card", text="الكرياتينين = فضلات العضلات", y=40, at=0.0, style="navy"),
        dict(t="pill", text="رجالة ٠.٧ – ١.٣", at_pt=(540, 1520), raw=True, at=3.3),
        dict(t="pill", text="ستات ٠.٦ – ١.١", at_pt=(540, 1640), raw=True, at=7.0),
        dict(t="card", text="عالي؟ الكلى مش بتنضف كويس ⚠️", y=1740, at=10.4, style="yellow")])]),
    dict(vo="s06", shots=[dict(img="s-prep.png", **ZS, layers=[
        dict(t="card", text="قبل التحليل 📋", y=30, at=0.0, style="navy"),
        dict(t="pill", text="❌ جيم تقيل", at_pt=(300, 560), raw=True, at=1.2),
        dict(t="pill", text="❌ لحمة كتير", at_pt=(780, 560), raw=True, at=2.8),
        dict(t="pill", text="✅ مية عادي", at_pt=(300, 1400), raw=True, at=4.6),
        dict(t="pill", text="💊 قول للدكتور", at_pt=(780, 1400), raw=True, at=6.3),
        dict(t="card", text="مش محتاج صيام", y=1740, at=8.5, style="yellow")])]),
    dict(vo="s07", shots=[dict(img="s-urea.png", **ZS, layers=[
        dict(t="card", text="اليوريا = فضلات البروتين 🍖", y=40, at=0.0, style="navy"),
        dict(t="card", text="قلة المية بتعلّيها 💧", y=1740, at=3.5, style="yellow")])]),
    dict(vo="s08", shots=[dict(img="s-gauge.png", **ZS, layers=[
        dict(t="card", text="eGFR = سرعة الفلترة", y=40, at=0.0, style="navy")] + board(
        GAUGE_BOX, None, [
            ("٩٠+ = ممتاز", "🟢", 2.0, GREEN),
            ("٦٠ – ٨٩ = تابع", "🟡", 3.1, YELLOW),
            ("أقل من ٦٠ لـ٣ شهور = مزمن", "🔴", 3.9, RED)], 1320, 145, fs=44))]),
    dict(vo="s09", shots=[dict(img="s-prep.png", **ZS, layers=[
        dict(t="myth", text="❌ خرافة: كرياتينين عالي شوية\n= فشل كلوي", y=30, at=0.0),
        dict(t="fact", text="✅ حقيقة: مية قليلة أو جيم أو بروتين\nعيد التحليل واسأل الدكتور", y=1560, at=3.8)])]),
    dict(vo="s10", outro=True, shots=[dict(img="sandy-a.png", z=(1.0, 1.06), c=((540, 960),) * 2, layers=[
        dict(t="card", text="الجاي: تحليل البول الكامل 🧪", y=60, at=0.1, style="yellow"),
        dict(t="card", text="تابعني عشان تستفيد\nوتعرف أكتر عن الطب", y=1380, at=1.4, style="navy"),
        dict(t="brand", text="Dr. Andro Malak", y=1680, at=1.8)])]),
]
B.scenes = scenes
if __name__ == "__main__":
    B.build()
