import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='/tmp/claude-0/s/768502224712/scratchpad/'
OUT=D+'build/frames/'; os.makedirs(OUT,exist_ok=True)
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

# S2 pregnancy
save('s2',[
 lambda im,d: title(d,'يعني إيه حمل؟'),
 lambda im,d: (sperm(d,330,560,2.2),arrow(d,(480,560),(600,560)),egg(d,760,560,110)),
 lambda im,d: (T(d,(990,800),'حيوان منوي + بويضة',84),T(d,(990,920),'= إخصاب ✓'.replace('✓',''),84,RED)),
 lambda im,d: (T(d,(990,1060),'وتتكوّن أول خلية',80),T(d,(990,1160),'في الجنين (Zygote)',72,GRN)),
])
# S3 sperm
save('s3',[
 lambda im,d: (title(d,'الحيوان المنوي'),sperm(d,250,500,2.5)),
 lambda im,d: T(d,(990,450),'أكتر من ٣٩ مليون',86,RED),
 lambda im,d: (T(d,(990,560),'في القذفة الواحدة (الطبيعي)',62),T(d,(990,650),'وممكن مئات الملايين',62,GRAY)),
 lambda im,d: (T(d,(990,800),'٢٣ كروموسوم',90),T(d,(990,920),'X أو Y',96,RED)),
 lambda im,d: (T(d,(990,1100),'بيعيش لحد ٥ أيام',84,GRN)),
])
# S4 egg
save('s4',[
 lambda im,d: (title(d,'البويضة'),egg(d,300,560,140,'23,X')),
 lambda im,d: T(d,(990,470),'واحدة بس كل شهر',76),
 lambda im,d: (T(d,(990,800),'٢٣ كروموسوم',90),T(d,(990,920),'دايمًا X',96,RED)),
 lambda im,d: (T(d,(990,1090),'بتعيش ١٢ - ٢٤ ساعة بس!',76,GRN)),
])
# S6 journey + day14
def uter(im,d):
    # simple uterus diagram
    cx=540; d.line([(cx-60,1250),(cx-60,1130)],fill=INK,width=6); d.line([(cx+60,1250),(cx+60,1130)],fill=INK,width=6)
    d.polygon([(cx-60,1130),(cx-200,800),(cx+200,800),(cx+60,1130)],outline=INK,width=6) if False else None
    d.line([(cx-60,1130),(cx-200,820),(cx+200,820),(cx+60,1130)],fill=INK,width=6)
    d.line([(cx-200,820),(cx-330,760),(cx-400,800)],fill=INK,width=6)
    d.line([(cx+200,820),(cx+330,760),(cx+400,800)],fill=INK,width=6)
    d.ellipse([cx-470,790,cx-390,850],outline=INK,width=5); d.ellipse([cx+390,790,cx+470,850],outline=INK,width=5)
def path1(im,d):
    uter(im,d); T(d,(780,1220),'عنق الرحم',56,RED,anchor='lm')
def path2(im,d):
    arrow(d,(540,1240),(540,960),RED); T(d,(600,980),'الرحم',56,RED,anchor='lm')
def path3(im,d):
    arrow(d,(560,900),(820,790),RED); T(d,(990,700),'قناة فالوب',56,RED)
    d.ellipse([835,755,875,795],fill=(240,170,60)); T(d,(990,640),'هنا الإخصاب',52,GRN)
def path3(im,d):
    arrow(d,(560,900),(820,790),RED); T(d,(990,700),'قناة فالوب',56,RED)
def amp(im,d):
    d.ellipse([835,755,875,795],fill=(240,170,60)); T(d,(990,630),'الأمبولة = مكان الإخصاب',52,GRN)
save('c',[
 lambda im,d: title(d,'الدورة الشهرية'),
 lambda im,d: (T(d,(990,470),'بتبدأ من',76),T(d,(990,580),'أول يوم نزول الدم',90,RED)),
 lambda im,d: (d.rounded_rectangle([340,720,740,1020],30,outline=RED,width=7),T(d,(540,790),'التبويض',60,anchor='mm'),T(d,(540,900),'يوم 14',110,RED,CA,'mm'),T(d,(540,1090),'لو الدورة ٢٨ يوم',66,anchor='mm')),
])
save('s6',[
 lambda im,d: title(d,'رحلة الحيوان المنوي'),
 path1, path2, path3, amp,
])
# S7 division
def cells(d,n,x,y,r):
    import math
    if n==1: d.ellipse([x-r,y-r,x+r,y+r],fill=(255,225,200),outline=INK,width=5);return
    k=int(math.ceil(math.sqrt(n))); rr=r/k*1.1
    d.ellipse([x-r-10,y-r-10,x+r+10,y+r+10],outline=(240,170,60),width=4)
    idx=0
    for i in range(k):
        for j in range(k):
            if idx<n:
                cx=x-r+rr+j*(2*r-2*rr)/(max(k-1,1)); cy=y-r+rr+i*(2*r-2*rr)/(max(k-1,1))
                d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],fill=(255,225,200),outline=INK,width=4); idx+=1
