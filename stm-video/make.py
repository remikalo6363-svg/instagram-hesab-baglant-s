import glob,math,subprocess,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D=glob.glob('/tmp/claude-0/-home-user/*/images')[0]
W,H,FPS=1080,1920,30; PY,PH=330,1100
Y=(255,214,10);K=(16,16,16);WH=(255,255,255)
F=lambda s,w='Bold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def fit(t,s,mx,w='ExtraBold'):
    while F(s,w).getlength(t)>mx:s-=2
    return F(s,w)
# foto, baslik, alt yazi, pencere bas/son (0-1 yatay ya da dikey), kirpma
S=[(17,'GENİŞ SALON','Alt kat 3+1',(.30,1),None),(3,'AYDINLIK YAŞAM ALANI','Alt kat 3+1',(1,.1),None),
(7,'YENİLENEN MUTFAK','1. mutfak',(0,.9),None),(5,'YATAK ODASI','Alt kat',(0,.9),None),
(8,'FERAH ODALAR','Alt kat',(.1,1),None),(9,'YENİLENEN BANYO','1. banyo',(0,0),(0,530,1040,1600)),
(2,'GİRİŞ HOLÜ','Gömme portmanto ve çamaşır bölmesi',(0,0),(0,0,1180,1200)),
(14,'ÜST KATTA 2. SALON','Üst kat 2+1',(0,1),None),(16,'2. MUTFAK','Üst kat 2+1',(.2,1),None),
(13,'2. BANYO','Üst kat 2+1',(.2,1),None),(19,'KAPALI ÖN TERAS','Mutfak tezgâhı ve lavabo',(0,1),None),
(18,'AÇIK MANZARA','Ön teras',(.1,.6),None),(11,'ARKA TERAS','Mangal, fırın, su deposu, hidrofor',(0,.8),None)]
def text(d,x,y,t,f,c,a='mm'):d.text((x,y),t,font=f,fill=c,anchor=a)
def frame_base(im):
    s=max(W/im.width,H/im.height)
    b=im.resize((int(im.width*s)+1,int(im.height*s)+1)).crop((0,0,W,H)).filter(ImageFilter.GaussianBlur(45))
    b=ImageEnhance.Brightness(b).enhance(.28);d=ImageDraw.Draw(b)
    text(d,60,215,'STM EMLAK',F(62,'ExtraBold'),Y,'lm')
    text(d,60,275,'SATILIK 5+2 DUBLEKS',F(32,'SemiBold'),WH,'lm')
    d.rounded_rectangle((690,185,1020,285),20,fill=(22,140,70))
    text(d,855,235,'EİDS ONAYLI',F(42,'ExtraBold'),WH)
    return b
class Slide:
    def __init__(s,n,t,sub,p,crop):
        im=Image.open(f'{D}/{n}.jpg').convert('RGB');s.base=frame_base(im)
        s.im=im.crop(crop) if crop else im;s.p=p
        d=ImageDraw.Draw(s.base)
        text(d,60,1490,t,fit(t,70,860),WH,'lm');d.rectangle((60,1540,200,1548),fill=Y)
        text(d,60,1590,sub,fit(sub,42,860,'SemiBold'),Y,'lm')
    def at(s,u):
        w,h=s.im.size;z=1-.05*u;r=W/PH
        cw,ch=(h*r,h) if w/h>r else (w,w/r)
        cw*=z;ch*=z;q=s.p[0]+(s.p[1]-s.p[0])*(u*u*(3-2*u))
        fx,fy=(q,.5) if w/h>r else (.5,q)
        if s.p==(0,0):fx=0
        x=(w-cw)*fx;y=(h-ch)*fy
        o=s.base.copy();o.paste(s.im.resize((W,PH),Image.BICUBIC,box=(x,y,x+cw,y+ch)),(0,PY));return o
