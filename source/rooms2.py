# What came later: a balcony behind each door, one at sunrise and one long ago at sunset, and five old things that still work.
exec(open('/home/claude/dark/src/run1.py').read())
import sys,time
SZ=int(sys.argv[1]); SPP=int(sys.argv[2]); O=sys.argv[3]
for n,c,q in (('bakelite','#17120f',.28),('grille','#3a352e',.5),('creamp','#b8ab8c',.35),('redb','#7a2019',.3),('vinyl','#0b0b0c',.22),('labelr','#a3432c',.6),('leather','#2a1b13',.6),('velvetr','#5c1d22',.95),('steel2','#a2a4a2',.25),('wtray','#b9b6ab',.3),('btray','#3b4c58',.3),('rtray','#8b4038',.3),('bottle','#3a1d0c',.12),('iron','#1f2422',.45),('terra','#8a4a2f',.85),('soil','#1c130c',1),('dressa','#b98f86',.9),('dressb','#8fa0a8',.9),('dressc','#c9b277',.9)): mat(n,c,q)
for n in ('chrome',): mat(n,'#b5b5b2',.18,1)
# ==== balcony (y = 0 is the door) ===========================================================
g='balc'; Q=60.; BY1=1.50
box('fl',(.02,Q+.80,-.06),(1.98,1.52,.12),'plaster',g,0,.004); 
for i in range(9):
    for j in range(7): box('ti',(-.86+i*.215,Q+.15+j*.215,.004),(.207,.207,.010),('terra' if (i+j)%2 else 'creamp'),g,0,.002)
box('ce',(.02,Q+.80,2.72),(1.98,1.60,.14),'plaster',g,0,.006); quad('wr',[(.97,Q,0),(.97,Q+1.56,0),(.97,Q+1.56,2.66),(.97,Q,2.66)],'plaster',g)
box('rt',(.0,Q+BY1,1.02),(1.96,.045,.022),'iron',g,0,.005); box('rb',(.0,Q+BY1,.10),(1.94,.020,.016),'iron',g); [tube('ba',[(x,Q+BY1,.10),(x,Q+BY1+.022*math.sin(2.),.56),(x,Q+BY1,1.01)],.0055,'iron',g,8) for x in [-.95+k*.112 for k in range(18)]]
box('rt',(-.95,Q+.77,1.02),(.045,1.48,.022),'iron',g,1,.005); box('rb',(-.95,Q+.77,.10),(.020,1.46,.016),'iron',g,1); [tube('ba',[(-.95,Q+y,.10),(-.95,Q+y,.56),(-.95,Q+y,1.01)],.0055,'iron',g,8) for y in [.10+k*.112 for k in range(13)]]
tube('sc',[(-.7+.0,Q+BY1,.35),(-.45,Q+BY1,.72),(-.2,Q+BY1,.35),(.05,Q+BY1,.72),(.3,Q+BY1,.35),(.55,Q+BY1,.72),(.8,Q+BY1,.35)],.005,'iron',g,8)
lathe('tt',[(0,.560),(.22,.560),(.225,.555),(.225,.540),(0,.540)],(-.55,Q+1.02,0),'iron',g,44); tube('tc',[(-.55,Q+1.02,.54),(-.55,Q+1.02,.3),(-.55,Q+1.02,.05)],.014,'iron',g); [tube('tf',[(-.55,Q+1.02,.12),(-.55+.12*math.cos(a),Q+1.02+.12*math.sin(a),.05),(-.55+.19*math.cos(a),Q+1.02+.19*math.sin(a),.0)],.009,'iron',g,8) for a in (0,2.1,4.2)]
mugs(-.62,Q+1.06,.56,g,2.4); mugs(-.47,Q+.96,.56,g,-.7); chair('bc',-.52,Q+.50,math.pi+.12,g)
import random as _r; RR=_r.Random(8)
def pot(x,y,z,s_,m,n,cols):
    lathe('po',[(0,0),(.055*s_,0),(.078*s_,.12*s_),(.084*s_,.12*s_),(.084*s_,.14*s_),(.072*s_,.14*s_),(.070*s_,.115*s_),(0,.115*s_)],(x,y,z),'terra',g,30); lathe('so',[(0,.118*s_),(.071*s_,.116*s_)],(x,y,z),'soil',g,20)
    for k in range(n): a=RR.uniform(0,6.28); q=RR.uniform(0,.05)*s_; flower(x+q*math.cos(a),y+q*math.sin(a),z+.11*s_,RR.uniform(.12,.24)*s_,a,g,.020*s_,2)
