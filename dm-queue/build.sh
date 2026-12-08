#!/bin/bash
# Builds htn-queue/final-draft.mp4: clips + Andro voice + SFX + ducked epic music.
set -e
cd "$(dirname "$0")"
mkdir -p build
dur(){ ffprobe -v quiet -show_entries format=duration -of csv=p=0 "$1"; }

# per-scene sfx: "file@time ..." (time in seconds from scene start)
declare -A SFX=(
 [01]="boom@0 whoosh@0.2"
 [02]="alarm@0.2 boom@0.1"
 [03]="whoosh@0 whoosh@1.2 shimmer@1.8"
 [04]="whoosh@0 shimmer@1.2"
 [05]="whoosh@0 shimmer@1.5 boom@1.8"
 [06]="whoosh@0 boom@1.6 shimmer@2"
 [07]="whoosh@0 boom@2 shimmer@2.4"
 [08]="whoosh@0 shimmer@1.5"
 [09]="whoosh@0 boom@1.8"
 [10]="whoosh@0 shimmer@1.6"
 [11]="boom@0 whoosh@0.3 boom@5.5"
 [12]="boom@0 whoosh@0.4 shimmer@2.5 shimmer@5"
 [13]="whoosh@0 boom@1.2"
 [14]="whoosh@0 boom@1"
 [15]="alarm@0 whoosh@0.4 boom@1.4"
 [16]="heartbeat@0.5 heartbeat@1.5 heartbeat@2.5 boom@9"
 [17]="boom@0 shimmer@0.5 shimmer@2"
)

: > build/list.txt
for n in $(seq -w 1 17); do
  v=${VOICE:-voice}/$n.mp3; c=videos/$n.mp4
  vd=$(dur $v); cd=$(dur $c)
  L=$(python3 -c "print(max($cd, $vd+0.8))")
  f=$(python3 -c "print(max(1.0, $L/$cd))")
  inputs="-i $c -i $v"; ov=overlays/$n.png; filt="[1:a]volume=${VGAIN:-1},adelay=300|300[vo];"; mix="[vo]"; k=2
  for s in ${SFX[$n]}; do
    name=${s%@*}; t=${s#*@}; ms=$(python3 -c "print(int($t*1000))")
    inputs="$inputs -i sfx/$name.wav"
    filt="$filt[$k:a]volume=${SFXGAIN:-0.55},adelay=$ms|$ms[s$k];"; mix="$mix[s$k]"; k=$((k+1))
  done
  inputs="$inputs -loop 1 -t $L -i $ov"
  ffmpeg -v error -y $inputs -filter_complex \
    "[0:v]setpts=$f*PTS,scale=720:1280,fps=30,trim=duration=$L[bv];[$k:v]format=rgba,fade=t=in:st=0.5:d=0.6:alpha=1[ov];[bv][ov]overlay=0:0:shortest=0,trim=duration=$L[v];$filt${mix}amix=inputs=$((k-1)):normalize=0,apad,atrim=duration=$L,aformat=channel_layouts=stereo:sample_rates=44100[a]" \
    -map "[v]" -map "[a]" -c:v libx264 -preset fast -crf 18 -c:a aac -b:a 192k build/$n.mp4
  echo "file '$n.mp4'" >> build/list.txt
done
# end card: still summary image, outro voice, music keeps running underneath
ev=${VOICE:-voice}/18.mp3
if [ -f endcard-summary.png ] && [ -f "$ev" ]; then
  EL=$(python3 -c "print($(dur $ev)+2.5)")
  ffmpeg -v error -y -loop 1 -t $EL -i endcard-summary.png -i $ev -i sfx/boom.wav -filter_complex \
   "[0:v]scale=720:1280,fps=30,format=yuv420p,fade=t=in:d=0.5[v];[1:a]volume=${VGAIN:-1},adelay=500|500[vo];[2:a]volume=${SFXGAIN:-0.55}[b];[vo][b]amix=inputs=2:normalize=0,apad,atrim=duration=$EL,aformat=channel_layouts=stereo:sample_rates=44100[a]" \
   -map "[v]" -map "[a]" -c:v libx264 -preset fast -crf 18 -c:a aac -b:a 192k build/18.mp4
  echo "file '18.mp4'" >> build/list.txt
fi
ffmpeg -v error -y -f concat -safe 0 -i build/list.txt -c copy build/scenes.mp4

# music ducked under voice/sfx
T=$(dur build/scenes.mp4)
ffmpeg -v error -y -i build/scenes.mp4 -stream_loop -1 -i music.mp3 -filter_complex \
 "[1:a]volume=${MGAIN:-0.5},atrim=duration=$T,afade=t=out:st=$(python3 -c "print($T-2)"):d=2,aformat=channel_layouts=stereo:sample_rates=44100[m];\
  [0:a]asplit[d][sc];[m][sc]sidechaincompress=threshold=${DUCKT:-0.05}:ratio=${DUCKR:-6}:attack=20:release=400[md];\
  [d][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k ${OUT:-final-draft.mp4}
echo "done: $(dur ${OUT:-final-draft.mp4})s"
