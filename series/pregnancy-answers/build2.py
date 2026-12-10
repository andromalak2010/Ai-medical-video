import subprocess, os, json
from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-0/s/768502224712/scratchpad/'; B=D+'ep2/'; os.makedirs(B+'clips',exist_ok=True)
CA=D+'fonts/cairo.ttf'; RQ=D+'fonts/ruqaa.ttf'
def run(c): subprocess.run(c,shell=True,check=True,stderr=subprocess.DEVNULL)
# scene: (name, start, end, [reveal times])
S=[('hook',0,5.0,None),
   ('p1',5.0,9.9,[5.0,6.6]),
   ('p2',9.9,19.0,[9.9,15.7]),
   ('p3',19.0,27.6,[19.0,19.7,22.8,25.2]),
   ('p4',27.6,38.0,[27.6,30.2,35.4]),
   ('p5',38.0,51.21,[38.0,40.0,44.2,47.1]),
   ('sandy',51.21,64.26,None),
   ('s9',64.26,66.7,[64.26,64.6]),
   ('outro',66.7,72.8,None)]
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
pill(B+'ov_q.png',['مين جاوب صح؟'],1450)
pill(B+'ov_s1.png',['تحليل دم: بيتا hCG'],1250,64,(200,30,40,230))
pill(B+'ov_s2.png',['أي معمل ← عينة من الدراع'.replace(' ← ',' : ')],1380,56,(25,45,120,230))
pill(B+'ov_s3.png',['النتيجة غالبًا نفس اليوم'],1500,56,(20,120,70,230))
pill(B+'ov_s4.png',['سلبي بدري؟ عيديه بعد 2–3 أيام'],1250,56,(200,30,40,230))
pill(B+'ov_o1.png',['قولّي في الكومنتات: الفيديو الجاي عن إيه؟'],1300,48,(20,120,70,230))
pill(B+'ov_o2.png',['انتظروا: تسمم الحمل'],1420,60,(200,30,40,230))
pill(B+'ov_o3.png',['Dr.Andro Malak'],1560,64,(25,45,120,230))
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
    if n=='hook': vidscene(n,B+'hook.mp4',dur,[(B+'ov_q.png',0.4,dur)])
    elif n=='sandy':
        vidscene(n,B+'sandy.mp4',dur,[(B+'ov_s1.png',0.3,4.5),(B+'ov_s2.png',4.5,dur-3.5),(B+'ov_s3.png',7.0,dur-3.5),(B+'ov_s4.png',dur-3.5,dur)])
    elif n=='outro':
        vidscene(n,B+'outro.mp4',dur,[(B+'ov_o1.png',0.1,2.6),(B+'ov_o2.png',2.6,dur),(B+'ov_o3.png',2.6,dur)])
    else: paperscene(n,st,en,rev)
open(B+'clips/all.txt','w').write("".join(f"file '{B}clips/{n}.mp4'\n" for n,*_ in S))
run(f"ffmpeg -y -f concat -safe 0 -i {B}clips/all.txt -c copy {B}video_noaudio.mp4")
# audio mix
pops=[t for n,st,en,rev in S if rev for t in rev[1:]]
whs=[st for n,st,en,rev in S if st>0]
ev=[('whoosh.wav',t-0.2,0.5) for t in whs]+[('pop.wav',t,0.6) for t in pops]+[('shimmer.wav',0.4,0.6),('shimmer.wav',19.7,0.4),('shutter.wav',64.6,0.9),('whoosh.wav',0.0,0.6)]
ins="".join(f" -i {B}{f}" for f,_,_ in ev)
fc=f"[0:a]volume=1.0[vo];[1:a]volume=0.13[mu]"
mix=["[vo]","[mu]"]
for i,(f,t,v) in enumerate(ev):
    ms=int(max(t,0)*1000); fc+=f";[{i+2}:a]volume={v},adelay={ms}|{ms}[e{i}]"; mix.append(f"[e{i}]")
fc+=f";{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first[a]"
run(f"ffmpeg -y -i {B}voice_pad.wav -i {B}music.wav{ins} -filter_complex \"{fc}\" -map [a] -c:a pcm_s16le {B}mix.wav")
run(f"ffmpeg -y -i {B}video_noaudio.mp4 -i {B}mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest {B}final.mp4")
print('done')
