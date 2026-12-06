// Usage: npm run make -- <slug>      (reads projects/<slug>/script.json)
// 1) voice: makes missing scene audio with Cartesia (needs CARTESIA_API_KEY in the environment, never in code)
// 2) timing: measures each clip with ffprobe  3) renders MP4 + SRT into ../videos/
import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';

const slug = process.argv[2];
if (!slug) { console.error('Usage: npm run make -- <slug>'); process.exit(1); }
const root = path.resolve(import.meta.dirname, '..');
const proj = path.join(root, 'projects', slug);
const script = JSON.parse(fs.readFileSync(path.join(proj, 'script.json'), 'utf8'));
const audioDir = path.join(root, 'public', 'audio', slug);
fs.mkdirSync(audioDir, {recursive: true});
const FPS = 30, PAD = 12; // frames of breathing room after each line

async function tts(text, out) {
  const key = process.env.CARTESIA_API_KEY;
  if (!key) throw new Error(`Missing ${out}. Generate it with the Cartesia connector, or set CARTESIA_API_KEY.`);
  const r = await fetch('https://api.cartesia.ai/tts/bytes', {
    method: 'POST',
    headers: {'Authorization': `Bearer ${key}`, 'Cartesia-Version': '2025-04-16', 'Content-Type': 'application/json'},
    body: JSON.stringify({model_id: 'sonic-3', transcript: text, voice: {mode: 'id', id: script.voiceId}, language: 'ar',
      output_format: {container: 'wav', encoding: 'pcm_s16le', sample_rate: 44100}}),
  });
  if (!r.ok) throw new Error(`Cartesia ${r.status}: ${await r.text()}`);
  fs.writeFileSync(out, Buffer.from(await r.arrayBuffer()));
}
const dur = (f) => parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString());

const scenes = [];
for (const [i, s] of script.scenes.entries()) {
  const file = path.join(audioDir, `s${i + 1}.wav`);
  if (!fs.existsSync(file)) { console.log(`voice: scene ${i + 1}`); await tts(s.text, file); }
  scenes.push({...s, audio: `audio/${slug}/s${i + 1}.wav`, frames: Math.ceil(dur(file) * FPS) + PAD});
}
const props = {title: script.title, titleEn: script.titleEn, brand: 'Dr. Andro Malak', footer: script.footer ?? script.title, scenes};
fs.writeFileSync(path.join(proj, 'props.json'), JSON.stringify(props, null, 2));

// SRT (same chunking as on-screen captions)
const ts = (fr) => { const ms = Math.round(fr / FPS * 1000); const p = (n, w = 2) => String(n).padStart(w, '0'); return `${p(Math.floor(ms / 3600000))}:${p(Math.floor(ms / 60000) % 60)}:${p(Math.floor(ms / 1000) % 60)},${p(ms % 1000, 3)}`; };
let srt = '', n = 1, t0 = 0;
for (const s of scenes) {
  const w = s.text.split(/\s+/), parts = []; for (let i = 0; i < w.length; i += 4) parts.push(w.slice(i, i + 4).join(' '));
  const total = parts.reduce((a, p) => a + p.length, 0), usable = s.frames - 20; let acc = 0;
  for (const p of parts) { const a = t0 + 6 + acc / total * usable; acc += p.length; const b = t0 + 6 + acc / total * usable; srt += `${n++}\n${ts(a)} --> ${ts(b)}\n${p}\n\n`; }
  t0 += s.frames;
}
const outDir = path.resolve(root, '..', 'videos', slug);
fs.mkdirSync(outDir, {recursive: true});
fs.writeFileSync(path.join(outDir, `${slug}.srt`), srt);
fs.copyFileSync(path.join(proj, 'script.json'), path.join(outDir, 'script.json'));

const out = path.join(outDir, `${slug}.mp4`);
const raw = path.join(outDir, `${slug}.raw.mp4`);
console.log(`render: ${scenes.reduce((a, s) => a + s.frames, 0) / FPS}s -> ${out}`);
execFileSync('npx', ['remotion', 'render', 'src/index.ts', 'MedicalVideo', raw, `--props=${path.join(proj, 'props.json')}`, '--codec=h264', '--crf=18', '--audio-codec=aac'], {cwd: root, stdio: 'inherit'});
// loudness: social-media standard (-14 LUFS)
execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', raw, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out]);
fs.unlinkSync(raw);
console.log('done:', out);
