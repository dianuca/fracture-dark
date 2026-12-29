# What came later: the darkroom behind the wardrobe, the balcony behind the right-hand door, and five old things that still work.
exec(open('/home/claude/dark/src/run1.py').read())
import sys,time
SZ=int(sys.argv[1]); SPP=int(sys.argv[2]); O=sys.argv[3]
for n,c,q in (('bakelite','#17120f',.28),('grille','#3a352e',.5),('creamp','#b8ab8c',.35),('redb','#7a2019',.3),('vinyl','#0b0b0c',.22),('labelr','#a3432c',.6),('leather','#2a1b13',.6),('velvetr','#5c1d22',.95),('steel2','#a2a4a2',.25),('wtray','#b9b6ab',.3),('btray','#3b4c58',.3),('rtray','#8b4038',.3),('bottle','#3a1d0c',.12),('iron','#1f2422',.45),('terra','#8a4a2f',.85),('soil','#1c130c',1),('dressa','#b98f86',.9),('dressb','#8fa0a8',.9),('dressc','#c9b277',.9)): mat(n,c,q)
for n in ('chrome',): mat(n,'#b5b5b2',.18,1)
# ==== darkroom ============================================================================
g='dark'; X0,X1,Y0_,Y1_,H_=1.02,3.60,.55,3.72,2.5
quad('fl',[(X0,Y0_,0),(X0,Y1_,0),(X1,Y1_,0),(X1,Y0_,0)],'lino',g); quad('ce',[(X0,Y0_,H_),(X1,Y0_,H_),(X1,Y1_,H_),(X0,Y1_,H_)],'plaster',g)
def dw(a,b_,z0,z1,m,off=0): quad('dw',[(*a,z0),(*b_,z0),(*b_,z1),(*a,z1)],m,g,(off,z0))
for a,b_ in (((X1,Y0_),(X0,Y0_)),((X0,Y1_),(X1,Y1_)),((X1,Y1_),(X1,Y0_)),((X0,Y0_),(X0,Y1_))): dw(a,b_,0,1.45,'tile'); dw(a,b_,1.45,H_,'plaster')
box('tb',(2.30,Y0_+.31,.865),(2.50,.60,.045),'wood',g,0,.006); box('tf',(2.30,Y0_+.58,.80),(2.46,.022,.10),'cab',g,0)
for x in (1.12,2.30,3.48): [box('tl',(x,y,.42),(.055,.055,.84),'cab',g,2) for y in (Y0_+.08,Y0_+.54)]
box('ts',(2.30,Y0_+.30,.26),(2.36,.50,.025),'wood',g)
for i,(x,h,r_,m) in enumerate(((1.30,.26,.055,'bottle'),(1.45,.22,.048,'bottle'),(1.62,.28,.058,'bottle'),(1.80,.20,.05,'enamel'),(2.62,.25,.055,'bottle'),(2.80,.17,.06,'enamel'))): lathe('bo',[(0,0),(r_,0),(r_,h*.68),(r_*.42,h*.84),(r_*.40,h),(0,h)],(x,Y0_+.24,.273),m,g,24)
# three trays, and a pair of tongs in each
def tray(x,m):
    w,d,h=.36,.46,.055; y=Y0_+.31; box('tr',(x,y,.891),(w-.03,d-.03,.006),m,g,0,.002)
    for q in (-1,1): box('tr',(x+q*(w/2-.006),y,.914),(.012,d,h),m,g,1,.004,(0,q*.18,0)); box('tr',(x,y+q*(d/2-.006),.914),(w,.012,h),m,g,0,.004,(-q*.18,0,0))
    tube('to',[(x-.10,y+.21,.945),(x-.13,y+.12,.960),(x-.15,y-.02,.930)],.003,'steel2',g,6); tube('to',[(x-.115,y+.21,.945),(x-.145,y+.12,.962),(x-.158,y-.02,.930)],.003,'steel2',g,6)
