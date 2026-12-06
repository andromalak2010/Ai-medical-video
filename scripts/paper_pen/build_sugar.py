#!/usr/bin/env python3
"""Lab-tests ep02: sugar (عشوائي / صايم / تراكمي). 2 Sandy video scenes (PixVerse off-peak) with glass
boards + notebook stills (Canva). Reuses build_lab_tests.py and the board() helper pattern of build_cbc.py.
Overlay times come from Cartesia STT word timestamps of each vo/sXX.wav."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_lab_tests as B

B.A = os.path.join(B.ROOT, "assets", "sugar")
B.BUILD = os.path.join(B.A, "build")
os.makedirs(B.BUILD, exist_ok=True)
B.OUTNAME = "lab-tests-02-sugar.mp4"
GREEN, YELLOW, RED = "#2e9d4f", "#e0b400", "#c0392b"
Z = dict(z=(1.0, 1.0), c=((540, 960),) * 2)       # video: full frame
ZS = dict(z=(1.0, 1.04), c=((540, 960),) * 2)     # still: gentle push-in, fully visible


def board(box, title, items, y0, step, fs=42, tfs=54):
    L = [dict(t="glass", box=box, title=title, fs=tfs, at=0.0)]
    for i, (text, icon, at, *col) in enumerate(items):
        L.append(dict(t="gitem", box=box, y=y0 + i * step, text=text, icon=icon, at=at, fs=fs,
                      color=col[0] if col else None))
    return L


GAUGE_BOX = [60, 1290, 960, 470]
scenes = [
    # 1 hook (video)
    dict(vo="s01", shots=[dict(vid="v1.mp4", **Z, layers=board(
        [40, 150, 580, 720], "تحليل السكر 🩸", [
            ("عشوائي", "🎲", 2.4),
            ("صايم", "⏰", 3.6),
            ("تراكمي", "📅", 4.6)], 330, 150))]),
    # 2 random (still)
    dict(vo="s02", shots=[dict(img="s-random.png", **ZS, layers=[
        dict(t="card", text="السكر العشوائي 🎲", y=40, at=0.0, style="navy"),
        dict(t="pill", text="أي وقت – من غير صيام", at_pt=(540, 200), raw=True, at=1.0),
        dict(t="pill", text="نقطة دم من صباعك", at_pt=(540, 300), raw=True, at=2.3),
        dict(t="pill", text="البيت – الصيدلية – الدكتور", at_pt=(540, 1500), raw=True, at=4.8),
        dict(t="card", text="٢٠٠ أو أكتر؟ لازم تكشف ⚠️", y=1640, at=7.5, style="yellow")])]),
    # 3 fasting (still)
    dict(vo="s03", shots=[dict(img="s-fasting.png", **ZS, layers=[
        dict(t="card", text="السكر الصايم ⏰", y=40, at=0.0, style="navy"),
        dict(t="pill", text="صيام ٨ ساعات", at_pt=(540, 200), raw=True, at=1.0),
        dict(t="card", text="المية مسموحة 💧", y=1640, at=2.5, style="yellow")])]),
    # 4 fasting ranges (still, gauge)
    dict(vo="s04", shots=[dict(img="s-gauge.png", **ZS, layers=[
        dict(t="card", text="أرقام السكر الصايم", y=40, at=0.0, style="navy")] + board(
        GAUGE_BOX, None, [
            ("أقل من ١٠٠ = طبيعي", "🟢", 0.2, GREEN),
            ("١٠٠ – ١٢٥ = ما قبل السكر", "🟡", 1.4, YELLOW),
            ("١٢٦+ (مرتين) = سكر", "🔴", 5.1, RED)], 1320, 145, fs=44))]),
    # 5 HbA1c (still)
    dict(vo="s05", shots=[dict(img="s-hba1c.png", **ZS, layers=[
        dict(t="card", text="التراكمي HbA1c 📅", y=40, at=0.0, style="navy"),
        dict(t="pill", text="متوسط آخر ٣ شهور", at_pt=(540, 200), raw=True, at=1.6),
        dict(t="card", text="السكر بيلزق في الكرة الحمرا", y=1640, at=3.7, style="yellow")])]),
    # 6 HbA1c ranges (same gauge)
    dict(vo="s06", shots=[dict(img="s-gauge.png", **ZS, layers=[
        dict(t="card", text="أرقام التراكمي HbA1c", y=40, at=0.0, style="navy")] + board(
        GAUGE_BOX, None, [
            ("أقل من ٥.٧٪ = طبيعي", "🟢", 0.2, GREEN),
            ("٥.٧ – ٦.٤٪ = ما قبل السكر", "🟡", 3.0, YELLOW),
            ("٦.٥٪+ = سكر", "🔴", 5.5, RED)], 1320, 145, fs=44))]),
    # 7 lab (video)
    dict(vo="s07", shots=[dict(vid="v2.mp4", **Z, layers=board(
        [560, 40, 500, 420], "في المعمل", [
            ("الصايم والتراكمي", "🧪", 0.3),
            ("الأنبوبة بتدخل الجهاز", "🖥️", 2.1),
            ("النتيجة في دقايق", "⏱️", 3.8)], 150, 92, fs=30, tfs=44))]),
    # 8 myth (still)
    dict(vo="s08", shots=[dict(img="s-myth.png", **ZS, layers=[
        dict(t="myth", text="❌ خرافة: التراكمي محتاج صيام", y=30, at=0.0),
        dict(t="fact", text="✅ حقيقة: التراكمي\nينفع في أي وقت", y=1580, at=2.5)])]),
    # 9 outro
    dict(vo="s09", outro=True, shots=[dict(img="sandy-a.png", z=(1.0, 1.06), c=((540, 960),) * 2, layers=[
        dict(t="card", text="الجاي: وظايف الكلى 🫘", y=60, at=0.1, style="yellow"),
        dict(t="card", text="تابعني عشان تستفيد\nوتعرف أكتر عن الطب", y=1380, at=1.4, style="navy"),
        dict(t="brand", text="Dr. Andro Malak", y=1680, at=1.8)])]),
]
B.scenes = scenes
if __name__ == "__main__":
    B.build()
