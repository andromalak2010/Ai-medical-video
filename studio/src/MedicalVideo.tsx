import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from './theme';
import {VideoProps, Scene} from './types';
import {Fonts} from './fonts';
import {Visual} from './visuals';



const Background: React.FC = () => {
  const f = useCurrentFrame();
  const x = 50 + Math.sin(f / 90) * 18;
  const y = 38 + Math.cos(f / 110) * 10;
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at ${x}% ${y}%, #0f2f6b 0%, ${C.bg1} 35%, ${C.bg0} 80%)`}}>
      <svg width="1080" height="1920" style={{position: 'absolute', opacity: 0.12}}>
        {Array.from({length: 28}).map((_, i) => (
          <line key={'h' + i} x1={0} x2={1080} y1={i * 70 + ((f * 0.4) % 70)} y2={i * 70 + ((f * 0.4) % 70)} stroke={C.cyan} strokeWidth={1} />
        ))}
      </svg>
      {Array.from({length: 40}).map((_, i) => {
        const px = (i * 271) % 1080;
        const py = (1920 - ((f * (0.6 + (i % 5) * 0.25) + i * 173) % 2100));
        return <div key={i} style={{position: 'absolute', left: px, top: py, width: 4 + (i % 3) * 2, height: 4 + (i % 3) * 2, borderRadius: 99, background: C.cyan, opacity: 0.25, boxShadow: `0 0 12px ${C.cyan}`}} />;
      })}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.7) 100%)'}} />
    </AbsoluteFill>
  );
};

const chunk = (text: string, n = 4) => {
  const w = text.split(/\s+/);
  const out: string[] = [];
  for (let i = 0; i < w.length; i += n) out.push(w.slice(i, i + n).join(' '));
  return out;
};

const Subtitles: React.FC<{text: string; frames: number}> = ({text, frames}) => {
  const f = useCurrentFrame();
  const parts = chunk(text);
  const lead = 6, usable = frames - lead - 14;
  const total = parts.reduce((a, p) => a + p.length, 0);
  let acc = 0, idx = 0, start = 0;
  for (let i = 0; i < parts.length; i++) {
    const s = lead + (acc / total) * usable;
    acc += parts[i].length;
    if (f >= s) { idx = i; start = s; }
  }
  const pop = spring({frame: f - start, fps: 30, config: {damping: 14, stiffness: 180}});
  return (
    <div style={{position: 'absolute', bottom: 300, left: 60, right: 60, display: 'flex', justifyContent: 'center'}}>
      <div dir="rtl" style={{fontFamily: FONT, fontWeight: 900, fontSize: 64, lineHeight: 1.35, color: C.white, textAlign: 'center', padding: '18px 34px', borderRadius: 26, background: 'rgba(2,6,23,0.62)', border: `2px solid ${C.cyan}55`, boxShadow: `0 0 40px ${C.cyan}33`, transform: `scale(${0.9 + 0.1 * pop})`, opacity: pop, unicodeBidi: 'plaintext', textShadow: '0 4px 18px rgba(0,0,0,.8)'}}>
        {parts[idx]}
      </div>
    </div>
  );
};

const Label: React.FC<{label: string}> = ({label}) => {
  const f = useCurrentFrame();
  const p = spring({frame: f, fps: 30, config: {damping: 16}});
  return (
    <div style={{position: 'absolute', top: 170, width: '100%', display: 'flex', justifyContent: 'center', opacity: p, transform: `translateY(${(1 - p) * -40}px)`}}>
      <div style={{fontFamily: FONT, fontWeight: 700, fontSize: 44, color: C.cyan, letterSpacing: 2, padding: '10px 32px', border: `2px solid ${C.cyan}`, borderRadius: 999, background: 'rgba(34,211,238,0.08)', boxShadow: `0 0 30px ${C.cyan}55`}}>{label}</div>
    </div>
  );
};

const SceneWrap: React.FC<{scene: Scene; index: number}> = ({scene, index}) => {
  const f = useCurrentFrame();
  const op = interpolate(f, [0, 10, scene.frames - 10, scene.frames], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const zoom = interpolate(f, [0, scene.frames], [1.04, 1.12]);
  return (
    <AbsoluteFill style={{opacity: op}}>
      <Audio src={staticFile(scene.audio)} />
      <AbsoluteFill style={{transform: `scale(${zoom})`}}>
        <Visual name={scene.visual} frames={scene.frames} label={scene.label} index={index} />
      </AbsoluteFill>
      {scene.visual !== 'outro' && <Label label={scene.label} />}
      <Subtitles text={scene.text} frames={scene.frames} />
    </AbsoluteFill>
  );
};

export const MedicalVideo: React.FC<VideoProps> = ({scenes, brand}) => {
  const f = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  let from = 0;
  return (
    <AbsoluteFill style={{background: C.bg0}}>
      <Fonts /><Background />
      {scenes.map((s, i) => {
        const seq = <Sequence key={i} from={from} durationInFrames={s.frames}><SceneWrap scene={s} index={i} /></Sequence>;
        from += s.frames;
        return seq;
      })}
      <div style={{position: 'absolute', top: 80, left: 0, right: 0, textAlign: 'center', fontFamily: FONT, fontWeight: 700, fontSize: 34, color: C.white, opacity: 0.85, letterSpacing: 6}}>
        DR. <span style={{color: C.cyan}}>ANDRO</span> MALAK
      </div>
      <div style={{position: 'absolute', bottom: 200, left: 120, right: 120, textAlign: 'center', fontFamily: FONT, fontSize: 24, color: C.dim, opacity: 0.8}} dir="rtl">
        للتثقيف الصحي فقط · ليس نصيحة طبية · صوت مولّد بالذكاء الاصطناعي
      </div>
      <div style={{position: 'absolute', bottom: 0, left: 0, height: 10, width: `${(f / durationInFrames) * 100}%`, background: `linear-gradient(90deg, ${C.blue}, ${C.cyan})`, boxShadow: `0 0 20px ${C.cyan}`}} />
      <span style={{display: 'none'}}>{brand}</span>
    </AbsoluteFill>
  );
};