save('s7',[
 lambda im,d: title(d,'انقسام الخلايا'),
 lambda im,d: (cells(d,1,880,480,70),T(d,(880,600),'1',50,anchor='mm',f=CA)),
 lambda im,d: (arrow(d,(790,480),(720,480)),cells(d,2,630,480,70),T(d,(630,600),'2',50,anchor='mm',f=CA)),
 lambda im,d: (arrow(d,(540,480),(470,480)),cells(d,4,380,480,70),T(d,(380,600),'4',50,anchor='mm',f=CA)),
 lambda im,d: (arrow(d,(380,620),(380,700)),cells(d,8,380,800,80),T(d,(380,930),'8',50,anchor='mm',f=CA)),
 lambda im,d: (T(d,(990,1040),'بعد حوالي أسبوع بتنغرس',70),T(d,(990,1140),'في سقف الرحم (فوق)',80,RED)),
 lambda im,d: (T(d,(990,1260),'ليه فوق؟ عشان الرحم',62,GRN),T(d,(990,1340),'يتمدد ويكبر مع الطفل',62,GRN)),
])
# S8 dating
def bar(d,x0,x1,y,c,t):
    d.rounded_rectangle([x0,y,x1,y+50],20,fill=c); 
save('s8',[
 lambda im,d: title(d,'إزاي نحسب مدة الحمل؟'),
 lambda im,d: (T(d,(990,420),'٤٠ أسبوع',110,RED)),
 lambda im,d: (T(d,(990,560),'من أول يوم نزول دم',70),T(d,(990,650),'في آخر دورة (LMP)',62,GRAY)),
 lambda im,d: (T(d,(990,790),'مثال:',64,GRN),T(d,(990,880),'الدم نزل يوم ١٢ وخلص يوم ١٧',58),
               d.rounded_rectangle([560,950,860,1010],25,fill=(220,60,60)),T(d,(710,980),'من ١٢ لـ ١٧',46,(255,255,255),anchor='mm'),
               T(d,(520,980),'الشهر اللي بعده: مفيش دم ✗'.replace(' ✗',''),46,GRAY),
               T(d,(990,1110),'يبقى الحمل بيتحسب من يوم ١٢',62,RED)),
])
save('s8b',[
 lambda im,d: (title(d,'ميعاد الولادة'),d.rounded_rectangle([140,440,990,880],30,outline=GRN,width=6),
               T(d,(950,520),'+ ٧ أيام',86),T(d,(950,660),'− ٣ شهور',86),T(d,(950,800),'+ سنة',86)),
])
save('q',[
 lambda im,d: (title(d,'سؤال ليك',INK),T(d,(990,430),'لو دورتك:',70),
               T(d,(540,550),'٢٢ يوم ؟   ٣٥ يوم ؟   ٤٠ يوم ؟',66,RED,anchor='mm'),
               T(d,(990,680),'التبويض هيبقى إمتى؟',78)),
 lambda im,d: T(d,(990,800),'✍ اكتب إجابتك في الكومنتات'.replace('✍ ',''),60,GRN),
 lambda im,d: (d.rounded_rectangle([140,860,1000,970],30,fill=GRN),d.text((570,915),'تابعني عشان تعرف الإجابة في الفيديو الجاي',font=F(36,CA),fill='white',anchor='mm',direction='rtl')),
 lambda im,d: (d.line([(160,1010),(990,1010)],fill=GRAY,width=3),T(d,(990,1080),'وسؤال كمان:',64,RED),T(d,(990,1170),'تحليل الحمل في البيت',66),T(d,(990,1250),'بيبان إيجابي بعد كام يوم؟',66)),
 lambda im,d: T(d,(990,1330),'قولّي في الكومنتات 👇'.replace(' 👇',''),60,GRN),
])
def summ(im,d):
    title(d,'الملخص',RED)
    L=[('الحمل = حيوان منوي + بويضة',INK),('المنوي: 23 (X أو Y) و +39 مليون',INK),('البويضة: 23 (دايمًا X)',INK),
       ('46XX بنت  |  46XY ولد',RED),('الدورة بتبدأ من أول يوم دم',INK),('التبويض: يوم 14 (لو الدورة 28)',INK),('الإخصاب: في أمبولة قناة فالوب',INK),
       ('الانغراس: سقف الرحم بعد ~ أسبوع',INK),('الحمل 40 أسبوع من آخر دورة',GRN),('الولادة: +7 أيام −3 شهور +سنة',GRN)]
    for i,(t,c) in enumerate(L): T(d,(990,410+i*86),'• '+t,48,c,CA)
def shot(im,d):
    d.rounded_rectangle([420,1290,1000,1420],30,fill=RED)
    d.text((710,1355),'خد سكرين شوت',font=F(60,CA),fill='white',anchor='mm',direction='rtl')
    T(d,(990,1480),'وابعتها لصاحبك',50,INK,CA)
save('s9',[summ,shot])
save('s10',[
 lambda im,d: (T(d,(540,420),'الفيديو الجاي',90,INK,anchor='mm'),T(d,(540,580),'تسمم الحمل',120,RED,anchor='mm'),T(d,(540,720),'Preeclampsia',80,GRN,CA,'mm')),
 lambda im,d: (T(d,(540,950),'Dr.Andro Malak',90,INK,CA,'mm'),T(d,(540,1080),'تابعني عشان تعرف أكتر',62,INK,CA,'mm')),
])
print('ok')