for x,m in ((2.52,'rtray'),(2.08,'wtray'),(1.64,'btray')): tray(x,m)
# enlarger
ex,ey=3.10,Y0_+.31; box('eb',(ex,ey+.0,.897),(.42,.52,.022),'wood',g,1,.005); box('ee',(ex,ey,.9095),(.25,.31,.004),'creamp',g,0,.001); [box('ef',(ex+q*.105,ey,.9135),(.012,.29,.006),'black',g,1,.001) for q in (-1,1)]; [box('ef',(ex,ey+q*.137,.9135),(.222,.012,.006),'black',g,0,.001) for q in (-1,1)]
tube('ec',[(ex,ey-.23,.90),(ex,ey-.225,1.35),(ex,ey-.21,1.86)],.017,'chrome',g,16); box('ea',(ex,ey-.13,1.53),(.07,.17,.06),'bakelite',g,1,.010); lathe('eh',[(0,.34),(.055,.33),(.075,.29),(.085,.20),(.088,.07),(.080,.0),(0,.0)],(ex,ey,1.53),'bakelite',g,40)
for k in range(5): lathe('ew',[(.070-.004*k,.0),(.078-.004*k,-.009),(.070-.004*k,-.018)],(ex,ey,1.53-.018*k),'black',g,36)
lathe('el',[(0,-.03),(.030,-.03),(.034,-.024),(.034,.0),(.05,.004),(0,.004)],(ex,ey,1.435),'chrome',g,32)
# string of prints that never came out
tube('st',[(1.06,Y0_+.13,1.86),(2.3,Y0_+.13,1.80),(3.56,Y0_+.13,1.87)],.0016,'creamp',g,5)
for i,(x,w,h,m) in enumerate(((1.36,.13,.18,'paperw'),(1.62,.18,.13,'photo'),(1.92,.13,.18,'photo2'),(2.72,.18,.13,'paperw'),(2.94,.13,.18,'photo'))): z=1.805+.02*abs(x-2.3); box('pr',(x,Y0_+.13,z-h/2-.004),(w,.0012,h),'paperw',g,0,0,(0,.03*(i%3-1),0)); box('pi',(x,Y0_+.1312,z-h/2-.004),(w-.016,.0012,h-.016),m,g,0,0,(0,.03*(i%3-1),0)); box('pg',(x,Y0_+.13,z+.006),(.010,.012,.035),'wood',g,2,.001)
box('sh',(2.30,Y0_+.10,2.10),(1.3,.18,.022),'wood',g,0,.003); [box('bx',(x,Y0_+.10,2.111+h/2),(w,.14,h),m,g,0,.003) for x,w,h,m in ((1.80,.20,.07,'yellow'),(1.80,.19,.05,'red'),(2.02,.14,.11,'blue'),(2.62,.22,.08,'cab'),(2.85,.12,.13,'creamp'))]
lathe('sl',[(0,.0),(.05,.0),(.055,.02),(.055,.09),(.05,.11),(0,.11)],(2.30,Y0_+.045,1.90),'black',g,28,rot=(-math.pi/2,0,0)); lathe('sg',[(0,.118),(.03,.116),(.044,.108),(.046,.10)],(2.30,Y0_+.045,1.90),'glow','dsafe',28,rot=(-math.pi/2,0,0))
door('ddr',X0-.012,1.35,0,math.pi/2,'trim',g,w=.82,h=2.05,side=1); lathe('bb',[(0,-.10),(.022,-.095),(.03,-.07),(.022,-.04),(.012,-.02),(.012,0)],(2.30,2.2,H_-.12),'glow','dbulb',20); tube('bf',[(2.30,2.2,H_),(2.30,2.2,H_-.06),(2.30,2.2,H_-.12)],.003,'black',g,6); lathe('br',[(0,0),(.04,0),(.035,-.016),(0,-.02)],(2.30,2.2,H_),'enamel',g,20)
lathe('ck',[(0,.02),(.085,.02),(.088,.03),(.096,.03),(.10,.015),(.10,0),(0,0)],(3.42,Y0_+.0,1.62),'black',g,36,rot=(-math.pi/2,0,0)); lathe('cf',[(0,.0225),(.084,.0225)],(3.42,Y0_,1.62),'paperw',g,36,rot=(-math.pi/2,0,0)); box('ch',(3.42,Y0_+.027,1.65),(.006,.002,.06),'black',g,2,0)
sheet('ap',lambda u,v:(X1-.03-.015*math.sin(u*9)*v,1.55+(u-.5)*(.30+.14*v),1.66-v*.95),24,20,'leather',g,.003)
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
g='o_box'; mx,my,mz=4.125,6.085,.4825; box('b',(mx,my,mz+.026),(.082,.112,.052),'wood',g,1,.004); box('v',(mx,my,mz+.0525),(.068,.098,.002),'velvetr',g,1,0); lathe('cy',[(0,.03),(.009,.03),(.009,-.03),(0,-.03)],(mx+.018,my,mz+.056),'brass',g,18,rot=(math.pi/2,0,0)); [box('cm',(mx+.030,my-.026+k*.0065,mz+.0555),(.014,.004,.0012),'steel2',g,0,0) for k in range(9)]; box('tr',(mx-.041,my,mz+.026),(.002,.09,.034),'brass',g,1,0)
g='o_lid'; box('l',(mx+.0,my,mz+.058),(.084,.114,.012),'wood',g,1,.003); box('li',(mx,my,mz+.0515),(.066,.096,.0012),'steel2',g,1,0)
g='o_star'; tube('p',[(mx-.014,my,mz+.053),(mx-.014,my,mz+.07),(mx-.014,my,mz+.085)],.0009,'brass',g,5); v=[(0,0,0)]+[((.020 if k%2==0 else .0085)*math.cos(k*math.pi/5+math.pi/2),0,(.020 if k%2==0 else .0085)*math.sin(k*math.pi/5+math.pi/2)) for k in range(10)]; me=bpy.data.meshes.new('ps'); me.from_pydata(v,[],[(0,k+1,(k+1)%10+1) for k in range(10)]); me.update(); o=add('ps',me,g,'brass'); boxuv(o,2); o.location=(mx-.014,my,mz+.103); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.0025
g='o_key'; tube('k',[(mx,my+.056,mz+.026),(mx,my+.070,mz+.026)],.0025,'brass',g,8); [ball('k2',(mx+q*.009,my+.073,mz+.026),.0085,'brass',1,.35,1,grp=g) for q in (-1,1)]
# a clock over the bed
g='o_clock'; kx,ky,kz=3.10,QY1,1.78; lathe('c',[(0,.028),(.150,.028),(.153,.044),(.170,.044),(.178,.026),(.178,0),(0,0)],(kx,ky,kz),'wood',g,60,rot=(math.pi/2,0,0)); lathe('f',[(0,.0295),(.150,.0295)],(kx,ky,kz),'creamp',g,60,rot=(math.pi/2,0,0)); [box('m',(kx+math.sin(k*math.pi/6)*.128,ky-.0305,kz+math.cos(k*math.pi/6)*.128),(.004 if k%3 else .007,.001,.018 if k%3 else .026),'black',g,2,0,(0,k*math.pi/6,0)) for k in range(12)]
g='o_hour'; box('h',(kx,ky-.034,kz+.034),(.009,.002,.088),'black',g,2,.001); g='o_min'; box('h',(kx,ky-.038,kz+.050),(.006,.002,.124),'black',g,2,.001); lathe('hb',[(0,.006),(.009,.005),(.009,0),(0,0)],(kx,ky-.036,kz),'black',g,18,rot=(math.pi/2,0,0))
OBJ=[k for k in G if k.startswith('o_')]; PIV={'o_camera':None,'o_disc':(rx,ry-.045,rz+.094),'o_arm':(rx-.11,ry+.155,rz+.10),'o_lid':(mx-.041,my,mz+.052),'o_star':(mx-.014,my,mz+.09),'o_key':(mx,my+.06,mz+.026),'o_hour':(kx,ky-.034,kz),'o_min':(kx,ky-.036,kz),'o_reela':(c[0]+.0425,c[1]-.014,c[2]+.062),'o_reelb':(c[0]+.0425,c[1]+.014,c[2]+.062)}
# ==== light, bake, export ====================================================================
D_B=light('DB','POINT',(2.30,2.2,H_-.24),(0,0,0),34,(1,.84,.62),shadow_soft_size=.04); D_R=light('DR','POINT',(2.30,Y0_+.24,1.90),(0,0,0),16,(1,.05,.02),shadow_soft_size=.05); D_E=light('DE','SPOT',(ex,ey,1.40),aim((ex,ey,1.4),(ex,ey+.0001,0)),46,(1,.9,.75),spot_size=.62,spot_blend=.12,shadow_soft_size=.012)
sd=Vector((-.16,1,.115)).normalized(); B_S=light('BS','SUN',(0,Q+5,3),(-sd).to_track_quat('-Z','Y').to_euler(),4.2,(1,.72,.45),angle=.012); B_F=light('BF','AREA',(0,Q+4.6,2.2),aim((0,4.6,2.2),(0,0,1.0)),190,(.7,.8,1),shape='RECTANGLE',size=9,size_y=6)
for q in ('bloom','feast','toys','notes','note','chairC','glass','end','endL','endR'): [setattr(o,'hide_render',True) for o in G.get(q,[])]
for q in ('dsafe','dbulb'): [setattr(o,'visible_shadow',False) for o in G[q]]
def sel(os): bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os]; bpy.context.view_layer.objects.active=os[0]
def join(name):
    os=G[name]; dg=bpy.context.evaluated_depsgraph_get()
    for o in os:
        if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
    sel(os); bpy.ops.object.join() if len(os)>1 else None; o=bpy.context.view_layer.objects.active; o.name=name; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return o
