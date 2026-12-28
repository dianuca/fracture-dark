# The note under the key, and three drawings by a child.
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from fontTools.ttLib import TTFont
import glob,random,math,numpy as np
T='/home/claude/dark/tex/'; R=random.Random(4)
def ttf(p,o): f=TTFont(p); f.flavor=None; f.save(o); return o
F=ttf(glob.glob('/tmp/f/x_*/package/files/reenie-beanie-latin-400-normal.woff2')[0],'/tmp/f/r.ttf')
im=Image.new('L',(1024,512),0); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,108)
d.text((70,90),"Whenever you're ready.",font=f,fill=235); f=ImageFont.truetype(F,92); d.text((70,240),"It doesn't have to be today.",font=f,fill=225)
im=im.rotate(1.6,resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(.8)); im.save('/home/claude/dark/site/assets/note.png',optimize=True)
def wax(img,pts,col,w):                                           # crayon: broken, doubled lines
    n=np.array(img).astype(np.float32); L=Image.new('L',img.size,0); q=ImageDraw.Draw(L)
    for k in range(3):
        o=[(x+R.uniform(-2.2,2.2),y+R.uniform(-2.2,2.2)) for x,y in pts]; q.line(o,fill=150+k*30,width=w,joint='curve')
    m=np.array(L.filter(ImageFilter.GaussianBlur(1))).astype(np.float32)/255; g=np.random.default_rng(R.randrange(9999)).random(m.shape); g=np.array(Image.fromarray((g*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))).astype(np.float32)/255; m*=np.clip((g-.36)*7,0,1); n=n*(1-m[...,None])+np.array(col,np.float32)*m[...,None]; return Image.fromarray(np.clip(n,0,255).astype(np.uint8))
def circ(x,y,r,a0=0,a1=6.5): return [(x+math.cos(a0+(a1-a0)*i/26)*r*(1+.05*math.sin(i)),y+math.sin(a0+(a1-a0)*i/26)*r) for i in range(27)]
def paper(): n=np.random.default_rng(3).normal(0,3,(560,760,1)); return Image.fromarray(np.clip(np.array([214,206,186])+n,0,255).astype(np.uint8))
RED,BLU,YEL,GRN,BRN,PNK=(166,58,48),(58,88,132),(206,156,58),(84,120,70),(98,68,48),(190,104,118)
def person(p,x,y,h,col,skirt,hair):
    p=wax(p,circ(x,y-h*.86,h*.115),BRN,5)
    if hair: [None]; p=wax(p,[(x-h*.12,y-h*.90),(x-h*.16,y-h*.66)],hair,7); p=wax(p,[(x+h*.12,y-h*.90),(x+h*.16,y-h*.66)],hair,7)
    p=wax(p,[(x-h*.13,y-h*.965),(x,y-h*1.0),(x+h*.13,y-h*.965)],hair or BRN,9)
    if skirt: p=wax(p,[(x,y-h*.74),(x-h*.17,y-h*.27),(x+h*.17,y-h*.27),(x,y-h*.74)],col,7); [None]; p=wax(p,[(x-h*.08,y-h*.42),(x+h*.09,y-h*.36),(x-h*.10,y-h*.31),(x+h*.12,y-h*.29)],col,6)
    else: p=wax(p,[(x-h*.09,y-h*.72),(x-h*.10,y-h*.34),(x+h*.10,y-h*.34),(x+h*.09,y-h*.72),(x-h*.09,y-h*.72)],col,8)
    for s in (-1,1): p=wax(p,[(x+s*h*.05,y-h*.30),(x+s*h*.06,y)],BRN,6); p=wax(p,[(x+s*h*.05,y-h*.66),(x+s*h*.26,y-h*.50)],BRN,5)
    p=wax(p,circ(x,y-h*.84,h*.05,.4,2.7),RED,4); return p
p=paper(); p=wax(p,[(20+i*30,505+6*math.sin(i)) for i in range(25)],GRN,10)
for x,h,c,sk,hr in ((120,300,BLU,0,None),(262,270,RED,1,BRN),(392,205,YEL,1,BRN),(508,165,PNK,1,(150,96,48)),(618,130,GRN,1,BRN)): p=person(p,x,498,h,c,sk,hr)
p=wax(p,circ(690,80,38),YEL,9); [None]
for a in range(8): p=wax(p,[(690+math.cos(a*.785)*52,80+math.sin(a*.785)*52),(690+math.cos(a*.785)*78,80+math.sin(a*.785)*78)],YEL,7)
p.save(T+'drawA_c.png')
p=paper(); p=wax(p,[(200,500),(200,270),(560,270),(560,500),(200,500)],RED,9); p=wax(p,[(170,275),(380,120),(590,275)],BRN,11); p=wax(p,[(330,500),(330,375),(430,375),(430,500)],BLU,9)
for x in (250,480): p=wax(p,[(x,310),(x+50,310),(x+50,360),(x,360),(x,310)],YEL,9); p=wax(p,[(x+5,322),(x+45,330),(x+6,340),(x+44,350)],YEL,9)
p=wax(p,[(500,170),(500,110),(530,110),(530,195)],BRN,8); p=wax(p,[(515,95),(535,70),(510,50),(545,30)],(130,130,128),7); p=wax(p,[(20+i*30,508+5*math.sin(i*1.4)) for i in range(25)],GRN,11)
for x in (70,120,650,700): p=wax(p,[(x,500),(x+4,440)],GRN,6); p=wax(p,circ(x+5,425,15),(PNK if x%100 else YEL),7)
p.save(T+'drawB_c.png')
p=paper()
for i,c in enumerate((RED,YEL,GRN,BLU,PNK)): p=wax(p,[(380+math.cos(math.pi+math.pi*k/24)*(320-i*30),470+math.sin(math.pi+math.pi*k/24)*(340-i*32)) for k in range(25)],c,15)
for x in (90,670): [None]; p=wax(p,circ(x,470,36),BLU,8); p=wax(p,circ(x+36,455,28),BLU,8)
p.save(T+'drawC_c.png')
for k in 'ABC':
    a=Image.new('RGB',(8,8),(128,128,255)); a.save(T+f'draw{k}_n.png'); Image.new('RGB',(8,8),(0,235,0)).save(T+f'draw{k}_r.png')
