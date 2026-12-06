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
