import React from 'react';
type P = [number, number];
const lens = (pts: P[]) => { const l = [0]; for (let i = 1; i < pts.length; i++) l.push(l[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); return l; };
export const pointAt = (pts: P[], t: number): P => {
  const l = lens(pts), d = (((t % 1) + 1) % 1) * l[l.length - 1];
  for (let i = 1; i < pts.length; i++) if (d <= l[i]) { const k = (d - l[i - 1]) / (l[i] - l[i - 1] || 1); return [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k]; }
  return pts[pts.length - 1];
};
export const d = (pts: P[]) => 'M' + pts.map((p) => p.join(',')).join(' L');
/** Glowing particles travelling along a polyline. */
export const Flow: React.FC<{pts: P[]; frame: number; color: string; n?: number; speed?: number; r?: number; opacity?: number}> = ({pts, frame, color, n = 10, speed = 0.008, r = 11, opacity = 1}) => (
  <g opacity={opacity}>
    <path d={d(pts)} stroke={color} strokeOpacity={0.25} strokeWidth={r * 2.4} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    {Array.from({length: n}).map((_, i) => { const [x, y] = pointAt(pts, frame * speed + i / n); return <circle key={i} cx={x} cy={y} r={r} fill={color} style={{filter: `drop-shadow(0 0 10px ${color})`}} />; })}
  </g>
);
export type {P};
