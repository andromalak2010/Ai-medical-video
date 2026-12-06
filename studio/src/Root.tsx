import {Composition} from 'remotion';
import {MedicalVideo} from './MedicalVideo';
import {VideoProps} from './types';
import {FPS} from './theme';
import demo from '../projects/heart-journey/props.json';

export const RemotionRoot = () => (
  <Composition
    id="MedicalVideo"
    component={MedicalVideo}
    width={1080}
    height={1920}
    fps={FPS}
    durationInFrames={300}
    defaultProps={demo as VideoProps}
    calculateMetadata={({props}) => ({durationInFrames: props.scenes.reduce((a, s) => a + s.frames, 0)})}
  />
);
