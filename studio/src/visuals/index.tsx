import React from 'react';
import {Heart, HeartIntro} from './Heart';
import {Alveoli, Lungs, Outro, Systemic, TitleCard} from './Circulation';

/** Visual library. Add a new key here to make it available to every script.json. */
export const Visual: React.FC<{name: string; frames: number; label: string; index: number}> = ({name, frames, label}) => {
  if (name === 'heart-intro') return <HeartIntro />;
  if (name.startsWith('heart:')) return <Heart mode={name.slice(6)} />;
  if (name === 'lungs') return <Lungs />;
  if (name === 'alveoli') return <Alveoli frames={frames} />;
  if (name === 'systemic') return <Systemic />;
  if (name === 'outro') return <Outro frames={frames} />;
  return <TitleCard label={label} />;
};
