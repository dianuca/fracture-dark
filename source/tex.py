# Seamless materials, drawn from periodic noise. Each writes <name>_c (colour), _n (normal), _r (roughness in green, for glTF).
import numpy as np, cv2
N=1024; R=np.random.default_rng(7); T='/home/claude/dark/tex/'
fy,fx=np.meshgrid(np.fft.fftfreq(N)*N,np.fft.fftfreq(N)*N,indexing='ij')
def nz(ax,ay,p=1.6,seed=0,lo=0):               # periodic noise; ax, ay = stretch, p = roughness
    r=np.random.default_rng(seed); k=np.sqrt((fx*ax)**2+(fy*ay)**2); a=1/np.maximum(k,1)**p; a[k<lo]=0; a[0,0]=0
    f=np.fft.ifft2(np.fft.fft2(r.standard_normal((N,N)))*a).real; f-=f.mean(); f/=f.std(); return f.astype(np.float32)
u01=lambda f,s=1.:np.clip(.5+f*.22*s,0,1); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
Y,X=np.mgrid[0:N,0:N].astype(np.float32)/N
hexc=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)],np.float32)/255
def mix(a,b,t): return a*(1-t[...,None])+b*t[...,None]
def save(name,c,h,r,k=3.):
    cv2.imwrite(T+name+'_c.png',(np.clip(c[...,::-1],0,1)*255+.5).astype(np.uint8))
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    cv2.imwrite(T+name+'_n.png',((n[...,::-1]*.5+.5)*255+.5).astype(np.uint8))
    g=(np.clip(r,0,1)*255).astype(np.uint8); cv2.imwrite(T+name+'_r.png',np.dstack([np.zeros_like(g),g,np.full_like(g,255)]))
def grain(seed): # wood grain running along x
    w=nz(1,1,2.2,seed); warp=(Y*N+w*14+nz(.3,4,1.8,seed+1)*10); yi=np.floor(warp).astype(int)%N; line=nz(.02,1,.9,seed+2)[:,0]; fine=nz(.03,1,.6,seed+3)
    return line[yi]*.7+fine*.5+nz(.15,1,1.3,seed+4)*.4
# floor: 8 boards, 2 m tile, worn varnish
g=grain(10); B=8; b=np.floor(Y*B).astype(int); f=Y*B-b; off=R.random(B); tone=np.zeros((N,N),np.float32); joint=np.zeros((N,N),np.float32); gg=np.zeros((N,N),np.float32)
for i in range(B):
    m=b==i; cut=[off[i],(off[i]+.38+.2*R.random())%1]; lo,hi=sorted(cut); s=((X>lo)&(X<hi)); t=R.random(2); tone[m]=np.where(s,t[0],t[1])[m]; gg[m]=np.where(s,np.roll(g,int(R.random()*N),1),np.roll(g,int(R.random()*N),0))[m]
    for q in (lo,hi): d=np.abs(X-q); joint=np.maximum(joint,np.where(m,ss(.0022,.0006,d),0))
edge=np.maximum(joint,ss(.022,.006,np.minimum(f,1-f))); wear=u01(nz(1,1,1.7,20)); dirt=u01(nz(.4,1.5,1.2,21))
c=mix(hexc('#3a2618'),hexc('#7a5738'),np.clip(.42+gg*.16+(tone-.5)*.34,0,1)); c=mix(c,hexc('#8f7355')*.9,ss(.62,.9,wear)*.5); c*=(1-.35*ss(.55,.9,dirt))[...,None]; c*=(1-.85*edge)[...,None]
save('floor',c,gg*.05-edge*.9+(tone-.5)*.1,.36+.3*wear+.12*dirt+edge*.3,2.2)
# table / dark wood
g=grain(40); c=mix(hexc('#2c1a10'),hexc('#6a432a'),np.clip(.45+g*.2,0,1)); w=u01(nz(1,1,1.8,44)); ring=np.zeros((N,N),np.float32)
for cx,cy,r in ((.3,.4,.05),(.33,.43,.05),(.72,.7,.045)): d=np.abs(np.hypot(X-cx,Y-cy)-r); ring=np.maximum(ring,ss(.004,.001,d)*u01(nz(1,1,1.5,45),2))
c*=(1+.35*ring)[...,None]; save('wood',c,g*.05,.38+.25*w+ring*.2,2)
# old gloss paint: brush marks, chips, yellowing
br=nz(.05,1,.8,60); w=u01(nz(1,1,1.8,61)); chip=ss(2.95,3.15,nz(1,1,1.1,62)+nz(1,1,2,63)*.7); 
def paint(name,base,under,seed):
    d=u01(nz(1,.5,1.5,seed)); c=mix(hexc(base),hexc(base)*np.array([.86,.80,.66]),d); c*=(.95+.05*br/2)[...,None]; c=mix(c,hexc(under),np.roll(chip,seed*37,1)); save(name,c,br*.05-np.roll(chip,seed*37,1)*.7+w*.1,.34+.22*d+np.roll(chip,seed*37,1)*.4,2)
