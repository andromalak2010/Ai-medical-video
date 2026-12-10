import subprocess, os, json
from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-0/s/768502224712/scratchpad/'; B=D+'build/'; os.makedirs(B+'clips',exist_ok=True)
CA=D+'fonts/cairo.ttf'; RQ=D+'fonts/ruqaa.ttf'
def run(c): subprocess.run(c,shell=True,check=True,stderr=subprocess.DEVNULL)
# scene: (name, start, end, [reveal times])
S=[('s1',0,3.84,None),
   ('s2',3.84,9.9,[3.84,5.4,6.5,7.6]),
   ('s3',9.9,22.4,[9.9,11.6,12.8,16.0,19.6]),
   ('s4',22.4,29.9,[22.4,23.1,24.7,27.0]),
   ('s5',29.9,42.2,None),
   ('c',42.2,48.4,[42.2,43.2,45.2]),
   ('q',48.4,62.9,[48.4,53.5,55.0,57.0,61.4]),
   ('s6',62.9,72.5,[62.9,65.0,66.8,68.5,69.9]),
   ('s7',72.5,84.6,[72.5,72.9,74.3,75.2,75.9,78.8,81.6]),
   ('s8',84.6,95.1,[84.6,85.3,86.5,89.2]),
   ('s8b',95.1,99.7,[95.1]),
   ('s9',99.7,102.0,[99.7,100.1]),
   ('s10',102.0,107.8,[102.0,104.9])]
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
        o=lambda t:t-29.9
        vidscene(n,B+'sex_t.mp4',dur,[(B+'ov_girl.png',o(33.4),dur),(B+'ov_boy.png',o(35.5),dur),(B+'ov_same.png',o(38.2),dur),(B+'ov_dad.png',o(40.4),dur)])
    else: paperscene(n,st,en,rev)
open(B+'clips/all.txt','w').write("".join(f"file '{B}clips/{n}.mp4'\n" for n,*_ in S))
run(f"ffmpeg -y -f concat -safe 0 -i {B}clips/all.txt -c copy {B}video_noaudio.mp4")
# audio mix
pops=[t for n,st,en,rev in S if rev for t in rev[1:]]
whs=[st for n,st,en,rev in S if st>0]
ev=[('whoosh.wav',t-0.2,0.5) for t in whs]+[('pop.wav',t,0.6) for t in pops]+[('shimmer.wav',2.8,0.7),('shimmer.wav',33.4,0.4),('shimmer.wav',35.5,0.4),('shutter.wav',100.1,0.9),('whoosh.wav',0.0,0.6)]
ins="".join(f" -i {B}{f}" for f,_,_ in ev)
fc=f"[0:a]volume=1.0[vo];[1:a]volume=0.13[mu]"
mix=["[vo]","[mu]"]
for i,(f,t,v) in enumerate(ev):
    ms=int(max(t,0)*1000); fc+=f";[{i+2}:a]volume={v},adelay={ms}|{ms}[e{i}]"; mix.append(f"[e{i}]")
fc+=f";{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first[a]"
run(f"ffmpeg -y -i {B}voice_pad.wav -i {B}music.wav{ins} -filter_complex \"{fc}\" -map [a] -c:a pcm_s16le {B}mix.wav")
run(f"ffmpeg -y -i {B}video_noaudio.mp4 -i {B}mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest {B}final.mp4")
print('done')
