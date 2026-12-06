# Dr. Andro Malak — Video Studio (Remotion)

Free, open-source pipeline: script → Cartesia voice → Remotion motion graphics → MP4 + SRT.

## How to make a new video (you only give Claude the topic)
Tell Claude: **"اعمل فيديو عن <الموضوع>"**. Claude will:
1. Research (OpenStax, StatPearls/NCBI Bookshelf, guidelines) and write an Egyptian-Arabic script.
2. Save it as `projects/<slug>/script.json` (scenes: `visual`, `label`, `text`, plus `sources`).
3. Generate each scene's narration with the Cartesia connector into `public/audio/<slug>/sN.wav`.
4. Run `npm run make -- <slug>` → timing from the audio, captions, render.
5. Final files land in `../videos/<slug>/` (`<slug>.mp4`, `<slug>.srt`, `script.json`).

## Visual library (`src/visuals`)
| key | what it shows |
|---|---|
| `heart-intro` | beating heart + 100k beats/day counter |
| `heart:venae-cavae` / `heart:right-ventricle` / `heart:left-side` | chamber highlight + blood-flow particles |
| `lungs`, `alveoli`, `systemic` | pulmonary circulation, gas exchange, whole-body circulation |
| `outro` | ECG line + brand end card |
| anything else | animated title card with the scene label (generic fallback) |

New topics get new visual keys added to `src/visuals/index.tsx`.

## Brand
Dark navy background, cyan/blue glow, Cairo font (bundled, offline), blue = O₂-poor, red = O₂-rich.
Each video shows a short subtitle line under the captions, set by `footer` in script.json (defaults to the title).

## Voice
Default: your own cloned Cartesia voice "Andro Malak" (`9193c8ce-…`). Audio is loudness-normalised to -14 LUFS automatically.
To use your own cloned voice later, put its voice ID in `voiceId`. Keys are never stored in code.
