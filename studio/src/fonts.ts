import React from 'react';
import {staticFile} from 'remotion';
const css = ['400', '700', '900'].flatMap((w) => ['arabic', 'latin'].map((s) =>
  `@font-face{font-family:'Cairo';font-weight:${w};font-display:block;src:url(${staticFile(`fonts/cairo-${s}-${w}-normal.woff2`)}) format('woff2');unicode-range:${s === 'arabic' ? 'U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF' : 'U+0000-024F,U+2000-206F,U+2080-209F,U+2190-21FF'};}`)).join('\n');
export const Fonts: React.FC = () => React.createElement('style', null, css);
