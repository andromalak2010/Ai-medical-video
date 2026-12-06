# ⭐ READ FIRST — the user's standing preferences (remember always, never re-ask)
- "ورقة وقلم" (paper & pen) = the user's default and favourite style. When they ask for a video, apply the
  house style below automatically: write a hook, explain, build the full system, deliver. Don't ask how.
- **Voice + outro character depend on the series:**
  - **Lab-tests series (التحاليل) ONLY** → Sandy speaks: Cartesia voice **"Sandy"** `e62b5403-1255-4c17-915a-b9ab193655e0`
    and the outro shows the **Dr. Sandy cartoon** (`assets/lab-tests/sandy-a.png`).
  - **All other videos** → the user himself: Cartesia voice **"Andro Malak"** `9193c8ce-ae4f-42e5-b8bd-cff83fc9b175`
    and the outro shows **his avatar** (Canva asset `MAHb5mjPI8U`).
  - Egyptian Arabic, slightly fast (Cartesia speed ~1.1). "عمي علاء" `92c930ee-f978-412a-80ab-1462a97341cb` = second speaker for dialogues.
- Images: Canva `generate-image` first; PixVerse only when needed. Save PixVerse credits.
- Outro: "تابعني عشان تستفيد وتعرف أكتر عن الطب" + Dr. Andro Malak + avatar.

# Project rules

## PixVerse credits — always use off-peak
- When generating video with PixVerse, ALWAYS submit with `off_peak: true` to save credits.
- Off-peak is supported only on PixVerse's own models: `v6` (default), `v5.6`, `v4.5`, `pixverse-c1`.
- Prefer these models. If a request needs another model (Kling, Veo, Sora, Seedance...), off-peak is not
  available there: tell the user the cost before generating instead of using it silently.
- Off-peak jobs queue and may take longer; submit once, then poll status. Never resubmit a pending job.

## Video provider: PixVerse only
- The user has NO Higgsfield subscription. All future video/image generation goes through PixVerse.
- This overrides any skill (e.g. `medical-motion-video`) that says to use Higgsfield: keep the skill's
  script, voice, motion text and end-card steps, but generate every shot on PixVerse (`v6`, `off_peak: true`).

## House style for medical explainers (approved 2026-12-06)
Reference: the user's chronic-sinusitis TikTok (@dr.andro.malak). Work autonomously end-to-end; don't ask the
user to approve every step — only ask before spending big credits or when a medical fact is uncertain.
- Look: photo of an open lined spiral notebook on a wooden desk, detailed BLUE ballpoint medical illustration with
  cross-hatching, RED ink for focus/arrows, YELLOW highlighter fills, a red click pen at the bottom.
  Images are STILLS. Make them with **Canva `generate-image`** first (PORTRAIT_9_16) to save PixVerse credits.
  Use PixVerse `create_image` (~20 credits) only if Canva can't do the image.
  Never put text in generated images; all Arabic text is overlaid in editing.
- Motion: done in editing (ffmpeg): slow zooms/pans to the detail being talked about, red arrows/highlights,
  Arabic text badges (white rounded cards, navy/yellow pills), pop-in timed to the voice.
- Accuracy of pointers: any arrow/highlight must point at the exact matching object (same cap colour, same organ).
  Narration must match what the drawing shows.
- Avatar: the user's Pixar-style doctor (glasses, beard, white coat, stethoscope, "Dr. Andro" badge) —
  Canva asset `MAHb5mjPI8U`. Appears in a corner and in the outro. Never invent a different character.
- Structure: hook → explanation → details → myth vs fact → outro. Length ~60–70 s, brisk Egyptian Arabic voice.
- Outro line: "تابعني عشان تستفيد وتعرف أكتر عن الطب" + "Dr. Andro Malak", avatar waving (like the sinusitis video).

## Updates (2026-12-06)
- Lab-tests series only: outro character = **Dr. Sandy cartoon** (Pixar-style, black hair, white coat, teal scrubs,
  clipboard), `assets/lab-tests/sandy-a.png` — not the realistic Sandy. Other videos keep the user's avatar + voice.
- Never time-stretch the voice (atempo) — it makes Sandy hoarse. Use Cartesia speed instead.
- Show every image fully (no heavy zoom/crop). Fixes like these must cost no credits.