pot(.72,Q+1.22,.0,1.7,'terra',9,0); pot(.42,Q+1.32,.0,1.15,'terra',6,0); pot(-.86,Q+1.40,.0,1.3,'terra',6,0)
# three small dresses on the line
tube('ln',[(-.93,Q+1.30,1.90),(.0,Q+1.32,1.84),(.96,Q+1.30,1.90)],.0022,'creamp',g,5)
for k,(x,s_,m) in enumerate(((-.62,1.0,'dressc'),(-.34,.84,'dressa'),(-.10,.68,'dressb'))):
    def dr(u,v,x=x,s_=s_): w=(.055+.012*v if v<.34 else .062+.085*(v-.34)/.66); return (x+(u-.5)*2*w*s_+.006*math.sin(v*5+k),Q+1.31+.012*math.sin(u*14+k)*v+.02*v,1.835-v*.36*s_)
    sheet('ds',dr,22,18,m,g,.003); [box('pg',(x+q*.045*s_,Q+1.31,1.85),(.008,.010,.032),'wood',g,2,.001) for q in (-1,1)]
# ==== the same balcony, long ago ===============================================================
import bmesh
for n,c_,q in (('ironw','#8f8d80',.5),('vinel','#5d7a2c',.7),('vineb','#4a3322',.9),('lemon','#d9b13a',.12),('melon','#b8322c',.35),('rind','#3f6b2c',.4),('chalk','#d8d6cc',1),('cloth','#d9cfb8',.9)): mat(n,c_,q)
g='past'; P=80.; PB=2.62; RP=_r.Random(21)
box('fl',(.62,P+1.34,-.06),(3.2,2.66,.12),'plaster',g,0,.004)
for i in range(15):
    for j in range(12): box('ti',(-.86+i*.215,P+.15+j*.215,.004),(.207,.207,.010),('terra' if (i+j)%2 else 'creamp'),g,0,.002)
quad('wl',[(-.97,P,0),(-.97,P+2.68,0),(-.97,P+2.68,2.72),(-.97,P,2.72)],'plaster',g)
for a,b_ in (((-.95,PB),(2.18,PB)),((2.18,.0),(2.18,PB))):
    L_=math.hypot(b_[0]-a[0],b_[1]-a[1]); ax=0 if a[1]==b_[1] else 1; c_=((a[0]+b_[0])/2,P+(a[1]+b_[1])/2); box('rt',(*c_,1.02),(L_,.045,.022) if ax==0 else (.045,L_,.022),'ironw',g,ax,.005); box('rb',(*c_,.10),(L_,.02,.016) if ax==0 else (.02,L_,.016),'ironw',g,ax)
    for k in range(int(L_/.112)+1): t=min(1,k*.112/L_); x,y=a[0]+(b_[0]-a[0])*t,P+a[1]+(b_[1]-a[1])*t; tube('ba',[(x,y,.10),(x,y,.56),(x,y,1.01)],.0055,'ironw',g,6)
tube('sc',[(-.9+k*.3,P+PB,.35 if k%2 else .72) for k in range(11)],.005,'ironw',g,6)
# a pergola with a vine over it
for x in (-.90,2.12): box('po',(x,P+2.55,1.20),(.08,.08,2.40),'wood',g,2,.006)
for y in (1.15,2.55): box('bm',(.62,P+y,2.42),(3.2,.07,.10),'wood',g,0,.006)
for x in (-.66,-.02,.62,1.26,1.90): box('rf',(x,P+1.5,2.50),(.05,2.5,.07),'wood',g,1,.005)
tube('vt',[(-.80,P+2.44,.0),(-.86,P+2.47,.6),(-.79,P+2.50,1.2),(-.85,P+2.46,1.8),(-.74,P+2.48,2.36)],.020,'vineb',g,8); tube('vt',[(-.74,P+2.48,2.36),(-.2,P+2.44,2.40),(.4,P+2.52,2.36),(1.0,P+2.46,2.41),(1.7,P+2.5,2.36)],.013,'vineb',g,6); tube('vt',[(-.74,P+2.48,2.36),(-.5,P+2.0,2.47),(-.1,P+1.6,2.46),(.5,P+1.4,2.47)],.011,'vineb',g,6)
def leaf(c,sz,n_,rz,m='vinel',gg=None):
    Q_=n_.normalized().to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(rz,4,'Z'); R8=(1.,.62,.92,.55,.78,.35,.78,.55,.92,.62); v=[(0,-.12,.0)]+[(R8[k]*math.sin(k*math.pi/5),R8[k]*math.cos(k*math.pi/5),-.16*R8[k]**2) for k in range(10)]; me=bpy.data.meshes.new('le'); me.from_pydata([tuple(Vector(c)+(Q_@(Vector(p)*sz))) for p in v],[],[(0,(k+1)%10+1,k+1) for k in range(10)]); me.update(); o=add('le',me,gg or g,m); boxuv(o,2); [setattr(p,'use_smooth',True) for p in me.polygons]