paint('trim','#b9b3a2','#6e5a45',3); paint('green','#4a564f','#8a8069',5); paint('cab','#8d948c','#5e4c3a',8)
# wallpaper: a faded ogee, 0.5 m repeat, water stains
P=2; px=X*P*2; py=Y*P*2
def motif(px,py):
    a=(px%1)-.5; b2=(py%1)-.5; r=np.hypot(a*1.25,b2*.8); th=np.arctan2(b2,a); leaf=ss(.03,-.02,np.abs(r-(.27+.07*np.cos(th*6)))-.022)+ss(.03,0,r-(.10+.045*np.cos(th*8))); o=np.abs(np.abs(a)-(.5-.17*(1+np.cos(b2*2*np.pi))/1)); return np.clip(leaf+ss(.03,.012,o)*.7,0,1)
m=np.maximum(motif(px,py),motif(px+.5,py+.5)*.0); st=ss(.9,1.8,nz(1,.6,2.1,71)); fib=nz(.4,1,.7,72); fade=u01(nz(1,1,2,73)); wr=u01(nz(1,1,1,74),1.6)
c=mix(hexc('#77766a'),hexc('#5a5f59'),m*(.55+.35*wr)); c=mix(c,hexc('#5b4a33'),st*.2); c*=(.9+.14*fade+.02*fib)[...,None]; seam=ss(.0025,.0005,np.minimum(X,1-X)); c*=(1-.4*seam)[...,None]
save('paper',c,m*.12+fib*.03-seam*.6+nz(1,1,1.6,75)*.05,.78-.1*m,2)
c=mix(hexc('#8b897b'),hexc('#686d66'),m*.7); save('paperclean',c,m*.12+fib*.03,.75-.1*m,2)
# plaster: mottled, hairline cracks
cr=np.abs(nz(1,1,1.7,81)); cr2=ss(.022,.0,cr)*ss(.2,1.1,nz(1,1,2,82)); d=u01(nz(1,1,1.6,83)); st=ss(1.,2.,nz(1,1,2.2,84)); c=mix(hexc('#8f8d84'),hexc('#7a776c'),d); c=mix(c,hexc('#5a4a34'),st*.5); c*=(1-.55*cr2)[...,None]; save('plaster',c,nz(1,1,1.2,85)*.08-cr2*.7,.9-.05*d,2.4)
# kitchen tiles: 10 x 10 on a 1 m tile
q=10; tx=X*q%1; ty=Y*q%1; gr=ss(.035,.018,np.minimum(np.minimum(tx,1-tx),np.minimum(ty,1-ty))); id_=(np.floor(X*q)+np.floor(Y*q)*q).astype(int); tn=R.random(100)[id_]; c=mix(hexc('#8f9a94'),hexc('#a9aea4'),tn.astype(np.float32)); c=mix(c,hexc('#4b463c'),gr); c*=(.88+.16*u01(nz(1,1,1.5,91)))[...,None]; tilt=(R.random(100)[id_]-.5)*(tx-.5)+(R.random(100)[id_]-.5)*(ty-.5); save('tile',c,-gr*1.2+tilt*.8+nz(1,1,2,92)*.05,.16+.6*gr+.12*u01(nz(1,1,1.4,93)),2.6)
# lino: worn checker, 0.6 m
k=((np.floor(X*4)+np.floor(Y*4))%2).astype(np.float32); d=u01(nz(1,1,1.6,95)); sc=ss(1.5,2.4,nz(.1,2,1,96)); c=mix(hexc('#3b3f3d'),hexc('#8a877a'),k); c=mix(c,hexc('#5d594d'),d*.35+sc*.3); e=np.minimum(np.minimum(X*4%1,1-X*4%1),np.minimum(Y*4%1,1-Y*4%1)); c*=(1-.4*ss(.012,.003,e))[...,None]; save('lino',c,nz(1,1,1.2,97)*.04-ss(.012,.003,e)*.4,.38+.3*d,2)
# woven cloth
we=np.sin(X*2*np.pi*128)*np.sign(np.sin(Y*2*np.pi*128)); d=u01(nz(1,1,1.4,101)); 
for nme,col in (('linen','#a39c8a'),('wool','#1c1d20')): c=hexc(col)*(.8+.25*d+.08*we)[...,None]; save(nme,c,we*.2+nz(1,1,1,102)*.05,np.full((N,N),.95),1.5)
# runner: border and worn middle, across x
v=np.abs(Y-.5)*2; bd=ss(.0,.02,v-.72)*ss(.02,0,v-.80)+ss(0,.02,v-.86)*ss(.02,0,v-.90); dm=np.abs((X*4%1)-.5)+np.abs(v*1.1-.3)*1.0; dia=ss(.03,0,np.abs(dm-.42)-.03)+ss(.03,0,np.abs(dm-.2)-.02); c=mix(hexc('#3d1f1e'),hexc('#8a7350'),np.clip(bd+dia*.8,0,1)*.7); wr=ss(.55,0,v)*u01(nz(.5,1,1.4,111),1.5); c=mix(c,hexc('#5c4e42'),wr*.75); c*=(.8+.2*u01(nz(1,1,.6,112)))[...,None]; save('runner',c,nz(1,1,.5,113)*.12,np.full((N,N),.97),1.5)
prev=np.vstack([np.hstack([cv2.resize(cv2.imread(T+n+'_c.png'),(300,300)) for n in r]) for r in (['floor','wood','trim','green','cab','paper'],['plaster','tile','lino','linen','wool','runner'])]); cv2.imwrite(T+'../out/tex.jpg',prev)
# the small room: star paper, patchwork, bear
rs=np.random.default_rng(9); st=np.zeros((N,N),np.float32)
for i in range(6):
    for j in range(6):
        cx=(i+.5+(.25 if j%2 else -.25)+rs.uniform(-.06,.06))/6; cy=(j+.5)/6; a=(X-cx+.5)%1-.5; b2=(Y-cy+.5)%1-.5; r=np.hypot(a,b2); th=np.arctan2(b2,a)+rs.uniform(0,1.2); big=.018 if (i+j)%3 else .028; rad=big*(.62+.38*np.cos(((th*5/(2*np.pi))%1-.5)*np.pi*2)); st=np.maximum(st,ss(.0025,-.0015,r-rad))