bpy.context.view_layer.update()
for o in G['dark']+G['balc']:
    if len(o.data.polygons)==1: p=o.data.polygons[0]; cc_=o.matrix_world@p.center; t=Vector((2.3,2.1,1.2)) if cc_.y<20 else Vector((0,Q+.8,1.3)); (p.flip(),o.data.update()) if p.normal.dot(t-cc_)<0 else None
if __name__=='__main__' and len(sys.argv)>4 and sys.argv[4]=='look':
    S.cycles.samples=40; S.cycles.use_denoising=True; S.render.resolution_x=760; S.render.resolution_y=430; S.view_settings.view_transform='AgX'; S.view_settings.exposure=.8
    ca=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',ca); S.collection.objects.link(co); S.camera=co; ALL=[LH,LK,LK2,LK4,*LM,D_B,D_R,D_E,B_S,B_F]
    for n,a,b_,on,lens in (('dark',(2.3,2.5,1.5),(2.3,.8,1.05),[D_R,D_E],26),('darkw',(2.3,2.6,1.5),(2.3,.8,1.05),[D_B],26),('balc',(.36,Q+.1,1.5),(-.15,Q+5,1.15),[B_S,B_F],24),('rec',(-3.7,7.05,1.05),(-4.72,6.76,.55),[*LM],35),('tape',(-4.3,3.5,1.25),(-5.16,3.62,1.05),[LK,*LM],35),('box',(3.75,5.85,.75),(4.13,6.09,.52),[LK2],40),('clock',(2.6,10.2,1.7),(3.1,11.35,1.75),[LK4,*LM],35),('cam',(-.2,1.7,1.45),(-.8,2.24,1.4),[LH],35)):
        for q in ALL: q.hide_render=q not in on
        co.location=a; co.rotation_euler=aim(a,b_); ca.lens=lens; S.render.filepath=f'/home/claude/dark/out/R_{n}.png'; bpy.ops.render.render(write_still=True)
    sys.exit()
