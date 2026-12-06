#!/usr/bin/env python3
"""Build the 'What are lab tests?' paper-and-pen short (9:16).

Pipeline: still images + Sandy voice clips -> per-shot clips with slow zoom (ffmpeg)
-> transparent Arabic overlays rendered with Playwright (render_overlays.js) -> final MP4.
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = os.path.join(ROOT, "assets", "lab-tests")
OUT = os.path.join(ROOT, "videos")
BUILD = os.path.join(A, "build")
os.makedirs(BUILD, exist_ok=True)
W, H, FPS = 1080, 1920, 30
TEMPO = 1.0           # no time-stretch: atempo made Sandy sound hoarse
PAD = 0.3            # breath between scenes
OUTNAME = "lab-tests-00-what-are-lab-tests.mp4"
S = 1080 / 1125       # display->1080 scale for coordinates measured on 1125x2000 previews


def dur(f):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())


def P(x, y):  # point measured on 1125x2000 preview -> 1080x1920 frame
    return (x * S, y * S)


# ---------------------------------------------------------------------------
# Shots: image, zoom start/end (zoom, centre), length share, overlay layers.
# Layers: card(text, y, style) / arrow(target point in 1080 frame coords) / label(text, at point)
# ---------------------------------------------------------------------------
scenes = [
    dict(vo="v01", shots=[dict(img="s01.png", z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
        dict(t="card", text="نقطة دم واحدة = حكاية كاملة 🩸", y=250, at=0.4),
    ])]),
    dict(vo="v02", shots=[dict(img="s02.png", z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
        dict(t="card", text="يعني إيه تحليل؟", y=200, at=0.0, style="navy"),
        dict(t="pill", text="دم", at_pt=P(370, 1030), at=2.2),
        dict(t="pill", text="بول", at_pt=P(560, 1030), at=2.7),
        dict(t="pill", text="مسحة", at_pt=P(760, 1030), at=3.2),
        dict(t="card", text="عينة ← قياس ← نتيجة", y=1500, at=4.2, style="yellow"),
    ])]),
    dict(vo="v03", shots=[dict(img="s03.png", z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
        dict(t="card", text="بنعمله ليه؟", y=150, at=0.0, style="navy"),
        dict(t="side", text="تشخيص", at_pt=P(560, 420), at=1.3),
        dict(t="side", text="كشف مبكر", at_pt=P(560, 760), at=2.8),
        dict(t="side", text="متابعة العلاج", at_pt=P(560, 1110), at=4.4),
    ])]),
    dict(vo="v04", shots=[dict(img="s04.png", z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
        dict(t="card", text="أقسام المعمل", y=150, at=0.0, style="navy"),
        dict(t="pill", text="الدم", at_pt=(304, 735), at=1.2, raw=True),
        dict(t="pill", text="الكيميا", at_pt=(566, 545), at=1.8, raw=True),
        dict(t="pill", text="الهرمونات", at_pt=(866, 755), at=2.5, raw=True),
        dict(t="pill", text="المزارع", at_pt=(285, 1075), at=3.2, raw=True),
        dict(t="pill", text="المناعة والفيروسات", at_pt=(800, 1095), at=4.0, raw=True),
    ])]),
    # Lab walkthrough: several framed shots on the same drawing, each arrow on the exact object.
    dict(vo="v05", shots=[
        dict(img="s05-lab.png", share=0.17, z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
            dict(t="card", text="١- السحب", y=1640, at=0.0, style="navy"),
            dict(t="arrow", to=P(555, 400), frm=(900, 330), at=0.6),   # tourniquet strap
            dict(t="pill", text="الرباط", at_pt=(900, 290), at=0.6, raw=True),
        ]),
        dict(img="s05-lab.png", share=0.33, z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
            dict(t="card", text="٢- ألوان الأنابيب", y=1640, at=0.0, style="navy"),
            dict(t="tubelabel", text="صورة الدم", tube=P(820, 560), color="#6b3fa0", at=0.8),
            dict(t="tubelabel", text="كيميا", tube=P(935, 560), color="#c0392b", at=2.2),
            dict(t="tubelabel", text="سيولة", tube=P(1052, 560), color="#2e86c1", at=3.6),
        ]),
        dict(img="s05-lab.png", share=0.22, z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
            dict(t="card", text="٣- السنترفيوج", y=1640, at=0.0, style="navy"),
            dict(t="arrow", to=P(280, 1180), frm=(250, 560), at=0.4),   # centrifuge rotor
            dict(t="label", text="خلايا ⬇", to=P(625, 1370), at=1.6, color="#c0392b", side="left"),
            dict(t="label", text="بلازما ⬆", to=P(625, 1240), at=2.4, color="#b7950b", side="left"),
        ]),
        dict(img="s05-lab.png", share=0.28, z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
            dict(t="card", text="٤- الفحص", y=1640, at=0.0, style="navy"),
            dict(t="arrow", to=P(940, 1300), frm=(300, 900), at=0.4),   # microscope stage
        ]),
    ]),
    dict(vo="v06", shots=[dict(img="s06.png", z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
        dict(t="side", text="ثواني ⚡", at_pt=P(560, 470), at=0.3),
        dict(t="side", text="٢-٣ أيام ⏳", at_pt=P(560, 1250), at=3.0),
    ])]),
    dict(vo="v07", shots=[dict(img="s07.png", z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
        dict(t="card", text="إزاي التحاليل اتطورت؟", y=140, at=0.0, style="navy"),
        dict(t="side", text="زمان: البول 🐜", at_pt=P(330, 330), at=0.4, left=True),
        dict(t="side", text="القرن ١٧: الميكروسكوب", at_pt=P(330, 800), at=5.5, left=True),
        dict(t="side", text="١٨٩٥: أول معمل مستشفى", at_pt=P(330, 1200), at=7.8, left=True),
    ])]),
    dict(vo="v08", shots=[dict(img="s01.png", z=(1.0, 1.05), c=((540, 960),) * 2, layers=[
        dict(t="card", text="كرة الدم الحمرا ≈ ١٢٠ يوم", y=150, at=0.4, style="navy"),
        dict(t="arrow", to=P(700, 1090), frm=(250, 520), at=0.6),
        dict(t="card", text="التراكمي = متوسط ٣ شهور", y=1520, at=3.2, style="yellow"),
    ])]),
    dict(vo="v09", shots=[dict(img="s03.png", z=(1.0, 1.0), c=((540, 960),) * 2, dim=True, layers=[
        dict(t="myth", text="❌ خرافة: لازم صيام قبل أي تحليل", y=560, at=0.2),
        dict(t="fact", text="✅ الحقيقة: الصيام لتحاليل معينة بس\nزي السكر الصايم والدهون", y=980, at=3.0),
    ])]),
    dict(vo="v10", outro=True, shots=[dict(img="sandy-a.png", z=(1.0, 1.06), c=((540, 960),) * 2, layers=[
        dict(t="card", text="تابعني عشان تستفيد\nوتعرف أكتر عن الطب", y=1380, at=0.2, style="navy"),
        dict(t="brand", text="Dr. Andro Malak", y=1680, at=0.6),
    ])]),
]


def build():
    # 1) audio: tempo-adjusted clips with pads, record scene lengths
    t = 0.0
    timeline = []
    parts = []
    for i, sc in enumerate(scenes):
        src = os.path.join(A, "vo", sc["vo"] + ".wav")
        fast = os.path.join(BUILD, sc["vo"] + "_fast.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-af",
                        f"atempo={TEMPO},apad=pad_dur={PAD}", "-ar", "44100", "-ac", "1", fast], check=True)
        d = dur(fast)
        if sc.get("outro"):
            d += 1.2
        sc["len"] = d
        timeline.append((t, d))
        parts.append(fast)
        t += d
    total = t
    # audio track
    lst = os.path.join(BUILD, "vo_list.txt")
    with open(lst, "w") as f:
        for p in parts:
            f.write(f"file '{p}'\n")
    voice = os.path.join(BUILD, "voice.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-af", f"apad=whole_dur={total}", voice], check=True)

    # 2) shot list with absolute lengths, and overlay specs for the renderer
    shots = []
    for sc in scenes:
        n = len(sc["shots"])
        for sh in sc["shots"]:
            share = sh.get("share", 1.0 / n)
            sh["len"] = sc["len"] * share
            shots.append(sh)
    spec = []
    for k, sh in enumerate(shots):
        z0, z1 = sh["z"]
        (cx0, cy0), (cx1, cy1) = sh["c"]
        # final framing used for anchored layers (labels/arrows): end of shot
        def frame(z, cx, cy):
            w, h = W / z, H / z
            x0 = min(max(cx - w / 2, 0), W - w)
            y0 = min(max(cy - h / 2, 0), H - h)
            return x0, y0
        fx0, fy0 = frame(z1, cx1, cy1)
        mid_z = (z0 + z1) / 2
        mx0, my0 = frame(mid_z, (cx0 + cx1) / 2, (cy0 + cy1) / 2)

        def tr(p, raw=False):
            if raw:
                return p
            return ((p[0] - mx0) * mid_z, (p[1] - my0) * mid_z)

        layers = []
        for L in sh["layers"]:
            L = dict(L)
            for key in ("to", "tube", "at_pt"):
                if key in L:
                    L[key] = tr(L[key], L.get("raw", False))
            layers.append(L)
        sh["frame0"] = frame(z0, cx0, cy0)
        sh["frame1"] = (fx0, fy0)
        spec.append(dict(id=k, len=sh["len"], dim=sh.get("dim", False), layers=layers))
    with open(os.path.join(BUILD, "overlays.json"), "w") as f:
        json.dump(spec, f, ensure_ascii=False, indent=1)
    subprocess.run(["node", os.path.join(os.path.dirname(__file__), "render_overlays.js"),
                    os.path.join(BUILD, "overlays.json"), BUILD], check=True)

    # 3) render each shot: zoom from frame0 to frame1, then overlay its layer PNGs with fade-in at their times
    clips = []
    for k, sh in enumerate(shots):
        n = max(int(round(sh["len"] * FPS)), 1)
        z0, z1 = sh["z"]
        x0a, y0a = sh["frame0"]
        x1a, y1a = sh["frame1"]
        img = os.path.join(A, sh.get("img") or sh["vid"])
        # work at 2x for smooth zoompan, then downscale
        zexpr = f"{z0}+({z1}-{z0})*on/{n}"
        xexpr = f"2*({x0a}+({x1a}-{x0a})*on/{n})"
        yexpr = f"2*({y0a}+({y1a}-{y0a})*on/{n})"
        vf = (f"scale={2*W}:{2*H}:force_original_aspect_ratio=increase,crop={2*W}:{2*H},"
              f"zoompan=z='{zexpr}':x='{xexpr}':y='{yexpr}':d={n}:s={W}x{H}:fps={FPS}")
        if sh.get("dim"):
            vf += ",boxblur=12:2,eq=brightness=-0.08"
        if sh.get("vid"):  # real video clip: fit to 9:16, hold last frame if voice runs longer
            vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
                  f"tpad=stop_mode=clone:stop_duration=30")
            inputs = ["-i", img]
        else:
            inputs = ["-loop", "1", "-i", img]
        fc = f"[0:v]{vf},format=rgba[b0]"
        last = "b0"
        layer_files = sorted(f for f in os.listdir(BUILD) if f.startswith(f"ov_{k:02d}_"))
        for j, lf in enumerate(layer_files):
            at = float(lf.rsplit("_", 1)[1][:-4])
            inputs += ["-loop", "1", "-i", os.path.join(BUILD, lf)]
            fc += (f";[{j+1}:v]format=rgba,fade=in:st={at}:d=0.25:alpha=1[l{j}]"
                   f";[{last}][l{j}]overlay=0:0:shortest=1[b{j+1}]")
            last = f"b{j+1}"
        out = os.path.join(BUILD, f"shot_{k:02d}.mp4")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", fc,
                        "-map", f"[{last}]", "-frames:v", str(n), "-r", str(FPS),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", out], check=True)
        clips.append(out)

    # 4) concat + voice
    lst = os.path.join(BUILD, "clips.txt")
    with open(lst, "w") as f:
        for c in clips:
            f.write(f"file '{c}'\n")
    os.makedirs(OUT, exist_ok=True)
    final = os.path.join(OUT, OUTNAME)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", voice, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", final], check=True)
    print(final, round(dur(final), 2), "s")


if __name__ == "__main__":
    build()
