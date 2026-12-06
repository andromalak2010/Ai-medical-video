import React from 'react';
import {interpolate, spring, useCurrentFrame} from 'remotion';
import {C, FONT} from '../theme';
import {Flow, P} from './flow';

const Tag: React.FC<{t: string; x: number; y: number; delay?: number; color?: string}> = ({t, x, y, delay = 20, color = C.white}) => {
  const f = useCurrentFrame();
  const p = spring({frame: f - delay, fps: 30, config: {damping: 14}});
  return <text x={x} y={y} fill={color} fontFamily={FONT} fontWeight={700} fontSize={42} textAnchor="middle" opacity={p} stroke="#020617" strokeWidth={8} style={{paintOrder: 'stroke'}}>{t}</text>;
};
const Stage: React.FC<{children: React.ReactNode}> = ({children}) => {
  const f = useCurrentFrame();
  const p = spring({frame: f, fps: 30, config: {damping: 30}});
  return <div style={{position: 'absolute', top: 330, left: 40, width: 1000, height: 1000, opacity: p, transform: `scale(${0.9 + 0.1 * p})`}}><svg viewBox="0 0 1000 1000" width={1000} height={1000}>{children}</svg></div>;
};
const lung = (s: number) => `M${500 + s * 60},200 C${500 + s * 200},170 ${500 + s * 330},380 ${500 + s * 330},620 C${500 + s * 330},800 ${500 + s * 220},830 ${500 + s * 120},790 C${500 + s * 70},700 ${500 + s * 50},400 ${500 + s * 60},200 Z`;

export const Lungs: React.FC = () => {
  const f = useCurrentFrame();
  const br = 1 + 0.04 * Math.sin(f / 22);
  const pa: P[] = [[500, 900], [500, 560], [500, 470]];
  return (
    <Stage>
      <g transform={`translate(500 500) scale(${br}) translate(-500 -500)`}>
        {[-1, 1].map((s) => <path key={s} d={lung(s)} fill={`${C.sky}22`} stroke={C.sky} strokeWidth={5} style={{filter: `drop-shadow(0 0 18px ${C.cyan})`}} />)}
        {[-1, 1].map((s) => [0, 1, 2, 3].map((i) => <path key={s + '' + i} d={`M500,470 Q${500 + s * 120},${420 + i * 80} ${500 + s * (180 + i * 30)},${330 + i * 120}`} stroke={C.cyan} strokeOpacity={0.5} strokeWidth={6} fill="none" />))}
      </g>
      <path d="M470,80 L470,420 L530,420 L530,80 Z" fill={`${C.sky}33`} stroke={C.sky} strokeWidth={3} />
      <Flow pts={pa} frame={f} color={C.deoxy} />
      <Flow pts={[[500, 470], [380, 420], [260, 400]]} frame={f} color={C.deoxy} n={6} />
      <Flow pts={[[500, 470], [620, 420], [740, 400]]} frame={f} color={C.deoxy} n={6} />
      <Tag t="Pulmonary artery" x={500} y={970} />
      <Tag t="Right lung" x={210} y={880} delay={35} color={C.sky} />
      <Tag t="Left lung" x={790} y={880} delay={45} color={C.sky} />
      <Tag t="O₂-poor blood" x={500} y={60} delay={60} color={C.deoxy} />
    </Stage>
  );
};

