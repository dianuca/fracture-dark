# The building across the street: every window lit, somebody in each. A second picture has them looking back, one hand up.
from PIL import Image,ImageDraw,ImageFilter
import random,math,numpy as np
W,H,C,RW=2048,1536,9,6; R=random.Random(11)
def sil(d,x,y,h,pose,col,flip=1):
    s=lambda a,b:(x+a*h*flip,y-b*h); r=h*.066
    L=lambda p,w:(d.line([s(*q) for q in p],fill=col,width=max(2,int(w*h)),joint='curve'),[d.ellipse([s(*q)[0]-w*h/2,s(*q)[1]-w*h/2,s(*q)[0]+w*h/2,s(*q)[1]+w*h/2],fill=col) for q in p])
    def head(a,b,k=1.): q=s(a,b); d.ellipse([q[0]-r*k,q[1]-r*1.2*k,q[0]+r*k,q[1]+r*1.2*k],fill=col)
    if pose=='wave': L([(-.05,0),(-.055,.45)],.075); L([(.05,0),(.055,.45)],.075); L([(0,.48),(0,.76)],.19); L([(0,.8),(0,.88)],.06); head(0,.94); L([(-.10,.78),(-.15,.60),(-.14,.46)],.05); L([(.10,.78),(.20,.86),(.19,1.05)],.05)
    if pose=='stand': L([(-.05,0),(-.055,.45)],.075); L([(.05,0),(.055,.45)],.075); L([(0,.48),(0,.76)],.19); L([(0,.8),(0,.88)],.06); head(0,.94); L([(-.10,.78),(-.13,.60),(-.02,.52)],.05); L([(.10,.78),(.15,.60),(.24,.56)],.05)
    if pose=='sit': L([(0,.28),(-.02,.58)],.18); L([(0,.27),(.22,.28)],.09); L([(.22,.28),(.22,0)],.065); L([(-.02,.6),(0,.70)],.06); head(.01,.77); L([(0,.60),(.10,.46),(.24,.47)],.05)
    if pose=='hug': L([(-.05,0),(-.05,.45)],.075); L([(.03,0),(.03,.45)],.075); L([(0,.48),(.02,.76)],.18); head(.03,.94); L([(.06,.77),(.20,.72),(.26,.64)],.055)
    if pose=='kid': L([(-.07,0),(-.05,.36)],.10); L([(.07,.02),(.05,.36)],.10); L([(0,.40),(0,.66)],.22); head(0,.86,1.7); L([(-.10,.66),(-.27,.86)],.07); L([(.10,.66),(.27,.88)],.07)
