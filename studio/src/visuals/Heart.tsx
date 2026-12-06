import React from 'react';
import {interpolate, spring, useCurrentFrame} from 'remotion';
import {C, FONT} from '../theme';
import {Flow, P} from './flow';

// Schematic frontal heart (patient's right = viewer's left). viewBox 1000x1000.
const RA = 'M230,300 C230,250 300,240 380,250 C450,260 470,300 465,360 L460,470 C400,500 280,500 235,470 Z';
const RV = 'M240,515 C320,505 440,505 500,515 C520,620 560,760 600,880 C470,840 330,760 260,660 C230,610 232,560 240,515 Z';
const LA = 'M545,290 C600,255 700,250 760,280 C800,310 790,400 770,460 C700,490 600,490 545,460 Z';
const LV = 'M520,515 C600,505 720,505 790,515 C830,620 790,760 610,890 C580,770 545,640 520,515 Z';
const LV_INNER = 'M575,555 C630,548 710,548 750,556 C770,640 730,730 625,820 C610,730 590,640 575,555 Z';

const paths: Record<string, {pts: P[]; c: string}[]> = {
  'venae-cavae': [
    {pts: [[330, 30], [330, 160], [335, 300], [345, 390]], c: C.deoxy},
    {pts: [[140, 980], [200, 760], [270, 560], [320, 440]], c: C.deoxy},
  ],
  'right-ventricle': [
    {pts: [[345, 360], [360, 470], [370, 530], [400, 700], [470, 620], [480, 460], [480, 330]], c: C.deoxy},
  ],
  'left-side': [
    {pts: [[990, 330], [860, 350], [700, 380]], c: C.oxy},
    {pts: [[990, 430], [860, 420], [700, 400]], c: C.oxy},
    {pts: [[680, 400], [660, 470], [655, 540], [650, 720]], c: C.oxy},
  ],
  'intro': [
    {pts: [[330, 60], [345, 390], [380, 690], [480, 330], [480, 140], [200, 110]], c: C.deoxy},
    {pts: [[990, 380], [690, 400], [650, 720], [600, 420], [585, 150], [700, 70], [840, 170], [860, 330]], c: C.oxy},
  ],
};
const hl: Record<string, string[]> = {
  'venae-cavae': ['RA'], 'right-ventricle': ['RA', 'RV'], 'left-side': ['LA', 'LV'], intro: [],
};
const tags: Record<string, {t: string; x: number; y: number}[]> = {
  'venae-cavae': [{t: 'SVC', x: 190, y: 120}, {t: 'IVC', x: 70, y: 840}, {t: 'Right Atrium', x: 240, y: 230}],
  'right-ventricle': [{t: 'Tricuspid', x: 90, y: 520}, {t: 'Right Ventricle', x: 250, y: 860}, {t: 'Pulmonary valve', x: 260, y: 300}],
  'left-side': [{t: 'Pulmonary veins', x: 600, y: 230}, {t: 'Left Atrium', x: 560, y: 400}, {t: 'Mitral', x: 760, y: 520}, {t: 'Left Ventricle', x: 640, y: 940}],
  intro: [],
};

export const Heart: React.FC<{mode: string}> = ({mode}) => {
  const f = useCurrentFrame();
  const beat = 1 + 0.035 * Math.max(0, Math.sin((f / 30) * Math.PI * 2.4)) ** 6;
  const on = (k: string) => hl[mode]?.includes(k);
  const ch = (k: string, dpath: string, base: string) => (
    <path d={dpath} fill={on(k) ? base : `${base}55`} stroke={on(k) ? C.cyan : `${C.sky}88`} strokeWidth={on(k) ? 8 : 4}
      style={{filter: on(k) ? `drop-shadow(0 0 ${20 + 10 * Math.sin(f / 6)}px ${C.cyan})` : undefined}} />
  );
  const draw = spring({frame: f, fps: 30, config: {damping: 30}});
  return (
    <div style={{position: 'absolute', top: 330, left: 40, width: 1000, height: 1000, transform: `scale(${beat * (0.9 + 0.1 * draw)})`, opacity: draw}}>
      <svg viewBox="0 0 1000 1000" width={1000} height={1000}>
        <defs>
          <radialGradient id="glow"><stop offset="0" stopColor={C.cyan} stopOpacity={0.35} /><stop offset="1" stopColor={C.cyan} stopOpacity={0} /></radialGradient>
        </defs>
        <circle cx={500} cy={560} r={480} fill="url(#glow)" />
        {/* great vessels */}
        <path d="M300,20 L300,300 L360,300 L360,20 Z" fill={`${C.deoxy}66`} stroke={C.sky} strokeWidth={3} />
        <path d="M120,990 L250,520 L310,540 L190,990 Z" fill={`${C.deoxy}66`} stroke={C.sky} strokeWidth={3} />
        <path d="M555,520 L560,170 C560,40 760,20 860,140 L880,340 L820,340 L810,170 C760,90 640,100 625,180 L620,520 Z" fill={`${C.oxy}55`} stroke="#fca5a5" strokeWidth={3} />
        <path d="M450,520 L450,180 L180,90 L170,140 L420,215 L420,250 L510,250 L510,215 L800,120 L790,80 L510,170 L510,520 Z" fill={`${C.deoxy}55`} stroke={C.sky} strokeWidth={3} />
        <path d="M770,300 L995,300 L995,350 L780,360 Z M780,420 L995,410 L995,460 L775,470 Z" fill={`${C.oxy}55`} stroke="#fca5a5" strokeWidth={3} />
        {ch('RA', RA, C.deoxy)}
        {ch('RV', RV, C.deoxy)}
        {ch('LA', LA, C.oxy)}
        {ch('LV', LV, C.oxy)}
        <path d={LV_INNER} fill="#7f1d1d88" />
        {/* valves */}
        {[[300, 505, 470, 505], [530, 475, 770, 475], [430, 300, 520, 300], [560, 470, 625, 470]].map(([a, b, c2, e], i) => (
          <line key={i} x1={a} y1={b} x2={c2} y2={e} stroke={C.white} strokeWidth={6} strokeDasharray="22 10" strokeOpacity={0.8} />
        ))}
        <line x1={510} y1={515} x2={605} y2={880} stroke="#0b1f4d" strokeWidth={14} />
        {(paths[mode] ?? []).map((p, i) => <Flow key={i} pts={p.pts} frame={f} color={p.c} speed={0.006} n={12} />)}
        {(tags[mode] ?? []).map((t, i) => {
          const p = spring({frame: f - 20 - i * 18, fps: 30, config: {damping: 14}});
          return <text key={i} x={t.x} y={t.y} fill={C.white} fontFamily={FONT} fontWeight={700} fontSize={40} opacity={p} style={{paintOrder: 'stroke'}} stroke="#020617" strokeWidth={8}>{t.t}</text>;
        })}
      </svg>
    </div>
  );
};

export const HeartIntro: React.FC<{title?: string}> = () => {
  const f = useCurrentFrame();
  const p = interpolate(f, [0, 40], [0, 1], {extrapolateRight: 'clamp'});
  const bpm = Math.round(interpolate(f, [0, 120], [0, 100000], {extrapolateRight: 'clamp'}));
  return (
    <>
      <Heart mode="intro" />
      <div style={{position: 'absolute', top: 1250, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 110, color: C.cyan, opacity: p, textShadow: `0 0 40px ${C.cyan}`}}>
        ~{bpm.toLocaleString('en-US')}
        <div style={{fontSize: 40, color: C.white, fontWeight: 700}}>beats / day</div>
      </div>
    </>
  );
};
