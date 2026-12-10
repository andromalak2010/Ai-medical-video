import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='/tmp/claude-0/s/768502224712/scratchpad/'
OUT=D+'ep2/frames/'; os.makedirs(OUT,exist_ok=True)
W,H=1080,1920
RQ=D+'fonts/ruqaa.ttf'; CA=D+'fonts/cairo.ttf'
INK=(25,45,120); RED=(200,30,40); GRN=(20,120,70); GRAY=(90,90,90)
def F(s,f=RQ): return ImageFont.truetype(f,s)
random.seed(3)
BG=Image.open(D+'ref/single.png').convert('RGB')
_bg=BG.copy(); _d=ImageDraw.Draw(_bg)
_d.rectangle([108,195,1032,1535],fill=(226,218,204))
for y in range(250,1530,64): _d.line([(108,y),(1032,y)],fill=(185,195,210),width=2)
_bg=_bg.filter(ImageFilter.GaussianBlur(0.6))
def paper(): return _bg.copy()
master=Image.open(D+'ref/av.png').convert('RGB')
av=master.crop((300,180,800,700)).resize((230,239))
mask=Image.new('L',av.size,0); ImageDraw.Draw(mask).rounded_rectangle([0,0,*av.size],40,fill=255)
def sticker(im):
    x,y=140,1275
    sh=Image.new('RGBA',(av.size[0]+20,av.size[1]+20),(0,0,0,0))
    ImageDraw.Draw(sh).rounded_rectangle([10,10,av.size[0]+10,av.size[1]+10],40,fill=(0,0,0,90))
    im.paste(sh.filter(ImageFilter.GaussianBlur(8)),(x-4,y+6),sh.filter(ImageFilter.GaussianBlur(8)))
    d=ImageDraw.Draw(im); d.rounded_rectangle([x-8,y-8,x+av.size[0]+8,y+av.size[1]+8],46,fill='white')
    im.paste(av,(x,y),mask)
    
def T(d,xy,s,size=78,fill=INK,f=RQ,anchor='rm'):
    d.text(xy,s,font=F(size,f),fill=fill,anchor=anchor,direction='rtl')
def title(d,s,color=RED):
    T(d,(990,290),s,86,color)
    w=d.textlength(s,font=F(86),direction='rtl')
    d.line([(990-w,345),(990,345)],fill=color,width=6)
def arrow(d,a,b,c=INK,w=6):
    d.line([a,b],fill=c,width=w); ang=math.atan2(b[1]-a[1],b[0]-a[0])
    for s in (2.6,-2.6): d.line([b,(b[0]+28*math.cos(ang+s),b[1]+28*math.sin(ang+s))],fill=c,width=w)
def sperm(d,x,y,s=1,c=INK):
    d.ellipse([x-18*s,y-12*s,x+18*s,y+12*s],outline=c,width=5,fill=(220,230,255))
    pts=[(x+18*s+i*4*s, y+10*s*math.sin(i/3)) for i in range(30)]
    d.line(pts,fill=c,width=4)
def egg(d,x,y,r,label=None):
    d.ellipse([x-r-18,y-r-18,x+r+18,y+r+18],outline=(240,170,60),width=6)
    d.ellipse([x-r,y-r,x+r,y+r],fill=(255,225,200),outline=RED,width=5)
    d.ellipse([x-r/3,y-r/3,x+r/3,y+r/3],fill=(240,160,140))
    if label: d.text((x,y),label,font=F(44,CA),fill=INK,anchor='mm')
def save(name,steps):
    # steps: list of functions cumulatively applied
    for i in range(len(steps)):
        im=paper(); d=ImageDraw.Draw(im)
        for f in steps[:i+1]: f(im,d)
        sticker(im); im.save(OUT+f'{name}_{i}.png')


def stick(d,x,y):
    d.rounded_rectangle([x,y,x+90,y+330],40,fill=(250,250,250),outline=INK,width=4)
    d.rounded_rectangle([x+20,y+90,x+70,y+190],10,fill=(235,235,240),outline=GRAY,width=3)
    d.line([(x+30,y+120),(x+60,y+120)],fill=(220,60,120),width=6); d.line([(x+30,y+155),(x+60,y+155)],fill=(220,60,120),width=6)
    d.ellipse([x+30,y+230,x+60,y+260],outline=GRAY,width=3)
def tube(d,x,y):
    d.rounded_rectangle([x,y,x+70,y+60],10,fill=(200,30,40))
    d.rounded_rectangle([x+5,y+55,x+65,y+320],30,fill=(250,250,250),outline=INK,width=4)
    d.rounded_rectangle([x+10,y+150,x+60,y+315],25,fill=(170,20,30))