dark=join('dark'); balc=join('balc'); objs=[join(k) for k in OBJ]; ex_=[join(k) for k in ('dsafe','dbulb')]
def lm(os,margin):
    for o in os: u=o.data.uv_layers.new(name='LM'); o.data.uv_layers.active=u
    sel(os); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0,area_weight=0,correct_aspect=True,scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=margin,rotate=True,margin_method='FRACTION'); bpy.ops.object.mode_set(mode='OBJECT')
lm([dark],.0016); lm([balc],.0016); lm(objs,.002); print([(o.name,len(o.data.polygons)) for o in (dark,balc,*objs)],flush=True)
for m in bpy.data.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.name='BAKE'
S.cycles.samples=SPP; S.cycles.max_bounces=6; S.cycles.diffuse_bounces=6; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.02; S.cycles.sample_clamp_indirect=4; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False
bk_=S.render.bake; bk_.use_pass_direct=True; bk_.use_pass_indirect=True; bk_.use_pass_color=False; bk_.margin=6; bk_.use_clear=False; b.inputs['Emission Strength'].default_value=0
ALL=[LH,LK,LK2,LK4,*LM,D_B,D_R,D_E,B_S,B_F]
for k,os,LS,sz in (('dark',[dark],{'moon':[D_B],'lamp':[D_R],'hall':[D_E]},SZ),('balc',[balc],{'moon':[B_S],'lamp':[B_F],'hall':[]},SZ),('objs',objs,{'moon':LM,'lamp':[LK,LK2,LK4],'hall':[LH]},SZ//2)):
    if 'objs' in sys.argv and k!='objs': continue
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
for o in objs+[balc]:
    p=(0,Q,0) if o is balc else PIV.get(o.name)
    if p: o.location=(-p[0],-p[1],-p[2]); sel([o]); bpy.ops.object.transform_apply(location=True); piv[o.name]=[p[0],p[2],-p[1]]
import json; json.dump({k:v for k,v in piv.items() if k!='balc'},open(O+'pivots.json','w'))
for o in (dark,balc,*objs): o.data.uv_layers.active=o.data.uv_layers['UVMap']; o.data.uv_layers['UVMap'].active_render=True
sel([dark,balc,*objs,*ex_]); bpy.ops.export_scene.gltf(filepath=O+'late.glb',use_selection=True,export_image_format='WEBP',export_image_quality=82,export_yup=True); print('done',flush=True)