for k in range(560):
    if k<380: x=-.92+RP.random()**1.25*3.1; y=2.50+RP.gauss(0,.10); z=2.40+RP.gauss(-.05-.10*RP.random()*(1.3 if x<.1 else .7),.05)
    elif k<460: x=RP.uniform(-.9,1.6); y=RP.uniform(1.2,2.4); z=2.47+RP.uniform(-.05,.05)
    else: x=-.84+RP.gauss(0,.07); y=2.44+RP.gauss(0,.06); z=RP.uniform(.95,2.35)
    leaf((x,P+y,z),RP.uniform(.040,.072),Vector((RP.gauss(0,.6),RP.gauss(-.55,.4),RP.gauss(.5,.35))),RP.uniform(0,6.28))
def beads(cs,r_,m,gg=None):
    bm=bmesh.new()
    for c in cs: bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r_,matrix=Matrix.Translation(Vector(c)))
    me=bpy.data.meshes.new('bd'); bm.to_mesh(me); bm.free(); o=add('bd',me,gg or g,m); boxuv(o,2); [setattr(p,'use_smooth',True) for p in me.polygons]
for x,y in ((-.42,2.42),(.16,2.46),(.52,2.40),(1.12,2.47),(1.62,2.43),(-.1,1.8)):
    beads([(x+(.030*(1-q/22)**.6)*math.cos(q*2.4),P+y+(.030*(1-q/22)**.6)*math.sin(q*2.4),2.27-q*.0055) for q in range(22)],.0125,'grape')
# bulbs on a wire
def swag(a,b_,sag,n):
    pts=[(a[0]+(b_[0]-a[0])*t,P+a[1]+(b_[1]-a[1])*t,a[2]+(b_[2]-a[2])*t-sag*4*t*(1-t)) for t in [k/16 for k in range(17)]]; tube('wi',pts,.0028,'black',g,5); r=[]
    for k in range(n): t=(k+.5)/n; c=(a[0]+(b_[0]-a[0])*t,P+a[1]+(b_[1]-a[1])*t,a[2]+(b_[2]-a[2])*t-sag*4*t*(1-t)); lathe('so',[(0,0),(.009,0),(.009,-.022),(0,-.022)],c,'black',g,10); lathe('bu',[(0,-.022),(.010,-.026),(.020,-.046),(.018,-.062),(0,-.072)],c,'glow','pbulb',14); r.append((c[0],c[1],c[2]-.05))
    return r
BUL=swag((-.95,2.50,2.24),(.62,2.52,2.28),.17,7)+swag((.62,2.52,2.28),(2.12,2.50,2.24),.17,7)+swag((-.95,.75,2.34),(2.12,2.0,2.30),.26,9)
# the table is laid for everybody
tx,ty,tz=1.42,P+1.50,.735; box('tt',(tx,ty,.715),(.80,1.10,.03),'wood',g,1,.005); [box('tl',(tx+a*.35,ty+b_*.50,.35),(.05,.05,.70),'wood',g,2) for a in (-1,1) for b_ in (-1,1)]
def tc(u,v):
    X_,Y_=(u-.5)*1.24,(v-.5)*1.54; dx=max(0,abs(X_)-.405); dy=max(0,abs(Y_)-.555); rp=1+.10*math.sin(Y_*26)*dx/.2+.10*math.sin(X_*26)*dy/.2; return (tx+math.copysign(min(abs(X_),.405+.12*dx*rp),X_),ty+math.copysign(min(abs(Y_),.555+.12*dy*rp),Y_),tz-max(dx,dy)*.95-.004*math.sin(X_*9+Y_*7)*0)
sheet('tc',tc,60,70,'cloth',g,.003); tz+=.004
def disc2(c,r_,h,m): return lathe('ds',[(0,h),(r_-.006,h),(r_,h-.004),(r_,0),(0,0)],c,m,g,40)
disc2((tx-.02,ty+.02,tz),.17,.012,'ceramic')
def wedge(c,rz,lean):
    M_=Matrix.Translation(Vector(c))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(lean,4,'X'); w,h,t=.085,.135,.026
    def pr(pts,m): n_=len(pts); me=bpy.data.meshes.new('we'); me.from_pydata([tuple(M_@Vector((x,q*t/2,z))) for q in (-1,1) for x,z in pts],[],[tuple(range(n_)),tuple(range(2*n_-1,n_-1,-1))]+[(k,k+n_,(k+1)%n_+n_,(k+1)%n_) for k in range(n_)]); me.update(); o=add('we',me,g,m); boxuv(o,1)
    arc=lambda r0:[(r0*math.sin(a),h+.012-r0*math.cos(a)) for a in [(-.62+k*.155) for k in range(9)]]
    pr([(0,h)]+arc(h-.012),'melon'); pr(arc(h-.012)[::-1]+arc(h),'paperw'); pr(arc(h)[::-1]+arc(h+.008),'rind'); beads([tuple(M_@Vector((x,q*(t/2),z))) for q in (-1,1) for x,z in ((-.02,.06),(.02,.055),(0,.085),(-.035,.035),(.035,.03))],.0032,'black')
