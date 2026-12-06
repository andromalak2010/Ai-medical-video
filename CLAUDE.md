# Project rules

## PixVerse credits — always use off-peak
- When generating video with PixVerse, ALWAYS submit with `off_peak: true` to save credits.
- Off-peak is supported only on PixVerse's own models: `v6` (default), `v5.6`, `v4.5`, `pixverse-c1`.
- Prefer these models. If a request needs another model (Kling, Veo, Sora, Seedance...), off-peak is not
  available there: tell the user the cost before generating instead of using it silently.
- Off-peak jobs queue and may take longer; submit once, then poll status. Never resubmit a pending job.