wr=u01(nz(1,1,1.1,121),1.5); d=u01(nz(1,1,1.8,122)); c=mix(hexc('#4f6070'),hexc('#465462'),d); c=mix(c,hexc('#b3a274'),st*(.35+.5*wr)); c*=(.92+.1*fib*.2)[...,None]; save('stars',c,st*.05+fib*.03,.8-.1*st,1.6)
q=5; ii=(np.floor(X*q)+np.floor(Y*q)*q).astype(int); pal=[hexc(h) for h in ('#7a4a42','#8d8468','#4c5d6b','#6e6a5a','#9a8a6c','#59505c')]; pick=rs.integers(0,6,25)[ii]; c=np.array(pal)[pick]; tx=X*q%1; ty=Y*q%1; e=np.minimum(np.minimum(tx,1-tx),np.minimum(ty,1-ty)); pr=np.where(rs.integers(0,2,25)[ii]==1,ss(.2,.0,np.abs(np.sin(tx*28))),ss(.09,.04,np.hypot(tx*6%1-.5,ty*6%1-.5)-.1)); c=mix(c.astype(np.float32),hexc('#b5aa92'),pr*.25); c*=(.78+.26*u01(nz(1,1,1.2,131))+.04*we)[...,None]; c*=(1-.35*ss(.03,.0,e))[...,None]; save('quilt',c,np.minimum(e*4,1)*.5+nz(1,1,1.3,132)*.12,np.full((N,N),.95),2.4)
f=nz(1,1,.35,141); c=mix(hexc('#5b432c'),hexc('#8a6a47'),u01(f+nz(1,1,1.4,142))); save('fur',c,cv2.GaussianBlur(f,(0,0),1.5)*.25,np.full((N,N),1.),2)