for k in range(5): wedge((tx-.10+k*.045,ty+.02+.012*(k%2),tz+.012),math.pi/2+.18*(k-2),.16-.02*k)
for x,y in ((-.27,-.36),(-.29,.20),(.24,-.30),(.27,.26),(-.05,.44)): lathe('gl',[(0,.092),(.027,.092),(.0275,.094),(.0305,.118),(.0315,.118),(.0265,.0),(0,0)],(tx+x,ty+y,tz),'lemon',g,26)
lathe('pi',[(0,.17),(.050,.17),(.056,.215),(.060,.215),(.056,.14),(.066,.06),(.055,.004),(0,0)],(tx+.16,ty-.02,tz),'lemon',g,40); tube('ph',[(tx+.215,ty-.02,tz+.18),(tx+.27,ty-.02,tz+.16),(tx+.27,ty-.02,tz+.08),(tx+.225,ty-.02,tz+.05)],.006,'lemon',g,8)
lathe('bw',[(0,.010),(.05,.012),(.085,.055),(.090,.055),(.055,0),(0,0)],(tx-.18,ty-.17,tz),'blue',g,40); beads([(tx-.18+.052*math.sqrt((k%13)/13)*math.cos(k*2.4),ty-.17+.052*math.sqrt((k%13)/13)*math.sin(k*2.4),tz+.040+.018*(k//13)) for k in range(24)],.0125,'jam')
chair('c1',1.36,P+.62,math.pi+.10,g); chair('c2',.66,P+1.62,math.pi/2-.25,g)
# flowers in every pot, and a paper windmill
def bloom(c,q_,a,hgt,rr,col):
    c=Vector(c); tip=c+Vector((q_*math.cos(a),q_*math.sin(a),hgt)); tube('sb',[tuple(c),tuple(c+Vector((q_*.35*math.cos(a),q_*.35*math.sin(a),hgt*.55))),tuple(tip)],.0021,'stem',g,5); n_=(tip-c); n_.y-=.10; n_.z*=.6; Q_=n_.normalized().to_track_quat('Z','Y').to_matrix().to_4x4()
    for ring,(np_,k2,lift) in enumerate(((8,1.,.28),(6,.66,.62),(4,.36,1.0))):
        for k in range(np_):
            t=(k+.5*ring)/np_*6.283; P2=lambda l,w,h_: Q_@Vector(((l*math.cos(t)-w*math.sin(t))*rr*k2,(l*math.sin(t)+w*math.cos(t))*rr*k2,h_*rr*lift+ring*.0016)); me=bpy.data.meshes.new('pe'); me.from_pydata([tuple(tip+P2(*p)) for p in ((.12,0,0),(.6,.30,.35),(1.0,.26,.75),(1.12,0,.85),(1.0,-.26,.75),(.6,-.30,.35),(.62,0,.22))],[],[(0,6,1),(1,6,2),(2,6,3),(3,6,4),(4,6,5),(5,6,0)]); me.update(); o=add('pe',me,g,col); boxuv(o,2); [setattr(p,'use_smooth',True) for p in me.polygons]
    leaf(tuple(c+Vector((q_*.5*math.cos(a+1),q_*.5*math.sin(a+1),hgt*.45))),.030*rr/.03,Vector((math.cos(a),math.sin(a)-.4,.8)),a,'stem')
def pot2(x,y,s_,n,cols):
    lathe('po',[(0,0),(.055*s_,0),(.078*s_,.12*s_),(.084*s_,.12*s_),(.084*s_,.14*s_),(.072*s_,.14*s_),(.070*s_,.115*s_),(0,.115*s_)],(x,P+y,0),'terra',g,34); lathe('so',[(0,.118*s_),(.071*s_,.116*s_)],(x,P+y,0),'soil',g,20)
    for k in range(n): a=k*2.4; bloom((x,P+y,.11*s_),.02+.075*s_*math.sqrt(k/n),a,(.20+.07*math.cos(k*1.7))*s_**.6,.032,cols[k%len(cols)])
pot2(-.66,2.20,1.7,13,('petal2','petal','petal4')); pot2(-.30,2.42,1.25,8,('petal3','petal')); pot2(1.98,.55,1.6,10,('petal4','petal','petal2')); pot2(2.0,2.42,1.4,9,('petal3','petal2'))
wx_,wy_,wz_=-.30,P+2.36,.74; tube('ws',[(wx_,wy_+.05,.12),(wx_,wy_+.03,.45),(wx_,wy_+.012,wz_)],.004,'wood',g,8)
g='wheel'
for k,m in enumerate(('petal3','rose','mint','apple')):
    a=k*math.pi/2; R_=Matrix.Translation((wx_,wy_,wz_))@Matrix.Rotation(a,4,'Y'); me=bpy.data.meshes.new('wb'); me.from_pydata([tuple(R_@Vector(p)) for p in ((0,0,0),(.0,-.004,.115),(.060,-.022,.110),(.095,-.004,.0),(.045,-.030,.045),(0,-.034,0))],[],[(0,1,4),(1,2,4),(2,5,4),(0,4,3),(4,5,3)]); me.update(); o=add('wb',me,g,m); boxuv(o,1); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.0012
beads([(wx_,wy_-.036,wz_)],.008,'cream')
g='past'
# left where they were dropped
beads([],.1,'red') if False else None; ball('bl',(.42,P+1.92,.112),.105,'red',grp=g); lathe('bs',[(.0790,.0705),(.0935,.0500),(.1035,.0200),(.1052,0),(.1035,-.0200)],(.42,P+1.92,.112),'cream',g,40,rot=(.5,.4,0))
ck=lambda p,q: box('ck',((p[0]+q[0])/2,P+(p[1]+q[1])/2,.0105),(max(.012,abs(q[0]-p[0])),max(.012,abs(q[1]-p[1])),.0016),'chalk',g,0,0)
hy=.62
for row in (1,2,1,2,1):
    w=.27; xs=[.13-w/2] if row==1 else [.13-w,.13]
    for x in xs: ck((x,hy),(x+w,hy)); ck((x,hy+w),(x+w,hy+w)); ck((x,hy),(x,hy+w)); ck((x+w,hy),(x+w,hy+w))
    hy+=w
tube('rp',[(-.62,P+1.45,.018),(-.40,P+1.62,.018),(-.52,P+1.86,.018),(-.26,P+1.90,.018),(-.30,P+1.62,.020),(-.10,P+1.78,.018),(-.02,P+2.0,.018)],.0065,'apple',g,8); [lathe('rh',[(0,.0),(.013,.004),(.012,.055),(.015,.10),(0,.106)],c_,'wood',g,16,rot=(math.pi/2,0,r_)) for c_,r_ in (((-.62,P+1.45,.018),.5),((-.02,P+2.09,.018),.0))]
for k,(y,s_,m) in enumerate(((.62,1.0,'rose'),(.86,.86,'blue'),(1.08,.70,'mint'))):
    for q in (-1,1):
        c_=(-.79+q*.045*s_,P+y+.012*q,.010); lathe('sh',[(0,.014),(.040*s_,.014),(.042*s_,.007),(.040*s_,0),(0,0)],c_,'creamp',g,26,sx=.82,sy=2.2); [tube('sr',[(c_[0]-.030*s_,c_[1]+dy*s_,.022),(c_[0],c_[1]+(dy+.006)*s_,.022+.036*s_),(c_[0]+.030*s_,c_[1]+dy*s_,.022)],.0065*s_,m,g,8) for dy in (.035,.005)]
# ==== five things that still work ============================================================
# a camera on a nail in the hall
g='o_camera'; c=(-HW+.060,1.25,1.42); box('b',c,(.05,.145,.085),'leather',g,1,.008); box('b',(c[0],c[1],c[2]+.050),(.048,.140,.020),'chrome',g,1,.006); box('b',(c[0],c[1],c[2]+.070),(.036,.05,.026),'chrome',g,1,.006); lathe('l',[(0,.040),(.018,.040),(.021,.046),(.027,.046),(.029,.0),(0,0)],(c[0]+.024,c[1],c[2]-.004),'black',g,36,rot=(0,math.pi/2,0)); lathe('l2',[(0,.041),(.017,.0405)],(c[0]+.024,c[1],c[2]-.004),'eye',g,24,rot=(0,math.pi/2,0)); [lathe('k',[(0,.012),(.010,.012),(.011,.0),(0,0)],(c[0],c[1]+q*.048,c[2]+.060),'chrome',g,18) for q in (-1,1)]
tube('s',[(c[0]-.02,c[1]-.072,c[2]+.03),(c[0]-.035,c[1]-.05,c[2]+.17),(-HW+.075,c[1],c[2]+.283),(c[0]-.035,c[1]+.05,c[2]+.17),(c[0]-.02,c[1]+.072,c[2]+.03)],.0035,'leather',g,8)
# a cassette player on the kitchen sill
g='o_tape'; c=(KX0-.012,3.62,WB+.003); box('b',(c[0],c[1],c[2]+.075),(.075,.29,.15),'bakelite',g,1,.010); [lathe('s',[(0,.002),(.040,.002),(.046,.006),(.050,.004),(.050,0),(0,0)],(c[0]+.0375,c[1]+q*.094,c[2]+.062),'grille',g,36,rot=(0,math.pi/2,0)) for q in (-1,1)]; box('d',(c[0]+.038,c[1],c[2]+.060),(.006,.085,.070),'grille',g,1,.003); box('w',(c[0]+.0412,c[1],c[2]+.062),(.002,.052,.022),'creamp',g,1,.001); [box('k',(c[0]+.020,c[1]-.055+k*.022,c[2]+.155),(.022,.018,.010),'chrome' if k else 'redb',g,1,.002) for k in range(6)]; box('r',(c[0]+.038,c[1],c[2]+.125),(.004,.23,.020),'creamp',g,1,.001); tube('h',[(c[0],c[1]-.13,c[2]+.145),(c[0],c[1]-.12,c[2]+.195),(c[0],c[1]+.12,c[2]+.195),(c[0],c[1]+.13,c[2]+.145)],.005,'chrome',g,8); tube('a',[(c[0]-.02,c[1]+.12,c[2]+.15),(c[0]-.02,c[1]+.20,c[2]+.27),(c[0]-.02,c[1]+.27,c[2]+.38)],.0018,'chrome',g,6)
for q in (-1,1): g='o_reel'+('a' if q<0 else 'b'); lathe('w',[(.006,.0),(.0085,.0),(.0085,.002),(.006,.002),(.006,0)],(c[0]+.0425,c[1]+q*.014,c[2]+.062),'black',g,14,rot=(0,math.pi/2,0)); [box('t',(c[0]+.0435,c[1]+q*.014+.0055*math.cos(a),c[2]+.062+.0055*math.sin(a)),(.002,.0045,.0018),'black',g,1,0,(a,0,0)) for a in (0,2.09,4.19)]
# a record player under the big window
g='o_record'; rx,ry,rz=-4.72,6.76,.50; box('cb',(rx,ry,.245),(.46,.50,.47),'wood',g,2,.008); box('cd',(rx+.232,ry,.24),(.012,.46,.40),'wood',g,1,.004); lathe('kn',[(0,.02),(.011,.018),(.011,.006),(0,0)],(rx+.238,ry+.17,.27),'brass',g,16,rot=(0,math.pi/2,0)); box('b',(rx,ry,rz+.040),(.36,.44,.075),'redb',g,1,.012); box('b2',(rx,ry,rz+.079),(.33,.41,.006),'creamp',g,1,.002); lathe('pl',[(0,.012),(.128,.012),(.130,.006),(.126,0),(0,0)],(rx,ry-.045,rz+.082),'black',g,56); [lathe('kb',[(0,.014),(.010,.014),(.012,0),(0,0)],(rx+.12,ry+.10+k*.045,rz+.082),'chrome',g,18) for k in range(2)]
def lid(u,v): a=1.85; h=.075*(1-(2*u-1)**12)*(1-(2*v-1)**12); p=Vector((-.18-(-math.cos(a))*v*.36,(u-.5)*.44,.082+math.sin(a)*v*.36))+Vector((-math.sin(a),0,-math.cos(a)))*h*.6; return (rx+p.x,ry+p.y,rz+p.z)
sheet('ld',lid,20,16,'redb',g,.006)
for k in range(5): box('sl',(rx-.02+.004*k,ry+.36+.012*k,.17),(.31,.004,.31),('blue','yellow','paperw','redb','green')[k],g,0,.001,(.10,0,0))
g='o_disc'; lathe('v',[(.0035,.0032),(.050,.0032),(.052,.0022),(.146,.0022),(.150,.0012),(.146,0),(.0035,0)],(rx,ry-.045,rz+.094),'vinyl',g,72); lathe('lb',[(.0035,.0036),(.049,.0036)],(rx,ry-.045,rz+.094),'labelr',g,40); box('mk',(rx+.030,ry-.045,rz+.0982),(.026,.004,.0006),'creamp',g,0,0)
g='o_arm'; lathe('pv',[(0,.034),(.012,.034),(.014,.0),(0,0)],(rx-.11,ry+.155,rz+.082),'chrome',g,20); tube('am',[(rx-.11,ry+.175,rz+.112),(rx-.09,ry+.150,rz+.114),(rx+.06,ry+.150,rz+.110)],.0036,'chrome',g,8); box('hs',(rx+.075,ry+.150,rz+.107),(.036,.014,.010),'black',g,0,.002)
# a music box on the night table
g='o_box'; mx,my,mz=4.125,6.085,.4825; box('b',(mx,my,mz+.026),(.082,.112,.052),'wood',g,1,.004); box('v',(mx,my,mz+.0525),(.068,.098,.002),'velvetr',g,1,0); lathe('cy',[(0,.03),(.009,.03),(.009,-.03),(0,-.03)],(mx-.016,my,mz+.056),'brass',g,18,rot=(math.pi/2,0,0)); [box('cm',(mx-.028,my-.026+k*.0065,mz+.0555),(.014,.004,.0012),'steel2',g,0,0) for k in range(9)]; box('tr',(mx-.041,my,mz+.026),(.002,.09,.034),'brass',g,1,0)
g='o_lid'; box('l',(mx+.0,my,mz+.058),(.084,.114,.012),'wood',g,1,.003); box('li',(mx,my,mz+.0515),(.066,.096,.0012),'steel2',g,1,0)
g='o_star'; tube('p',[(mx+.016,my,mz+.053),(mx+.016,my,mz+.07),(mx+.016,my,mz+.085)],.0009,'brass',g,5); v=[(0,0,0)]+[((.020 if k%2==0 else .0085)*math.cos(k*math.pi/5+math.pi/2),0,(.020 if k%2==0 else .0085)*math.sin(k*math.pi/5+math.pi/2)) for k in range(10)]; me=bpy.data.meshes.new('ps'); me.from_pydata(v,[],[(0,k+1,(k+1)%10+1) for k in range(10)]); me.update(); o=add('ps',me,g,'brass'); boxuv(o,2); o.location=(mx+.016,my,mz+.103); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.0025
g='o_key'; tube('k',[(mx,my+.056,mz+.026),(mx,my+.070,mz+.026)],.0025,'brass',g,8); [ball('k2',(mx+q*.009,my+.073,mz+.026),.0085,'brass',1,.35,1,grp=g) for q in (-1,1)]
# a clock over the bed
g='o_clock'; kx,ky,kz=3.10,QY1,1.78; lathe('c',[(0,.028),(.150,.028),(.153,.044),(.170,.044),(.178,.026),(.178,0),(0,0)],(kx,ky,kz),'wood',g,60,rot=(math.pi/2,0,0)); lathe('f',[(0,.0295),(.150,.0295)],(kx,ky,kz),'creamp',g,60,rot=(math.pi/2,0,0)); [box('m',(kx+math.sin(k*math.pi/6)*.128,ky-.0305,kz+math.cos(k*math.pi/6)*.128),(.004 if k%3 else .007,.001,.018 if k%3 else .026),'black',g,2,0,(0,k*math.pi/6,0)) for k in range(12)]
g='o_hour'; box('h',(kx,ky-.034,kz+.034),(.009,.002,.088),'black',g,2,.001); g='o_min'; box('h',(kx,ky-.038,kz+.050),(.006,.002,.124),'black',g,2,.001); lathe('hb',[(0,.006),(.009,.005),(.009,0),(0,0)],(kx,ky-.036,kz),'black',g,18,rot=(math.pi/2,0,0))
OBJ=[k for k in G if k.startswith('o_')]; PIV={'o_camera':None,'o_disc':(rx,ry-.045,rz+.094),'o_arm':(rx-.11,ry+.155,rz+.10),'o_lid':(mx+.041,my,mz+.052),'o_star':(mx+.016,my,mz+.09),'o_key':(mx,my+.06,mz+.026),'o_hour':(kx,ky-.034,kz),'o_min':(kx,ky-.036,kz),'o_reela':(c[0]+.0425,c[1]-.014,c[2]+.062),'o_reelb':(c[0]+.0425,c[1]+.014,c[2]+.062)}
# ==== light, bake, export ====================================================================
sd=Vector((-.16,1,.115)).normalized(); B_S=light('BS','SUN',(0,Q+5,3),(-sd).to_track_quat('-Z','Y').to_euler(),4.2,(1,.72,.45),angle=.012); B_F=light('BF','AREA',(0,Q+4.6,2.2),aim((0,4.6,2.2),(0,0,1.0)),190,(.7,.8,1),shape='RECTANGLE',size=9,size_y=6)
sp=Vector((.22,1,.17)).normalized(); P_S=light('PS','SUN',(0,P+5,3),(-sp).to_track_quat('-Z','Y').to_euler(),4.2,(1,.7,.4),angle=.012); P_F=light('PF','AREA',(.6,P+5.6,3.2),aim((0,5.6,3.2),(0,0,.9)),230,(1,.85,.7),shape='RECTANGLE',size=9,size_y=6); P_B=[light('PB','POINT',c_,(0,0,0),2.6,(1,.66,.34),shadow_soft_size=.03) for c_ in BUL[::2]]
for q in ('bloom','feast','toys','notes','note','chairC','glass','end','endL','endR'): [setattr(o,'hide_render',True) for o in G.get(q,[])]
for q in ('pbulb',): [setattr(o,'visible_shadow',False) for o in G[q]]
def sel(os): bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os]; bpy.context.view_layer.objects.active=os[0]
def join(name):
    os=G[name]; dg=bpy.context.evaluated_depsgraph_get()
    for o in os:
        if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
    sel(os); bpy.ops.object.join() if len(os)>1 else None; o=bpy.context.view_layer.objects.active; o.name=name; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return o
bpy.context.view_layer.update()
for o in G['past']+G['balc']:
    if len(o.data.polygons)==1: p=o.data.polygons[0]; cc_=o.matrix_world@p.center; t=Vector((.6,P+1.2,1.3)) if cc_.y>70 else Vector((0,Q+.8,1.3)); (p.flip(),o.data.update()) if p.normal.dot(t-cc_)<0 else None
if __name__=='__main__' and len(sys.argv)>4 and sys.argv[4]=='look':
    S.cycles.samples=40; S.cycles.use_denoising=True; S.render.resolution_x=760; S.render.resolution_y=430; S.view_settings.view_transform='AgX'; S.view_settings.exposure=.8
    ca=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',ca); S.collection.objects.link(co); S.camera=co; ALL=[LH,LK,LK2,LK4,*LM,B_S,B_F,P_S,P_F,*P_B]
    for n,a,b_,on,lens in (('p1',(.1,P+.2,1.42),(1.3,P+9,1.2),[P_S,P_F],19),('p2',(.1,P+.2,1.6),(.9,P+1.7,.6),[P_S,P_F],22),('p3',(.1,P+.2,1.42),(1.3,P+9,1.3),P_B,19),('box',(3.0,5.75,1.0),(4.13,6.09,.53),[LK2],55)):
        for q in ALL: q.hide_render=q not in on
        co.location=a; co.rotation_euler=aim(a,b_); ca.lens=lens; S.render.filepath=f'/home/claude/dark/out/R_{n}.png'; bpy.ops.render.render(write_still=True)
    sys.exit()
past=join('past'); wheel=join('wheel'); PIV['wheel']=(wx_,wy_-P,wz_); balc=join('balc'); objs=[join(k) for k in OBJ]; ex_=[join('pbulb')]
def lm(os,margin):
    for o in os: u=o.data.uv_layers.new(name='LM'); o.data.uv_layers.active=u
    sel(os); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0,area_weight=0,correct_aspect=True,scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=margin,rotate=True,margin_method='FRACTION'); bpy.ops.object.mode_set(mode='OBJECT')
lm([past,wheel],.0011); lm([balc],.0016); lm(objs,.002); print([(o.name,len(o.data.polygons)) for o in (past,wheel,balc,*objs)],flush=True)
for m in bpy.data.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.name='BAKE'
S.cycles.samples=SPP; S.cycles.max_bounces=6; S.cycles.diffuse_bounces=6; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.02; S.cycles.sample_clamp_indirect=4; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False
bk_=S.render.bake; bk_.use_pass_direct=True; bk_.use_pass_indirect=True; bk_.use_pass_color=False; bk_.margin=6; bk_.use_clear=False; b.inputs['Emission Strength'].default_value=0
ALL=[LH,LK,LK2,LK4,*LM,B_S,B_F,P_S,P_F,*P_B]
for k,os,LS,sz in (('past',[past,wheel],{'moon':[P_S],'lamp':[P_F],'hall':P_B},SZ),('balc',[balc],{'moon':[B_S],'lamp':[B_F],'hall':[]},SZ),('objs',objs,{'moon':LM,'lamp':[LK,LK2,LK4],'hall':[LH]},SZ//2)):
    if any(a.startswith('only=') for a in sys.argv) and 'only='+k not in sys.argv: continue
    im=bpy.data.images.new(k,sz,sz,float_buffer=True,is_data=True)
    for m in bpy.data.materials: n=m.node_tree.nodes['BAKE']; n.image=im; m.node_tree.nodes.active=n; [setattr(q,'select',q==n) for q in m.node_tree.nodes]
    for ln,ls in LS.items():
        t=time.time(); im.pixels.foreach_set(np.zeros(sz*sz*4,np.float32)); [setattr(q,'hide_render',q not in ls) for q in ALL]
        if ls:
            for o in os: sel([o]); o.data.uv_layers.active=o.data.uv_layers['LM']; bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},use_clear=False,margin=6,uv_layer='LM')
        px=np.empty(sz*sz*4,np.float32); im.pixels.foreach_get(px); np.save(O+f'{k}_{ln}.npy',px.reshape(sz,sz,4)[...,:3]); print(k,ln,round(time.time()-t),'s',px.max(),flush=True)
b.inputs['Emission Strength'].default_value=1
for m in bpy.data.materials: m.node_tree.nodes.remove(m.node_tree.nodes['BAKE'])
piv={}
for o in [past,wheel]: o.location=(0,-P,0); sel([o]); bpy.ops.object.transform_apply(location=True)
ex_[0].location=(0,-P,0); sel(ex_); bpy.ops.object.transform_apply(location=True)
for o in objs+[balc,wheel]:
    p=(0,Q,0) if o is balc else PIV.get(o.name)
    if p: o.location=(-p[0],-p[1],-p[2]); sel([o]); bpy.ops.object.transform_apply(location=True); piv[o.name]=[p[0],p[2],-p[1]]
import json; json.dump({k:v for k,v in piv.items() if k!='balc'},open(O+'pivots.json','w'))
for o in (past,wheel,balc,*objs): o.data.uv_layers.active=o.data.uv_layers['UVMap']; o.data.uv_layers['UVMap'].active_render=True
sel([past,wheel,balc,*objs,*ex_]); bpy.ops.export_scene.gltf(filepath=O+'late.glb',use_selection=True,export_image_format='WEBP',export_image_quality=82,export_yup=True); print('done',flush=True)
