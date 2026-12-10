import subprocess, os, json
from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-0/s/768502224712/scratchpad/'; B=D+'build/'; os.makedirs(B+'clips',exist_ok=True)
CA=D+'fonts/cairo.ttf'; RQ=D+'fonts/ruqaa.ttf'
def run(c): subprocess.run(c,shell=True,check=True,stderr=subprocess.DEVNULL)
# scene: (name, start, end, [reveal times])
S=[('s1',0,3.62,None),
   ('s2',3.62,9.1,[3.62,5.2,6.2,7.2]),
   ('s3',9.1,21.3,[9.1,10.9,12.0,15.3,18.6]),
   ('s4',21.3,28.6,[21.3,22.0,23.6,25.9]),
   ('s5',28.6,40.9,None),
   ('s6',40.9,55.6,[40.9,41.7,43.5,47.4,49.5,51.5,53.1]),
   ('s7',55.6,67.2,[55.6,56.0,57.4,58.3,59.0,61.6,64.5]),
   ('s8',67.2,78.4,[67.2,67.7,68.8,71.1]),
   ('s8b',78.4,82.9,[78.4]),
   ('q',82.9,89.0,[82.9,87.4]),
   ('s9',89.0,91.7,[89.0,89.3]),
   ('s10',91.7,98.4,[91.7,94.6])]
def pill(path,lines,y0,size=72,bg=(200,30,40,230)):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype(CA,size)
    y=y0
    for t in lines:
        w=d.textlength(t,font=f,direction='rtl'); h=size*1.5
        d.rounded_rectangle([540-w/2-40,y,540+w/2+40,y+h],h/2,fill=bg)
        d.text((540,y+h/2),t,font=f,fill='white',anchor='mm',direction='rtl'); y+=h+20
    im.save(path)
def label(path,items):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    for (x,y,t,sz,col) in items:
        f=ImageFont.truetype(CA,sz); w=d.textlength(t,font=f,direction='rtl')
        d.rounded_rectangle([x-w/2-30,y-sz*0.8,x+w/2+30,y+sz*0.8],30,fill=col)
        d.text((x,y),t,font=f,fill='white',anchor='mm',direction='rtl')
    im.save(path)
cfg=json.load(open(B+'labels.json')) if os.path.exists(B+'labels.json') else {}
pill(B+'ov_hook.png',['واحد بس من الملايين!'],1450)
GX,BX=cfg.get('girl_x',780),cfg.get('boy_x',300); LY=cfg.get('label_y',520)
label(B+'ov_girl.png',[(GX,LY,'46XX  بنت',70,(220,70,130,235))])
label(B+'ov_boy.png',[(BX,LY,'46XY  ولد',70,(40,110,210,235))])
pill(B+'ov_same.png',['الاتنين = 46 كروموسوم'],1380,64,(20,120,70,230))
pill(B+'ov_dad.png',['الأب هو اللي بيحدد النوع'],1540,64,(25,45,120,230))
VF="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p"
def vidscene(name,src,dur,overlays):
    if os.path.exists(src):
        inp=f"-stream_loop -1 -i {src}"; spd=""
    else:
        inp=f"-f lavfi -i color=c=0x223344:s=1080x1920:r=30"; spd=""
    ins="".join(f" -loop 1 -i {o}" for o,_,_ in overlays)
    fc=f"[0:v]{VF},zoompan=z='min(1+on*0.0003,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[v0]"
    last="v0"
    for i,(o,a,b) in enumerate(overlays):
        fc+=f";[{last}][{i+1}:v]overlay=0:0:enable='between(t,{a},{b})'[v{i+1}]"; last=f"v{i+1}"
    run(f"ffmpeg -y {inp}{ins} -filter_complex \"{fc}\" -map [{last}] -t {dur} -an -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p {B}clips/{name}.mp4")
def paperscene(name,st,en,rev):
    lst=open(B+f'clips/{name}.txt','w')
    for i,t in enumerate(rev):
        nx=rev[i+1] if i+1<len(rev) else en
        lst.write(f"file '{B}frames/{name}_{i}.png'\nduration {nx-t:.3f}\n")
    lst.write(f"file '{B}frames/{name}_{len(rev)-1}.png'\n"); lst.close()
    dur=en-st; fr=int(dur*30)
    run(f"ffmpeg -y -f concat -safe 0 -i {B}clips/{name}.txt -vf \"fps=30,zoompan=z='1+0.04*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p\" -t {dur} -c:v libx264 -preset veryfast -crf 20 {B}clips/{name}.mp4")
for n,st,en,rev in S:
    dur=en-st
    if n=='s1': vidscene(n,B+'hook.mp4',dur,[(B+'ov_hook.png',1.2,dur)])
    elif n=='s5':
        o=lambda t:t-28.6
        vidscene(n,B+'sex_t.mp4',dur,[(B+'ov_girl.png',o(31.9),dur),(B+'ov_boy.png',o(34.1),dur),(B+'ov_same.png',o(36.4),dur),(B+'ov_dad.png',o(38.7),dur)])
    else: paperscene(n,st,en,rev)
open(B+'clips/all.txt','w').write("".join(f"file '{B}clips/{n}.mp4'\n" for n,*_ in S))
run(f"ffmpeg -y -f concat -safe 0 -i {B}clips/all.txt -c copy {B}video_noaudio.mp4")
# audio mix
pops=[t for n,st,en,rev in S if rev for t in rev[1:]]
whs=[st for n,st,en,rev in S if st>0]
ev=[('whoosh.wav',t-0.2,0.5) for t in whs]+[('pop.wav',t,0.6) for t in pops]+[('shimmer.wav',2.6,0.7),('shimmer.wav',31.9,0.4),('shimmer.wav',34.1,0.4),('shutter.wav',89.3,0.9),('whoosh.wav',0.0,0.6)]
ins="".join(f" -i {B}{f}" for f,_,_ in ev)
fc=f"[0:a]volume=1.0[vo];[1:a]volume=0.13[mu]"
mix=["[vo]","[mu]"]
for i,(f,t,v) in enumerate(ev):
    ms=int(max(t,0)*1000); fc+=f";[{i+2}:a]volume={v},adelay={ms}|{ms}[e{i}]"; mix.append(f"[e{i}]")
fc+=f";{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first[a]"
run(f"ffmpeg -y -i {B}voice_pad.wav -i {B}music.wav{ins} -filter_complex \"{fc}\" -map [a] -c:a pcm_s16le {B}mix.wav")
run(f"ffmpeg -y -i {B}video_noaudio.mp4 -i {B}mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest {B}final.mp4")
print('done')