def bars(d):
    y=560; d.rounded_rectangle([140,y,620,y+70],20,fill=(240,170,60)); d.rounded_rectangle([620,y,990,y+70],20,fill=(150,180,230))
    d.ellipse([600,y-10,640,y+80],fill=RED)
    T(d,(805,y+120),'قبل التبويض: بيتغير',44,INK,CA,'mm'); T(d,(380,y+175),'بعده: 14 يوم ثابتين',44,RED,CA,'mm')
    T(d,(620,y-50),'التبويض',44,RED,CA,'mm')
save('p1',[
 lambda im,d: (title(d,'فاكرين؟'),T(d,(990,470),'دورة 28 يوم',80,INK,CA),T(d,(990,590),': التبويض يوم 14',80,RED,CA)),
 lambda im,d: (T(d,(990,780),'طب لو الدورة:',70),T(d,(540,920),'22 ؟    35 ؟    40 ؟',90,RED,CA,'mm')),
])
save('p2',[
 lambda im,d: (title(d,'السر'),bars(d)),
 lambda im,d: (d.rounded_rectangle([140,840,990,1040],30,outline=GRN,width=7),T(d,(565,940),'التبويض = طول الدورة − 14',62,GRN,CA,'mm'),T(d,(990,1110),'(تقريبًا)',50,GRAY,CA)),
])
save('p3',[
 lambda im,d: title(d,'الإجابة'),
 lambda im,d: (T(d,(990,470),'دورة 22 : التبويض يوم 8',66,INK,CA)),
 lambda im,d: (T(d,(990,620),'دورة 35 : التبويض يوم 21',66,INK,CA)),
 lambda im,d: (T(d,(990,770),'دورة 40 : التبويض يوم 26',66,INK,CA)),
])
save('p4',[
 lambda im,d: (title(d,'الطبيعي كام يوم؟'),T(d,(990,450),'حسب ACOG',60,GRAY,CA)),
 lambda im,d: (T(d,(540,620),'21 – 45 يوم',120,RED,CA,'mm'),T(d,(990,780),'في البنات في أول 3 سنين',62,INK,CA),T(d,(990,860),'بعد أول دورة (البلوغ)',62,INK,CA)),
 lambda im,d: (d.rounded_rectangle([140,960,990,1140],30,fill=(255,235,235),outline=RED,width=5),T(d,(565,1010),'أطول من كده أو مش منتظمة؟',54,RED,CA,'mm'),T(d,(565,1090),'اكشفي',64,RED,CA,'mm')),
])
save('p5',[
 lambda im,d: (title(d,'تحليل الحمل'),T(d,(990,450),'hCG = هرمون الحمل',66,INK,CA)),
 lambda im,d: T(d,(990,560),'بيبدأ يتفرز مع الانغراس',60,GRN,CA),
 lambda im,d: (tube(d,160,660),T(d,(990,760),'في الدم:',64,RED,CA),T(d,(990,850),'بعد 8 – 11 يوم',56,INK,CA),T(d,(990,930),'من الإخصاب',56,INK,CA)),
 lambda im,d: (stick(d,280,680),T(d,(990,1040),'تحليل البيت:',64,RED,CA),T(d,(990,1120),'بعد ~ أسبوعين',56,INK,CA),T(d,(990,1200),'= أول يوم تأخير الدورة',56,GRN,CA)),
])
def summ(im,d):
    title(d,'الملخص',RED)
    L=[('التبويض = طول الدورة − 14 (تقريبًا)',GRN),('دورة 22 : التبويض يوم 8',INK),('دورة 28 : التبويض يوم 14',INK),('دورة 35 : التبويض يوم 21',INK),('دورة 40 : التبويض يوم 26',INK),
       ('الطبيعي 21–45 يوم (أول 3 سنين)',RED),('تحليل الدم: بعد 8–11 يوم',INK),('تحليل البيت: من أول يوم تأخير',INK),('سلبي بدري؟ عيديه بعد 2–3 أيام',GRN)]
    for i,(t,c) in enumerate(L): T(d,(990,420+i*92),'• '+t,48,c,CA)
def shot(im,d):
    d.rounded_rectangle([420,1290,1000,1420],30,fill=RED)
    d.text((710,1355),'خد سكرين شوت',font=F(60,CA),fill='white',anchor='mm',direction='rtl')
    T(d,(990,1480),'وابعتها لصاحبك',50,INK,CA)
save('s9',[summ,shot])
print('ok')
