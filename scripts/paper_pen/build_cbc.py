#!/usr/bin/env python3
"""Lab-tests ep01: CBC (صورة الدم). Sandy video scenes (PixVerse) with a glass board overlay
+ notebook stills (Canva) with arrows/pills. Reuses the build pipeline of build_lab_tests.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_lab_tests as B

B.A = os.path.join(B.ROOT, "assets", "cbc")
B.BUILD = os.path.join(B.A, "build")
os.makedirs(B.BUILD, exist_ok=True)
B.OUTNAME = "lab-tests-01-cbc.mp4"
RED, PURPLE = "#c0392b", "#6b3fa0"
Z = dict(z=(1.0, 1.0), c=((540, 960),) * 2)       # video: full frame, no zoom
ZS = dict(z=(1.0, 1.04), c=((540, 960),) * 2)     # still: gentle push-in, image fully visible


def board(box, title, items, y0, step, fs=42, tfs=54):
    """glass board + items that pop in on the matching word: items=[(text, icon, at, color)]"""
    L = [dict(t="glass", box=box, title=title, fs=tfs, at=0.0)]
    for i, (text, icon, at, *col) in enumerate(items):
        L.append(dict(t="gitem", box=box, y=y0 + i * step, text=text, icon=icon, at=at, fs=fs,
                      color=col[0] if col else None))
    return L


scenes = [
    # 1 hook — Sandy waves next to the glass board
    dict(vo="c01", shots=[dict(vid="v1.mp4", **Z, layers=board(
        [40, 220, 440, 560], "صورة الدم<br>CBC", [
            ("أشهر تحليل", "🩸", 0.3),
            ("في مصر", "🇪🇬", 0.8),
            ("بتفهم الورقة؟", "📄", 3.6)], 440, 105, fs=40, tfs=60))]),
    # 2 what it counts — notebook: 3 cell types
    dict(vo="c02", shots=[dict(img="s-cells.png", **ZS, layers=[
        dict(t="card", text="صورة الدم بتعد الخلايا", y=70, at=0.1, style="navy"),
        dict(t="pill", text="كرات حمرا", at_pt=(290, 1720), raw=True, at=2.0),
        dict(t="pill", text="كرات بيضا", at_pt=(580, 1720), raw=True, at=3.4),
        dict(t="pill", text="صفايح", at_pt=(860, 1720), raw=True, at=4.6)])]),
    # 3 why — Sandy explains, each reason appears on the glass board on its word
    dict(vo="c03", shots=[dict(vid="v2.mp4", **Z, layers=board(
        [40, 150, 580, 1060], "بنعملها ليه؟", [
            ("تعب ودوخة", "🪫", 1.66),
            ("سخونية مش بتنزل", "🌡️", 3.16),
            ("نزيف وكدمات", "🩸", 4.84),
            ("قبل أي عملية", "🏥", 7.32),
            ("في الحمل", "🤰", 8.86),
            ("الكشف الدوري", "🩺", 9.72)], 300, 140))]),
    # 4 blood draw
    dict(vo="c04", shots=[dict(vid="v3.mp4", **Z, layers=board(
        [20, 60, 420, 560], "سحب العينة", [
            ("الرباط", "🎗️", 1.38),
            ("السرنجة", "💉", 3.3),
            ("أنبوبة بنفسجي", "🟣", 5.84, PURPLE),
            ("بتمنع التجلط", "✅", 7.4)], 170, 105, fs=40, tfs=50))]),
    # 5 lab
    dict(vo="c05", shots=[dict(vid="v4.mp4", **Z, layers=board(
        [20, 1320, 640, 560], "في المعمل", [
            ("Hematology Analyzer", "🖥️", 1.9),
            ("آلاف الخلايا في الثانية", "⚡", 3.9),
            ("كهربا + ليزر", "🔦", 5.3),
            ("شريحة تحت الميكروسكوب", "🔬", 8.5)], 1450, 102, fs=36, tfs=48))]),
]
# notebook stills (filled in once the Canva images are ready)
STILLS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cbc_stills.py")
if os.path.exists(STILLS):
    ns = {"ZS": ZS, "RED": RED}
    exec(open(STILLS).read(), ns)
    scenes += ns["scenes"]

B.scenes = scenes
if __name__ == "__main__":
    B.build()