export const Alveoli: React.FC<{frames: number}> = ({frames}) => {
  const f = useCurrentFrame();
  const ox = interpolate(f, [frames * 0.35, frames * 0.8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const blood = `rgb(${Math.round(79 + (255 - 79) * ox)},${Math.round(124 - 65 * ox)},${Math.round(255 - 163 * ox)})`;
  const sacs = [[330, 360], [500, 300], [670, 360], [400, 520], [600, 520]];
  return (
    <Stage>
      {sacs.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={110 + 6 * Math.sin(f / 18 + i)} fill={`${C.sky}22`} stroke={C.sky} strokeWidth={5} />)}
      <path d="M80,760 C300,640 700,640 920,760" stroke={blood} strokeWidth={70} fill="none" strokeLinecap="round" style={{filter: `drop-shadow(0 0 20px ${blood})`}} />
      <Flow pts={[[80, 760], [300, 685], [500, 665], [700, 685], [920, 760]]} frame={f} color="#ffffff" n={14} r={6} opacity={0.6} />
      {Array.from({length: 8}).map((_, i) => {
        const t = ((f * 0.012 + i / 8) % 1);
        const [sx, sy] = sacs[i % 5];
        return <g key={i}>
          <text x={sx + (i % 2 ? 30 : -30)} y={sy + 60 + t * 220} fill={C.oxy} fontFamily={FONT} fontWeight={900} fontSize={40} opacity={1 - t}>O₂</text>
          <text x={sx + (i % 2 ? -50 : 50)} y={680 - t * 300} fill="#cbd5e1" fontFamily={FONT} fontWeight={900} fontSize={34} opacity={1 - t}>CO₂</text>
        </g>;
      })}
      <Tag t="Alveoli" x={500} y={150} />
      <Tag t="Capillary" x={500} y={860} delay={35} />
      <Tag t="Diffusion" x={500} y={940} delay={60} color={C.cyan} />
    </Stage>
  );
};

export const Systemic: React.FC = () => {
  const f = useCurrentFrame();
  const out: P[][] = [[[500, 470], [500, 330], [500, 160]], [[500, 470], [330, 560], [230, 700]], [[500, 470], [670, 560], [770, 700]], [[500, 520], [450, 760], [420, 940]], [[500, 520], [550, 760], [580, 940]]];
  return (
    <Stage>
      <circle cx={500} cy={110} r={70} fill={`${C.sky}18`} stroke={C.sky} strokeWidth={4} />
      <path d="M380,200 L620,200 L660,560 L600,600 L580,960 L420,960 L400,600 L340,560 Z" fill={`${C.sky}12`} stroke={C.sky} strokeWidth={4} />
      {out.map((p, i) => <Flow key={i} pts={p} frame={f} color={C.oxy} n={7} speed={0.01} r={9} />)}
      {out.map((p, i) => <Flow key={'r' + i} pts={[...p].reverse().map(([x, y]) => [x + 22, y] as P)} frame={f} color={C.deoxy} n={5} speed={0.007} r={7} opacity={0.75} />)}
      <circle cx={500} cy={490} r={50 * (1 + 0.08 * Math.max(0, Math.sin(f / 5)))} fill={C.oxy} style={{filter: `drop-shadow(0 0 30px ${C.oxy})`}} />
      <Tag t="Aorta" x={640} y={330} />
      <Tag t="O₂-rich → tissues" x={260} y={420} delay={40} color={C.oxy} />
      <Tag t="O₂-poor → heart" x={760} y={860} delay={70} color={C.deoxy} />
    </Stage>
  );
};

export const Outro: React.FC<{frames: number}> = () => {
  const f = useCurrentFrame();
  const p = spring({frame: f - 5, fps: 30, config: {damping: 14}});
  const ecg = 'M0,100 L280,100 L320,100 L350,30 L380,170 L410,60 L440,100 L1000,100';
  const len = interpolate(f, [0, 50], [1400, 0], {extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', paddingBottom: 300}}>
      <svg width={1000} height={200} viewBox="0 0 1000 200"><path d={ecg} stroke={C.cyan} strokeWidth={8} fill="none" strokeDasharray={1400} strokeDashoffset={len} style={{filter: `drop-shadow(0 0 14px ${C.cyan})`}} /></svg>
      <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 120, color: C.white, transform: `scale(${p})`, letterSpacing: 4, textShadow: `0 0 50px ${C.cyan}`}}>DR. <span style={{color: C.cyan}}>ANDRO</span></div>
      <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 120, color: C.white, transform: `scale(${p})`, letterSpacing: 4, marginTop: -30}}>MALAK</div>
      <div dir="rtl" style={{fontFamily: FONT, fontWeight: 700, fontSize: 52, color: C.cyan, marginTop: 30, opacity: p}}>معلومة طبية جديدة كل يوم</div>
    </div>
  );
};

export const TitleCard: React.FC<{label: string}> = ({label}) => {
  const f = useCurrentFrame();
  const p = spring({frame: f, fps: 30, config: {damping: 14}});
  return (
    <div style={{position: 'absolute', top: 700, width: '100%', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: 96, color: C.white, transform: `scale(${p})`, textShadow: `0 0 40px ${C.cyan}`}}>{label}</div>
  );
};