def paint(back):
    im=Image.new('RGB',(W,H),(9,12,18)); d=ImageDraw.Draw(im); n=np.random.default_rng(2)
    for i in range(0,H,12): d.line([(0,i),(W,i)],fill=(11,14,20))
    cw,ch=W/C,H/RW; R.seed(11); order=['table','dance','cook','sofa','kids','cake','read','hug','baby','piano','two','cat']; k=0
    for r in range(RW):
        d.rectangle([0,int(r*ch)+ch*.965,W,int(r*ch)+ch],fill=(16,20,27))
        for c in range(C):
            x0,y0=c*cw+cw*.17,r*ch+ch*.16; w,h=cw*.66,ch*.66; hue=R.choice([(255,190,110),(255,205,140),(250,170,90),(255,214,160),(235,196,150)]); f=R.uniform(.62,1.0); mode=order[(k*5+r)%12]; k+=1
            tile=Image.new('RGB',(int(w),int(h))); t=ImageDraw.Draw(tile); A=np.zeros((int(h),int(w),3),np.float32); yy,xx=np.mgrid[0:int(h),0:int(w)]; lx,ly=w*R.uniform(.3,.7),h*.12; g=np.exp(-((xx-lx)**2+(yy-ly)**2)/(w*w*.34)); A[:]=np.array(hue)*f*.50; A+=g[...,None]*np.array(hue)*.55*f; tile=Image.fromarray(np.clip(A,0,255).astype(np.uint8)); t=ImageDraw.Draw(tile); dk=(30,18,12); fl=h*1.02
            t.line([(lx,0),(lx,ly)],fill=(70,48,30),width=2); t.polygon([(lx-13,ly+10),(lx+13,ly+10),(lx+6,ly),(lx-6,ly)],fill=(255,240,205)); 
            if R.random()<.5: t.rectangle([w*.70,h*.22,w*.90,h*.42],outline=(120,80,50),width=3)
            H1=h*.80
            if back:
                m={'kids':2,'cat':1,'read':1,'cook':1,'piano':1}.get(mode,2)
                for q in range(m): sil(t,w*(.5 if m==1 else .32+.36*q),fl,H1*(1 if not(mode in('kids','baby','cake') and q) else .62),'wave' if not(mode=='kids' and q) else 'kid',dk,1 if q else -1)
            elif mode=='table': t.rectangle([w*.24,h*.66,w*.76,h*.69],fill=dk); t.line([(w*.3,h*.68),(w*.3,h)],fill=dk,width=4); t.line([(w*.7,h*.68),(w*.7,h)],fill=dk,width=4); sil(t,w*.16,fl,H1*.95,'sit',dk); sil(t,w*.84,fl,H1*.95,'sit',dk,-1); sil(t,w*.52,h*.90,H1*.62,'sit',dk)
            elif mode=='dance': sil(t,w*.40,fl,H1,'hug',dk); sil(t,w*.62,fl,H1*.93,'hug',dk,-1)
            elif mode=='cook': sil(t,w*.42,fl,H1,'stand',dk); t.rectangle([w*.6,h*.62,w,h],fill=dk); t.rectangle([w*.68,h*.54,w*.80,h*.62],fill=dk)
            elif mode=='sofa': t.rounded_rectangle([w*.10,h*.62,w*.74,h],12,fill=dk); sil(t,w*.30,h*.98,H1*.9,'sit',dk); sil(t,w*.50,h*.98,H1*.86,'sit',dk); t.rectangle([w*.84,h*.55,w*.99,h*.78],fill=(150,190,235))
            elif mode=='kids': sil(t,w*.30,h*.90,H1*.55,'kid',dk); sil(t,w*.62,fl,H1*.62,'kid',dk)
            elif mode=='cake': t.rectangle([w*.30,h*.70,w*.78,h*.73],fill=dk); t.rectangle([w*.46,h*.62,w*.62,h*.70],fill=(150,90,70)); [t.line([(w*(.49+.05*z),h*.57),(w*(.49+.05*z),h*.62)],fill=(255,245,200),width=3) for z in range(3)]; sil(t,w*.18,fl,H1*.98,'stand',dk); sil(t,w*.88,fl,H1*.6,'kid',dk)
            elif mode=='read': t.rounded_rectangle([w*.34,h*.46,w*.52,h],10,fill=dk); sil(t,w*.46,fl,H1*.95,'sit',dk); t.polygon([(w*.60,h*.50),(w*.70,h*.46),(w*.72,h*.56),(w*.62,h*.60)],fill=(240,225,195))
            elif mode=='hug': sil(t,w*.45,fl,H1,'hug',dk); sil(t,w*.60,fl,H1*.96,'hug',dk,-1)
            elif mode=='baby': sil(t,w*.48,fl,H1,'stand',dk); t.ellipse([w*.56,h*.46,w*.74,h*.58],fill=dk)
            elif mode=='piano': t.rectangle([w*.60,h*.42,w*.92,h],fill=dk); t.rectangle([w*.50,h*.64,w*.62,h*.68],fill=dk); sil(t,w*.32,fl,H1*.95,'sit',dk)
            elif mode=='two': sil(t,w*.30,fl,H1,'stand',dk); sil(t,w*.70,fl,H1*.92,'stand',dk,-1)
            else: sil(t,w*.36,fl,H1*.95,'sit',dk); t.ellipse([w*.66,h*.84,w*.84,h*.99],fill=dk); t.ellipse([w*.78,h*.76,w*.88,h*.87],fill=dk)
            t.rectangle([0,0,w*(.10 if R.random()<.6 else .04),h],fill=(110,70,46)); t.rectangle([w*(.90 if R.random()<.6 else .96),0,w,h],fill=(110,70,46)); t.line([(w*.5,0),(w*.5,h)],fill=(26,24,26),width=5)
            im.paste(tile,(int(x0),int(y0))); d.rectangle([x0-5,y0-5,x0+w+5,y0+h+5],outline=(30,35,44),width=5); d.rectangle([x0-12,y0+h+4,x0+w+12,y0+h+12],fill=(38,44,54))
    b=np.array(im.filter(ImageFilter.GaussianBlur(26))).astype(np.float32); a=np.array(im).astype(np.float32)+b*.16+n.normal(0,1.2,(H,W,1)); return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
A='/home/claude/dark/site/assets/'; paint(0).save(A+'street.webp',quality=84); paint(1).save(A+'street-back.webp',quality=84)
o=Image.new('RGB',(W,H//2)); o.paste(paint(0).resize((W//2,H//2)),(0,0)); o.paste(paint(1).resize((W//2,H//2)),(W//2,0)); o.save('/home/claude/dark/out/street.jpg')