class Card:
    def __init__(s,n,lines,dark=.33):
        im=Image.open(f'{D}/{n}.jpg').convert('RGB');sc=H/im.height
        im=im.resize((int(im.width*sc),H));x=int((im.width-W)*.6)
        s.b=ImageEnhance.Brightness(im.crop((x,0,x+W,H))).enhance(dark).filter(ImageFilter.GaussianBlur(5))
        d=ImageDraw.Draw(s.b)
        for y,t,sz,c,box in lines:
            f=fit(t,sz,880);
            if box:
                l=f.getlength(t)/2;d.rounded_rectangle((540-l-40,y-sz*.85,540+l+40,y+sz*.85),24,fill=box)
            text(d,540,y,t,f,c)
    def at(s,u):
        z=1-.03*u;w,h=W*z,H*z
        return s.b.resize((W,H),Image.BICUBIC,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
G=(22,140,70)
items=[(Card(3,[(500,'STM EMLAK',60,Y,None),(690,'TEK DAİRE,',120,WH,None),(830,'İKİ EV GİBİ',120,WH,None),(1010,'SATILIK 5+2 DUBLEKS',64,K,Y),(1150,'290 m² brüt  •  270 m² net',52,WH,None),(1280,'EİDS ONAYLI',50,WH,G)]),3.2)]
items+=[(Slide(*x),2.6) for x in S]
items+=[(Card(19,[(480,'İKİ AYRI GİRİŞ',84,Y,None),(620,'2 mutfak  •  2 banyo  •  2 WC',54,WH,None),(730,'Dış cephe ve çatı yenilendi',54,WH,None),(840,'Asansörlü ve bakımlı bina',54,WH,None),(950,'Otopark alanı ve kamelya',54,WH,None),(1090,'Tek ev ya da iki ayrı ev gibi',54,K,Y)]),3.6),
(Card(14,[(440,'STM EMLAK',90,Y,None),(570,'Detaylı bilgi ve yerinde sunum',48,WH,None),(740,'Nuri DAĞ',84,WH,None),(900,'0544 225 27 63',92,K,Y),(1080,'0536 564 62 16',92,K,Y),(1270,'EİDS ONAYLI İLAN',58,WH,G)]),5)]
X=.35;st=[];t=0
for _,d in items:st.append(t);t+=d-X
T=t+X;N=int(T*FPS)
# ozgun sentez muzik
sr=44100;n=int(T*sr);a=np.zeros(n+sr*4);bt=60/96;ch=[(220,261.63,329.63),(174.61,220,261.63),(130.81*2,329.63,392),(196,246.94,293.66)]
def add(at,f,l,v,dec):
    i=int(at*sr);m=int(l*sr)
    if i>=n:return
    q=np.arange(m)/sr;e=np.minimum(q/.01,1)*np.exp(-q*dec)*np.minimum((l-q)/.05,1)
    s=(np.sin(2*np.pi*f*q)+.35*np.sin(4*np.pi*f*q)+.1*np.sin(6*np.pi*f*q))*e*v;a[i:i+m]+=s[:len(a)-i]
b=0
while b*bt<T:
    c=ch[(b//4)%4]
    if b%4==0:
        for f in c:add(b*bt,f/1,bt*4+.4,.10,.5)
    add(b*bt,c[0]/2,bt,.28 if b%2==0 else .12,3)
    for k in(0,1):add((b+k/2)*bt,c[(b*2+k)%3]*2,1.2,.13,4)
    i=int(b*bt*sr);q=np.arange(int(.18*sr))/sr
    if b%2==0 and i<n:a[i:i+len(q)]+=.4*np.sin(2*np.pi*(48*q+5*(1-np.exp(-q*30))))*np.exp(-q*18)
    b+=1
a=a[:n];fo=2*sr;a[-fo:]*=np.linspace(1,0,fo);a=a/abs(a).max()*.7
with wave.open('m.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32767).astype('<i2').tobytes())
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','m.wav','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-ac','2','-b:a','160k','-movflags','+faststart','-shortest','stm-emlak-dubleks.mp4'],stdin=subprocess.PIPE)
for k in range(N):
    t=k/FPS;i=max(j for j in range(len(st)) if st[j]<=t);it,d=items[i];o=it.at(min((t-st[i])/d,1))
    if i and t-st[i]<X:
        pi,pd=items[i-1];o=Image.blend(pi.at(min((t-st[i-1])/pd,1)),o,(t-st[i])/X)
    p.stdin.write(o.tobytes())
p.stdin.close();print(p.wait(),T)
