# The house, in metres. x across the hall, y along it, z up. The kitchen is on the left.
import bpy, numpy as np, math, random
from mathutils import Vector, Matrix, Euler
T='/home/claude/dark/tex/'; RND=random.Random(5)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
MAT={}; SCALE=dict(floor=2,wood=1.3,trim=1.5,green=1.5,cab=1.5,paper=1.25,paperclean=1.25,plaster=2.6,tile=1,lino=1.2,linen=.35,wool=.4,runner=1,stars=1.5,quilt=1.1,fur=.25,kidphoto=1,drawA=1,drawB=1,drawC=1)
def mat(n,color=None,rough=.4,metal=0,tex=True,emit=None):
    if n in MAT: return MAT[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    if color is None:
        def im(s,cs):
            i=bpy.data.images.load(T+n+s+'.png'); i.colorspace_settings.name=cs; t=nt.nodes.new('ShaderNodeTexImage'); t.image=i; return t
        nt.links.new(im('_c','sRGB').outputs[0],b.inputs['Base Color']); sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(im('_r','Non-Color').outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[1],b.inputs['Roughness'])
        nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(im('_n','Non-Color').outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],b.inputs['Normal'])
    else: b.inputs['Base Color'].default_value=(*[(int(color[i:i+2],16)/255)**2.2 for i in (1,3,5)],1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    MAT[n]=m; return m
import os
if not os.path.exists(T+'kidphoto_c.png'):
    import shutil; [shutil.copy(T+'paper'+q+'.png',T+'kidphoto'+q+'.png') for q in ('_c','_n','_r')]
for n in SCALE: mat(n)
mat('brass','#7d6233',.42,1); mat('steel','#8b8d8c',.32,1); mat('ceramic','#c9c4b6',.22); mat('black','#141312',.5); mat('paperw','#b9b19c',.9); mat('photo','#4d473d',.35); mat('photo2','#3a3b3a',.35); mat('wilt','#3b2c1e',.9); mat('candle','#c8bd9c',.5); mat('crumb','#7a5a34',.9); mat('dark','#050505',1); mat('glow','#ffffff',1); mat('glass','#ffffff',.05); mat('shade','#5f6a5c',.45); mat('enamel','#a8aca4',.25); mat('red','#6e2c26',.5); mat('blue','#33475a',.5); mat('yellow','#a5813c',.5); mat('sheet','#a9a598',.9); mat('eye','#0a0908',.15); mat('skin','#9a7a62',.7); mat('hair','#1d1510',.8); mat('coatk','#7d3a2e',.9); mat('dome','#c9b48c',.5); mat('petal','#d8d2c2',.7); mat('stem','#4c6236',.7); mat('pollen','#b98a34',.8)
G={}                                                             # group name -> objects
def add(name,me,group,m,uvs=None,bevel=0,shift=True):
    o=bpy.data.objects.new(name,me); S.collection.objects.link(o); me.materials.append(MAT[m]); G.setdefault(group,[]).append(o)
    if bevel: k=o.modifiers.new('b','BEVEL'); k.width=bevel; k.segments=2; k.limit_method='ANGLE'; k.harden_normals=False
    o['s']=SCALE.get(m,1); o['off']=(RND.random(),RND.random()) if shift else (0,0); return o
def boxuv(o,axis):                                               # axis = the way the grain runs
    me=o.data; uv=me.uv_layers.new(name='UVMap'); s=o['s']; a,b=o['off']; co=[v.co for v in me.vertices]
    for p in me.polygons:
        n=p.normal; k=max(range(3),key=lambda i:abs(n[i])); ax=[i for i in range(3) if i!=k]; g=axis if axis in ax else (1 if k==0 else 0); h=[i for i in ax if i!=g][0]
        for l in p.loop_indices: c=co[me.loops[l].vertex_index]; uv.data[l].uv=(c[g]/s+a,c[h]/s+b)
def box(name,c,d,m,group,axis=0,bevel=.003,rot=None,shift=True):
    x,y,z=[q/2 for q in d]; v=[(i*x,j*y,k*z) for i in (-1,1) for j in (-1,1) for k in (-1,1)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=add(name,me,group,m,bevel=min(bevel,min(d)*.3),shift=shift); boxuv(o,axis); o.location=c
    if rot: o.rotation_euler=rot
    return o
def quad(name,p,m,group,uv=None,div=1):                          # a wall sheet: p = 4 corners, uv in metres
    me=bpy.data.meshes.new(name); me.from_pydata(p,[],[(0,1,2,3)]); me.update(); o=add(name,me,group,m,shift=False); u=me.uv_layers.new(name='UVMap'); s=o['s']; a=Vector(p[1])-Vector(p[0]); b=Vector(p[3])-Vector(p[0]); base=uv or (0,0)
    for l,q in zip(me.polygons[0].loop_indices,[(0,0),(a.length,0),(a.length,b.length),(0,b.length)]): u.data[l].uv=((q[0]+base[0])/s,(q[1]+base[1])/s)
    return o
def outward(me):
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-6); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); me.update()
def lathe(name,prof,c,m,group,n=40,sx=1,sy=1,rot=None):
    v=[];f=[];k=len(prof)
    for i in range(n): a=i/n*2*math.pi; v+=[(r*math.cos(a)*sx,r*math.sin(a)*sy,z) for r,z in prof]
    for i in range(n):
        j=(i+1)%n
        for q in range(k-1): f.append((i*k+q,j*k+q,j*k+q+1,i*k+q+1))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.validate(); outward(me); o=add(name,me,group,m); boxuv(o,2); [setattr(p,'use_smooth',True) for p in me.polygons]; o.location=c
    if rot: o.rotation_euler=rot
    return o
def tube(name,pts,r,m,group,n=10):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
    for b,p in zip(sp.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    cu.bevel_depth=r; cu.bevel_resolution=3; cu.resolution_u=8; cu.use_fill_caps=True; t=bpy.data.objects.new(name,cu); S.collection.objects.link(t); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); me.materials.clear()
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
    o=add(name,me,group,m); boxuv(o,2); [setattr(p,'use_smooth',True) for p in me.polygons]; return o
def sheet(name,fn,nu,nv,m,group,thick=.004):
    v=[fn(i/nu,j/nv) for i in range(nu+1) for j in range(nv+1)]; f=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=add(name,me,group,m); boxuv(o,2); [setattr(p,'use_smooth',True) for p in me.polygons]; k=o.modifiers.new('s','SOLIDIFY'); k.thickness=thick; return o
def door(name,cx,cy,cz,face,m,group,w=.80,h=2.04,gap=.012,knob='brass',side=1,frame=True,fg=None):   # face: rotation about z; local front = -y
    parts=[]; R_=Matrix.Rotation(face,4,'Z'); W=lambda p:Vector((cx,cy,cz))+R_@Vector(p); B=lambda n,c,d,ax,mm=m,bv=.004:parts.append(box(name+n,W(c),d,mm,(fg if fg and n[0]=='f' else group),ax,bv,(0,0,face)))
    st=.11; H=h-gap; zb=gap
    for sx in (-1,1): B('st',(sx*(w/2-st/2),0,zb+H/2),(st,.042,H),2)
    rails=[(zb+.11,.22),(zb+.86,.17),(zb+H-.065,.13)]
    for z,d in rails: B('ra',(0,0,z),(w-2*st,.040,d),0)
    B('mu',(0,0,zb+.22+(.86-.085-.22)/2),(.10,.040,.86-.085-.22),2); B('mu2',(0,0,(zb+.945+zb+H-.13)/2),(.10,.040,H-.13-.945),2)
    for sx in (-1,1):
        for z0,z1 in ((.22,.775),(.945,H-.13)):
            pw=(w-2*st-.10)/2; x=sx*(.05+pw/2); B('pa',(x,.008,zb+(z0+z1)/2),(pw,.014,z1-z0),2); B('pf',(x,.002,zb+(z0+z1)/2),(pw-.07,.016,z1-z0-.07),2,bv=.006)
    kx=side*(w/2-.055); parts.append(lathe(name+'kn',[(0,.066),(.018,.064),(.027,.052),(.027,.044),(.012,.030),(.010,.008),(.026,.006),(.026,0),(0,0)],W((kx,-.021,zb+.98)),knob,group,24,rot=Euler((math.pi/2,0,face),'XYZ'))); B('kp',(kx,-.0225,zb+.94),(.05,.003,.20),2,knob,.001); B('kh',(kx,-.0245,zb+.885),(.009,.002,.022),2,'dark',.001)
    if frame:
        fw=.095
        for sx in (-1,1): B('f1',(sx*(w/2+.012+fw/2),-.012,(h+.0)/2),(fw,.10,h+.012),2,'trim'); B('f2',(sx*(w/2+.012+fw-.012),-.03,(h+.05)/2),(.024,.10,h+.09),2,'trim',.007)
        B('f3',(0,-.012,h+.012+fw/2),(w+.024+2*fw,.10,fw),0,'trim'); B('f4',(0,-.03,h+.012+fw-.012),(w+.024+2*fw+.0,.10,.024),0,'trim',.007)
    return parts
HW=.86; HH=2.74; Y0,Y1=-2.2,9.6; KX0,KX1=-5.15,-1.02; KY0,KY1=1.15,5.45; DY0,DY1=2.75,3.70; DH=2.08; WZ=1.02
CX0,CX1=1.02,4.50; CY0,CY1=3.90,7.45; CD0,CD1=4.90,5.80; CH=2.6; CW0,CW1,CB,CT=4.72,5.98,.92,2.02
# ---- hall shell
quad('hfloor',[(-HW,Y0,0),(-HW,Y1,0),(HW,Y1,0),(HW,Y0,0)],'floor','shell')
quad('hceil',[(-HW,Y0,HH),(HW,Y0,HH),(HW,Y1,HH),(-HW,Y1,HH)],'plaster','shell')
quad('hback',[(-HW,Y0,0),(HW,Y0,0),(HW,Y0,HH),(-HW,Y0,HH)][::-1],'paper','shell')
def wall(side,a,b,z0,z1,m,name,grp='shell'):                     # hall wall sheet facing inwards
    x=side*HW; p=[(x,a,z0),(x,b,z0),(x,b,z1),(x,a,z1)]; p=p if side<0 else [p[1],p[0],p[3],p[2]]; quad(name,p,m,grp,(a if side<0 else -b,z0))
def wains(side,a,b,grp='trimh'):
    x=side*(HW-.008); wall(side,a,b,0,WZ,'green','ws'); L=b-a
    if L<.05: return
    box('sk',(side*(HW-.013),(a+b)/2,.085),(.026,L,.17),'green',grp,1,.006); box('ra1',(side*(HW-.018),(a+b)/2,WZ),(.036,L,.05),'green',grp,1,.012); box('ra2',(side*(HW-.008),(a+b)/2,WZ-.075),(.016,L,.09),'green',grp,1); box('ra3',(side*(HW-.008),(a+b)/2,.215),(.016,L,.09),'green',grp,1)
    n=max(1,round(L/.52))
    for i in range(n+1): y=a+(L)*i/n; y=min(max(y,a+.045),b-.045); box('ms',(x,y,.595),(.016,.09,.67),'green',grp,2)
def run(side,a,b): wains(side,a,b); wall(side,a,b,WZ,HH,'paper','wp'); box('cor',(side*(HW-.03),(a+b)/2,HH-.045),(.06,b-a,.09),'plaster','trimh',1,.02)
OX0,OX1=-5.15,-1.02; OY0,OY1=6.0,9.45; OD0,OD1=6.75,7.70; OW0,OW1,OB,OT=6.55,8.95,.62,2.28
QX0,QX1=1.02,5.0; QY0,QY1=7.65,11.35; QD0,QD1=8.05,8.95; QW0,QW1,QB,QT=8.70,10.30,.80,2.15
SD=[(-1,-.75),(1,1.35)]               # shut doors along the hall
for side in (-1,1):
    cuts=sorted([(y-.41-.107,y+.41+.107) for s,y in SD if s==side]+([(DY0-.107,DY1+.107),(OD0-.107,OD1+.107)] if side<0 else [(CD0-.107,CD1+.107),(QD0-.107,QD1+.107)])); a=Y0
    for c0,c1 in cuts:
        run(side,a,c0); top=2.05+.107; wall(side,c0,c1,top,HH,'paper','wt'); box('cor',(side*(HW-.03),(c0+c1)/2,HH-.045),(.06,c1-c0,.09),'plaster','trimh',1,.02); a=c1
    run(side,a,Y1)
for i,(s,y) in enumerate(SD): door(f'sd{i}',s*(HW+.012),y,0,(math.pi/2 if s<0 else -math.pi/2),'trim','trimh',w=.82,h=2.05,side=1 if i%2 else -1)
# doorway to the kitchen: lining and architrave
for y in (DY0,DY1): box('li',((-HW+KX1)/2,y+(-.012 if y==DY0 else .012),DH/2),(KX1*-1-HW+.03,.024,DH),'trim','trimh',2)
box('lt',((-HW+KX1)/2,(DY0+DY1)/2,DH+.012),(KX1*-1-HW+.03,DY1-DY0+.05,.024),'trim','trimh',1); quad('thr',[(KX1,DY0,.002),(KX1,DY1,.002),(-HW,DY1,.002),(-HW,DY0,.002)],'wood','shell')
for X,sg in ((-HW,1),(KX1,-1)):
    for y,q in ((DY0,-1),(DY1,1)): box('ar',(X+sg*.012,y+q*.055,(DH+.1)/2),(.03,.10,DH+.1),'trim','trimh',2,.008)
    box('at',(X+sg*.012,(DY0+DY1)/2,DH+.055),(.03,DY1-DY0+.21,.10),'trim','trimh',1,.008)
wall(-1,DY0-.107,DY1+.107,DH+.1,HH,'paper','wk')
for y in (CD0,CD1): box('li',((HW+CX0)/2,y+(-.012 if y==CD0 else .012),DH/2),(CX0-HW+.03,.024,DH),'trim','trimh',2)
box('lt',((HW+CX0)/2,(CD0+CD1)/2,DH+.012),(CX0-HW+.03,CD1-CD0+.05,.024),'trim','trimh',1); quad('thr2',[(HW,CD0,.002),(HW,CD1,.002),(CX0,CD1,.002),(CX0,CD0,.002)],'wood','shell')
for X,sg in ((HW,-1),(CX0,1)):
    for y,q in ((CD0,-1),(CD1,1)): box('ar',(X+sg*.012,y+q*.055,(DH+.1)/2),(.03,.10,DH+.1),'trim','trimh',2,.008)
    box('at',(X+sg*.012,(CD0+CD1)/2,DH+.055),(.03,CD1-CD0+.21,.10),'trim','trimh',1,.008)
# runner, rucked at one place
def rn(u,v): y=-1.6+u*9.4; x=(v-.5)*.76+.02*math.sin(y*.7); r=.022*math.exp(-((y-1.7+.25*x)/.09)**2)+.014*math.exp(-((y-1.95-.2*x)/.07)**2); return (x,y,.007+r)
o=sheet('runner',rn,420,14,'runner','trimh',.006); uv=o.data.uv_layers[0]
for p in o.data.polygons:
    for l in p.loop_indices: c=o.data.vertices[o.data.loops[l].vertex_index].co; uv.data[l].uv=(c.y/1.0,c.x/.80+.5)
# pictures: the family, and the ghost of one that was taken down
def frame(y,z,w,h,side,m='photo',tilt=0):
    x=side*(HW-.012); e=(tilt,0,0)
    for q in (-1,1): box('fr',(x,y+q*(w/2-.011)*math.cos(tilt),z+q*(w/2-.011)*math.sin(tilt)),(.022,.022,h),'wood','small',2,.004,e); box('fr',(x,y-q*(h/2-.011)*math.sin(tilt),z+q*(h/2-.011)*math.cos(tilt)),(.022,w,.022),'wood','small',1,.004,e)
    box('mt',(x+side*.004,y,z),(.006,w-.04,h-.04),'paperw','small',1,0,e); box('ph',(x+side*.0005,y,z),(.006,w-.13,h-.13),m,'small',1,0,e)
frame(4.55,1.62,.30,.38,1); frame(4.12,1.55,.22,.28,1,'photo2',.04); 
MY,MZ,MW,MH=2.42,1.50,.54,.80                                    # the mirror: only its frame; the glass is made in the browser
for q in (-1,1): box('mr',(HW-.018,MY+q*(MW/2+.025),MZ),(.034,.055,MH+.10),'wood','small',2,.010); box('mr',(HW-.018,MY,MZ+q*(MH/2+.025)),(.034,MW+.10,.055),'wood','small',1,.010)
frame(6.35,1.6,.3,.38,1,'photo2'); frame(7.2,1.64,.24,.3,1)
quad('ghost',[(HW-.0015,3.62,1.36),(HW-.0015,3.20,1.36),(HW-.0015,3.20,1.90),(HW-.0015,3.62,1.90)],'paperclean','small',(.38,1.36)); lathe('nail',[(0,.02),(.004,.02),(.004,.018),(.0015,.017),(.0015,0)],(HW,3.41,1.86),'steel','small',10,rot=(0,-math.pi/2,0))
# coat rail: many hooks, one coat
box('cr',(-HW+.014,1.35,1.72),(.028,1.25,.11),'green','small',1,.006)
for i in range(6): y=.85+i*.2; tube('hk',[(-HW+.028,y,1.71),(-HW+.075,y,1.695),(-HW+.085,y,1.725)],.0045,'brass','small')
def coat(u,v):
    a=u*2*math.pi; z=1.70-v*1.12; sh=min(1,v/.10)**.6; w=.055+.155*sh+.05*v; d=.03+.05*sh+.03*v; f=1+.10*v*math.sin(a*7+v*2)+.05*math.sin(a*3+1+v*4); return (-HW+.105+.02*v+d*math.cos(a)*f,1.65+w*math.sin(a)*f*(1-.12*math.sin(v*3)),z+.012*math.sin(a*5)*v)
sheet('coat',coat,72,40,'wool','small',.006)
for q in (-1,1): 
    def sl(u,v,q=q): a=u*2*math.pi; r=.052*(1-.16*v)*(1+.10*math.sin(v*17+a)+.05*math.sin(a*3)); return (-HW+.115+r*math.cos(a)*.8+.03*v,1.65+q*(.185+.055*math.sin(v*1.6))+r*math.sin(a),1.60-v*.60)
    sheet('sleeve',sl,24,30,'wool','small',.005)
# hall lamp, lit; and the dead one further on
def lamp(y,on): lathe('rose',[(0,0),(.055,0),(.05,-.02),(.012,-.03),(0,-.03)],(0,y,HH),'enamel','small'); tube('flex',[(0,y,HH-.03),(0,y,HH-.24),(0.002,y,HH-.44)],.003,'black','small',6); lathe('shd',[(.018,0),(.03,-.02),(.12,-.09),(.165,-.13),(.16,-.13),(.115,-.085),(.026,-.012),(.018,-.004)],(0,y,HH-.42),'shade','small',48); lathe('bulb'+('on' if on else 'off'),[(0,-.125),(.022,-.118),(.03,-.095),(.024,-.065),(.013,-.045),(.013,-.01)],(0,y,HH-.42),'glow' if on else 'ceramic','bulbh' if on else 'small',20)
lamp(.55,1); lamp(6.0,0)
# ---- kitchen shell
WY0,WY1,WB,WT=2.55,3.95,.98,2.25; KH=2.62; HT=1.28
quad('kfloor',[(KX0,KY0,0),(KX0,KY1,0),(KX1,KY1,0),(KX1,KY0,0)],'lino','shell'); quad('kceil',[(KX0,KY0,KH),(KX1,KY0,KH),(KX1,KY1,KH),(KX0,KY1,KH)],'plaster','shell')
def kq(name,a,b,z0,z1,m,off=0): quad(name,[(*a,z0),(*b,z0),(*b,z1),(*a,z1)],m,'shell',(off,z0))
def kwall(name,a,b,off=0,z0=0,z1=KH):
    if z0<HT: kq(name+'t',a,b,z0,min(HT,z1),'tile',off)
    if z1>HT: kq(name+'p',a,b,max(HT,z0),z1,'plaster',off)
kwall('k+y',(KX1,KY1)[::1],(KX0,KY1)); kwall('k-y',(KX0,KY0),(KX1,KY0))
kwall('kw1',(KX0,KY1),(KX0,WY1)); kwall('kw2',(KX0,WY0),(KX0,KY0),.1); kwall('kw3',(KX0,WY1),(KX0,WY0),.5,0,WB); kwall('kw4',(KX0,WY1),(KX0,WY0),.5,WT,KH)
kwall('ke1',(KX1,KY0),(KX1,DY0-.1)); kwall('ke2',(KX1,DY1+.1),(KX1,KY1),.3); kwall('ke3',(KX1,DY0-.1),(KX1,DY1+.1),.2,DH+.1,KH)
for a,b,off in (((KX1,KY1-.008),(KX0,KY1-.008),0),((KX0,KY0+.008),(KX1,KY0+.008),0)): box('tr',((KX0+KX1)/2,a[1],HT),(KX1-KX0,.016,.03),'green','kit',0,.005)
for a,b in ((KY0,WY0-.08),(WY1+.08,KY1)): box('tr',(KX0+.008,(a+b)/2,HT),(.016,b-a,.03),'green','kit',1,.005)
# window: reveal, frame, glazing bars, sill
D=.16
quad('r1',[(KX0,WY0,WB),(KX0,WY0,WT),(KX0-D,WY0,WT),(KX0-D,WY0,WB)],'plaster','shell'); quad('r2',[(KX0-D,WY1,WB),(KX0-D,WY1,WT),(KX0,WY1,WT),(KX0,WY1,WB)],'plaster','shell'); quad('r3',[(KX0,WY0,WT),(KX0,WY1,WT),(KX0-D,WY1,WT),(KX0-D,WY0,WT)],'plaster','shell')
box('sill',(KX0-.03,(WY0+WY1)/2,WB-.012),(.30,WY1-WY0+.14,.03),'trim','kit',1,.008); wx=KX0-D+.03
for y in (WY0+.03,WY1-.03,(WY0+WY1)/2): box('wf',(wx,y,(WB+WT)/2),(.045,.06 if y!=(WY0+WY1)/2 else .075,WT-WB),'trim','kit',2)
for z in (WB+.03,WT-.03,WB+.86): box('wb',(wx,(WY0+WY1)/2,z),(.045 if z!=WB+.86 else .03,WY1-WY0,.06 if z!=WB+.86 else .032),'trim','kit',1)
quad('pane',[(wx,WY0,WB),(wx,WY1,WB),(wx,WY1,WT),(wx,WY0,WT)],'glass','pane')
tube('rod',[(KX0+.09,WY0-.28,WT+.10),(KX0+.09,3.2,WT+.095),(KX0+.09,WY1+.28,WT+.10)],.009,'brass','kit')
for q,(a,b) in enumerate(((WY0-.24,WY0+.20),(WY1-.16,WY1+.24))):
    def cu(u,v,a=a,b=b,q=q): g=1-.16*math.sin(min(1,v)*2.4); y=(a+b)/2+(u-.5)*(b-a)*g; return (KX0+.09+.030*math.sin(u*math.pi*2*6.5+.6*math.sin(v*3)+q)*(.55+.45*v)+.008*math.sin(u*31+v*5),y,WT+.09-v*1.62)
    sheet('curtain',cu,110,36,'linen','kit',.002)
# units along the +y wall, right to left from the hall side
def unit(x0,x1): 
    box('ub',((x0+x1)/2,KY1-.29,.47),(x1-x0,.56,.76),'cab','kit',2); box('kick',((x0+x1)/2,KY1-.26,.045),(x1-x0,.50,.09),'black','kit'); n=round((x1-x0)/.5)
    for i in range(n):
        w=(x1-x0)/n; x=x0+w*(i+.5); box('dr',(x,KY1-.58,.77),(w-.012,.022,.13),'cab','kit',0,.006); box('do',(x,KY1-.58,.395),(w-.012,.022,.59),'cab','kit',2,.006); box('dp',(x,KY1-.593,.395),(w-.14,.006,.45),'cab','kit',2,.003); tube('hd',[(x-.05,KY1-.592,.77),(x-.045,KY1-.615,.77),(x+.045,KY1-.615,.77),(x+.05,KY1-.592,.77)],.005,'brass','kit',6); tube('hd',[(x+(.17 if i%2==0 else -.17),KY1-.592,.62),(x+(.17 if i%2==0 else -.17),KY1-.615,.61),(x+(.17 if i%2==0 else -.17),KY1-.615,.54),(x+(.17 if i%2==0 else -.17),KY1-.592,.53)],.005,'brass','kit',6)
unit(-4.55,-1.85); box('top1',(-4.02,KY1-.30,.87),(1.1,.62,.038),'wood','kit',0,.006); box('top2',(-2.31,KY1-.30,.87),(1.0,.62,.038),'wood','kit',0,.006); 
box('sk1',(-3.14,KY1-.555,.875),(.66,.05,.05),'ceramic','kit',0,.012); box('sk2',(-3.14,KY1-.04,.875),(.66,.08,.05),'ceramic','kit',0,.012); [box('sk3',(x,KY1-.30,.875),(.05,.56,.05),'ceramic','kit',1,.012) for x in (-3.445,-2.835)]; box('sk4',(-3.14,KY1-.30,.70),(.60,.5,.02),'ceramic','kit')
tube('tap',[(-3.14,KY1-.05,.90),(-3.14,KY1-.05,1.12),(-3.14,KY1-.14,1.20),(-3.14,KY1-.23,1.15),(-3.14,KY1-.24,1.10)],.011,'steel','kit'); [lathe('tk',[(0,.05),(.022,.048),(.022,.036),(.008,.032),(.008,0),(0,0)],(-3.14+q*.09,KY1-.05,.90),'steel','kit',12) for q in (-1,1)]
mug=[(0,.006),(.034,.006),(.037,.02),(.037,.092),(.040,.092),(.041,.02),(.036,0),(0,0)]
def mugs(x,y,z,g,r=0): lathe('mug',mug,(x,y,z),'ceramic',g,28); tube('mh',[(x+.038*math.cos(r),y+.038*math.sin(r),z+.075),(x+.068*math.cos(r),y+.068*math.sin(r),z+.066),(x+.062*math.cos(r),y+.062*math.sin(r),z+.03),(x+.038*math.cos(r),y+.038*math.sin(r),z+.02)],.0045,'ceramic',g,6)
mugs(-2.62,KY1-.32,.889,'small',2.3)
lathe('kettle',[(0,.0),(.10,.0),(.112,.02),(.108,.09),(.07,.145),(.03,.158),(.012,.165),(.014,.18),(0,.185)],(-4.05,KY1-.30,.889),'enamel','small',36); tube('kh',[(-4.14,KY1-.30,1.02),(-4.13,KY1-.30,1.13),(-3.97,KY1-.30,1.13),(-3.96,KY1-.30,1.02)],.008,'black','small'); tube('ks',[(-3.96,KY1-.30,.95),(-3.90,KY1-.30,.99),(-3.87,KY1-.30,1.05)],.014,'enamel','small')
box('sh',(-3.2,KY1-.11,1.62),(2.0,.20,.026),'wood','kit',0,.004); [box('sb',(x,KY1-.09,1.55),(.024,.15,.12),'wood','kit',2) for x in (-4.05,-3.2,-2.35)]
plate=[(0,.008),(.075,.008),(.10,.016),(.128,.022),(.130,.019),(.10,.010),(.078,.002),(.06,0),(0,0)]
for i in range(6): lathe('ps',plate,(-3.75,KY1-.115,1.633+i*.0105),'ceramic','small',36,sx=.72,sy=.72)
for i,x in enumerate((-3.35,-3.2,-3.05)): lathe('jar',[(0,0),(.04,0),(.043,.01),(.043,.11),(.036,.125),(.038,.14),(0,.142)],(x,KY1-.11,1.633),['enamel','shade','enamel'][i],'small',24)
mugs(-2.72,KY1-.11,1.633,'small',-1.2)
# fridge, calendar, clock
box('fd',(-1.42,KY1-.33,.82),(.62,.60,1.62),'enamel','kit',2,.035); box('fl',(-1.42,KY1-.633,1.27),(.60,.03,.62),'enamel','kit',2,.012); box('fl2',(-1.42,KY1-.633,.51),(.60,.03,.86),'enamel','kit',2,.012); [box('fh',(-1.66,KY1-.665,z),(.02,.03,h),'steel','kit',2,.006) for z,h in ((1.12,.22),(.82,.22))]; box('nt',(-1.36,KY1-.650,1.36),(.10,.002,.13),'paperw','kit',2,0,(0,.06,0)); box('nt2',(-1.52,KY1-.650,1.42),(.08,.002,.08),'paperw','kit',2,0,(0,-.04,0))
box('cal',(KX0+.004,4.62,1.62),(.006,.24,.34),'paperw','small',2,0); box('calp',(KX0+.008,4.62,1.70),(.004,.22,.16),'photo2','small',2,0)
lathe('clk',[(0,.02),(.125,.02),(.128,.035),(.14,.035),(.145,.02),(.145,0),(0,0)],(KX0,1.86,1.92),'black','small',48,rot=(0,math.pi/2,0)); lathe('clf',[(0,.0225),(.122,.0225),(.122,.021)],(KX0,1.86,1.92),'paperw','small',48,rot=(0,math.pi/2,0)); [box('ch',(KX0+.026,1.86+math.sin(a)*l*.42,1.92+math.cos(a)*l*.42),(.003,.007,l),'black','small',2,0,(-a,0,0)) for a,l in ((1.9,.07),(-.35,.10))]
# table, 1.35 x .80
TX,TY,TZ=-3.18,3.24,.755; g='kit'
box('tt',(TX,TY,TZ-.016),(.82,1.36,.032),'wood',g,1,.006); [box('ap',(TX+q*.34,TY,TZ-.075),(.022,1.16,.085),'wood',g,1) for q in (-1,1)]; [box('ap',(TX,TY+q*.60,TZ-.075),(.66,.022,.085),'wood',g,0) for q in (-1,1)]; [box('tl',(TX+a*.345,TY+b*.605,(TZ-.032)/2),(.055,.055,TZ-.032),'wood',g,2,.008) for a in (-1,1) for b in (-1,1)]
def chair(name,x,y,rz,grp):
    R_=Matrix.Rotation(rz,4,'Z'); W=lambda p:Vector((x,y,0))+R_@Vector(p); Bx=lambda c,d,ax=2,tilt=0,bv=.006:box(name,W(c),d,'wood',grp,ax,bv,Euler((tilt,0,rz),'XYZ'))     # faces -y; back at +y
    Bx((0,0,.445),(.40,.40,.028),0,bv=.011); [Bx((a*.165,-.165,.215),(.034,.034,.43)) for a in (-1,1)]; [Bx((a*.17,.19,.45),(.034,.030,.90),2,-.05) for a in (-1,1)]
    [Bx((0,.176+.05*(z-.45)+.012,z),(.31,.018,h),0) for z,h in ((.60,.05),(.72,.05),(.85,.075))]; [Bx((a*.165,0,.20),(.02,.32,.024),1) for a in (-1,1)]; Bx((0,-.165,.27),(.31,.02,.024),0)
chair('cA',TX,TY-.70,math.pi,'chairA')                            # the empty place, pushed in
chair('cB',TX+.16,TY+1.02,-.38,'chairB')                          # the used one, pushed back
chair('cC',TX-.02,TY-.94,math.pi+.30,'chairC')                    # the empty place, as it was
def setting(y,s,used):
    lathe('pl',plate,(TX,y,TZ),'ceramic','small',56); X_=TX
    if used: box('fk',(X_+.03,y+.01,TZ+.021),(.016,.17,.003),'steel','small',1,.001,(0,.06,.7)); [box('cb',(X_+RND.uniform(-.05,.05),y+RND.uniform(-.05,.05),TZ+.011),(.006,.005,.004),'crumb','small',0,.001,(0,0,RND.random()*3)) for _ in range(16)]
    else: box('fk',(X_-s*.17,y,TZ+.003),(.014,.185,.003),'steel','small',1,.001)
    box('kn',(X_+s*.17,y,TZ+.003),(.013,.20,.003),'steel','small',1,.001,(0,0,.03 if not used else .25))
setting(TY-.45,1,0); setting(TY+.44,-1,1)
glassp=[(0,.006),(.029,.006),(.033,.108),(.0345,.108),(.031,0),(0,0)]; lathe('g1',glassp,(TX+.22,TY-.26,TZ),'glass','glass',36); lathe('g2',glassp,(TX-.21,TY+.24,TZ),'glass','glass',36); lathe('water',[(0,.007),(.0285,.007),(.0305,.052),(0,.052)],(TX-.21,TY+.24,TZ),'glass','glass',36)
lathe('vase',[(0,.004),(.03,.004),(.046,.05),(.04,.10),(.018,.15),(.022,.175),(.019,.175),(.015,.15),(.036,.10),(0,.02)],(TX+.04,TY+.0,TZ),'shade','small',36)
for i in range(5):
    a=i*1.26+.3; r=.09+.03*(i%3); z=.33-.05*(i%2); p=[(TX+.04,TY,TZ+.15),(TX+.04+.02*math.cos(a),TY+.02*math.sin(a),TZ+.24),(TX+.04+r*.6*math.cos(a),TY+r*.6*math.sin(a),TZ+z),(TX+.04+r*math.cos(a),TY+r*math.sin(a),TZ+z-.07)]; tube('stm',p,.0018,'wilt','wilt',5); lathe('hdf',[(0,.0),(.012,-.006),(.022,-.022),(.013,-.034),(0,-.03)],p[-1],'wilt','wilt',9,sx=1,sy=.8,rot=(.5*math.cos(a),.4,a))
for i in range(7): a=RND.random()*6.3; r=.06+RND.random()*.13; box('pt',(TX+.04+r*math.cos(a),TY+r*math.sin(a),TZ+.002),(.018,.010,.0015),'wilt','wilt',0,0,(RND.uniform(-.2,.2),RND.uniform(-.2,.2),a))
NA=-.42; NC=Vector((TX+.175,TY+.115,TZ)); nu=Vector((-math.sin(NA),math.cos(NA),0)); nv=Vector((-math.cos(NA),-math.sin(NA),0)); box('env',NC+Vector((0,0,.0012)),(.165,.25,.0016),'paperw','small',1,.0004,(0,0,NA)); kp=lambda a,b_,z=.0045: tuple(NC+nu*a+nv*b_+Vector((0,0,z)))
tube('key',[kp(-.028,-.052),kp(.030,-.052)],.0022,'brass','small',8); lathe('kr',[(.0065,0),(.0115,.0),(.0115,.0032),(.0065,.0032),(.0065,0)],kp(-.039,-.052,.003),'brass','small',22); [box('kb',kp(a,-.0575,.0046),(.0095,.0035,.0024),'brass','small',0,0,(0,0,NA)) for a in (.022,.029)]
quad('note',[kp(-.118,-.034,.0024),kp(.118,-.034,.0024),kp(.118,.078,.0024),kp(-.118,.078,.0024)],'paperw','note'); u_=G['note'][0].data.uv_layers['UVMap']; [setattr(u_.data[l],'uv',q) for l,q in zip(G['note'][0].data.polygons[0].loop_indices,((0,0),(1,0),(1,1),(0,1)))]
# pendant over the table
tube('pf',[(TX,TY,KH),(TX,TY,2.1),(TX,TY,1.72)],.003,'black','small',6); lathe('pr',[(0,0),(.05,0),(.045,-.02),(0,-.025)],(TX,TY,KH),'enamel','small'); lathe('psd',[(.022,0),(.04,-.02),(.10,-.05),(.19,-.15),(.205,-.17),(.200,-.17),(.095,-.055),(.036,-.026),(.018,-.008)],(TX,TY,1.74),'shade','small',56); lathe('pb',[(0,-.13),(.024,-.122),(.032,-.098),(.026,-.068),(.013,-.045),(.013,-.01)],(TX,TY,1.74),'glow','bulbk',20)
# ---- the two doors at the far end, their own piece (y = 0 is the wall)
E=100.0
[quad('ew',[(a,E,z0),(b_,E,z0),(b_,E,z1),(a,E,z1)],'paper','end',(a+HW,z0)) for a,b_,z0,z1 in ((-HW,HW,2.03,HH),(-HW,-.725,0,2.03),(.725,HW,0,2.03),(-.105,.105,0,2.03))]; box('ecor',(0,E-.03,HH-.045),(HW*2,.06,.09),'plaster','end',0,.02)
door('dl',-.415,E-.02,0,0,'cab','endL',w=.62,h=2.03,gap=.018,side=1,fg='end'); door('dr',.415,E-.02,0,0,'trim','endR',w=.62,h=2.03,gap=.018,side=-1,fg='end')
box('mid',(0,E-.012,1.0),(.012,.03,2.0),'green','end',2)
for i,z in enumerate((.92,.98,1.05,1.11,1.19)): box('mk',(-.415-.31-.055,E-.0835,z),(.045,.0015,.0025),'black','end',0,0,(0,RND.uniform(-.06,.06),0))     # a child was measured here

# ---- the small room
g='kid'
quad('cfloor',[(CX0,CY0,0),(CX0,CY1,0),(CX1,CY1,0),(CX1,CY0,0)],'floor','shell'); quad('cceil',[(CX0,CY0,CH),(CX1,CY0,CH),(CX1,CY1,CH),(CX0,CY1,CH)],'plaster','shell')
def cw(a,b,z0=0,z1=CH,off=0): quad('cw',[(*a,z0),(*b,z0),(*b,z1),(*a,z1)],'stars','shell',(off,z0))
cw((CX0,CY1),(CX1,CY1)); cw((CX0,CY0),(CX1,CY0)); cw((CX1,CY0),(CX1,CW0)); cw((CX1,CW1),(CX1,CY1),off=.3); cw((CX1,CW0),(CX1,CW1),0,CB,.8); cw((CX1,CW0),(CX1,CW1),CT,CH,.8); cw((CX0,CY0),(CX0,CD0-.1)); cw((CX0,CD1+.1),(CX0,CY1),off=.4); cw((CX0,CD0-.1),(CX0,CD1+.1),DH+.1,CH,.2)
quad('q1',[(CX1,CW0,CB),(CX1,CW0,CT),(CX1+D,CW0,CT),(CX1+D,CW0,CB)],'plaster','shell'); quad('q2',[(CX1+D,CW1,CB),(CX1+D,CW1,CT),(CX1,CW1,CT),(CX1,CW1,CB)],'plaster','shell'); quad('q3',[(CX1,CW0,CT),(CX1,CW1,CT),(CX1+D,CW1,CT),(CX1+D,CW0,CT)],'plaster','shell')
wc=(CW0+CW1)/2; box('sill',(CX1+.03,wc,CB-.012),(.28,CW1-CW0+.12,.03),'trim',g,1,.008); cx=CX1+D-.03
for y in (CW0+.03,CW1-.03,wc): box('wf',(cx,y,(CB+CT)/2),(.045,.06,CT-CB),'trim',g,2)
for z in (CB+.03,CT-.03,(CB+CT)/2): box('wb',(cx,wc,z),(.045,CW1-CW0,.055),'trim',g,1)
quad('pane2',[(cx,CW0,CB),(cx,CW1,CB),(cx,CW1,CT),(cx,CW0,CT)],'glass','pane2')
tube('rod',[(CX1-.08,CW0-.22,CT+.09),(CX1-.08,wc,CT+.086),(CX1-.08,CW1+.22,CT+.09)],.008,'brass',g)
for q,(a,b_) in enumerate(((CW0-.2,CW0+.14),(CW1-.10,CW1+.2))):
    def cu(u,v,a=a,b_=b_,q=q): return (CX1-.08-.026*math.sin(u*math.pi*11+.6*math.sin(v*3)+q)*(.55+.45*v),(a+b_)/2+(u-.5)*(b_-a)*(1-.1*math.sin(v*2.4)),CT+.08-v*1.45)
    sheet('curtain',cu,80,30,'linen',g,.002)
def skb(p,q): L=(Vector(q)-Vector(p)).length; ax=0 if abs(q[0]-p[0])>.1 else 1; box('sk',((p[0]+q[0])/2,(p[1]+q[1])/2,.06),(L,.022,.12) if ax==0 else (.022,L,.12),'trim',g,ax,.005)
skb((CX0,CY1-.011),(CX1,CY1-.011)); skb((CX0,CY0+.011),(CX1,CY0+.011)); skb((CX1-.011,CY0),(CX1-.011,CY1)); skb((CX0+.011,CY0),(CX0+.011,CD0-.11)); skb((CX0+.011,CD1+.11),(CX0+.011,CY1))
# bed along the far-left wall, slept in and left
BX0,BX1,BY=2.35,4.30,7.45-.50
for x,h in ((BX0,.62),(BX1,.86)):
    for q in (-1,1): lathe('post',[(0,h+.03),(.022,h+.02),(.03,h-.01),(.02,h-.03),(.024,h-.05),(.024,.0),(0,0)],(x,BY+q*.43,0),'cab',g,20)
    for z in ([.34,.52] if h<.7 else [.40,.60,.78]): box('br',(x,BY,z),(.022,.84,.05),'cab',g,1,.008)
    for k in range(5): box('bs',(x,BY-.32+k*.16,(h+.30)/2-.02),(.014,.03,h-.34),'cab',g,2,.004)
for q in (-1,1): box('bl',((BX0+BX1)/2,BY+q*.43,.30),(BX1-BX0,.024,.13),'cab',g,0,.006)
box('mat',((BX0+BX1)/2,BY,.40),(BX1-BX0-.06,.82,.17),'sheet',g,0,.05)
def pil(u,v): a=(u-.5)*2; b_=(v-.5)*2; h=max(0,(1-a**4)*(1-b_**4))**.5; return (4.04+a*.19*(1-.06*b_*b_),BY+b_*.31*(1-.06*a*a),.49+.085*h-.03*math.exp(-(a*a*5+b_*b_*3))+.006*math.sin(a*9+b_*4))
sheet('pil',pil,28,36,'sheet',g,.004)
def qu(u,v):                                                    # thrown back at one corner, hanging over the near side
    x=2.36+u*1.36; t=v*1.22; y0=BY+.40; e=.80; f=.012*math.sin(u*23+v*5)+.010*math.sin(v*19+u*7)+.012*math.sin(u*9-v*13); lift=.10*ss1(.72,.92,u)*ss1(.95,.45,v)
    if t<e: return (x-lift*.9,y0-t,.505+f+lift*1.0*(1-.4*u))
    d=t-e; return (x+.02*math.sin(u*31+d*6),y0-e-.03-.025*math.sin(min(1,d*6))-.018*math.sin(u*27+1.3)*min(1,d*5),.50-d+f*.4)
def ss1(a,b_,x): t=min(1,max(0,(x-a)/(b_-a))); return t*t*(3-2*t)
sheet('quilt',qu,90,70,'quilt',g,.012)
# bear, sitting against the pillow
def ball(n,c,r_,m,sx=1,sy=1,sz=1,rot=None,grp=g): 
    pr=[(r_*math.sin(math.pi*i/14),r_*sz*-math.cos(math.pi*i/14)) for i in range(15)]; pr[0]=(0,pr[0][1]); pr[-1]=(0,pr[-1][1]); return lathe(n,pr,c,m,grp,22,sx,sy,rot)
bx,by,bz=3.80,BY-.10,.52
ball('b1',(bx,by,bz+.085),.085,'fur',.85,1,1.05); ball('b2',(bx-.015,by,bz+.215),.066,'fur',.95,1,.95,(0,-.15,0)); ball('b3',(bx-.072,by,bz+.198),.028,'fur',1,1,.85); [ball('b4',(bx+.005,by+q*.05,bz+.268),.024,'fur',.6,1,1) for q in (-1,1)]; [ball('b5',(bx-.05,by+q*.085,bz+.115),.030,'fur',1.7,.9,.9,(0,.5,q*.5)) for q in (-1,1)]; [ball('b6',(bx-.095,by+q*.05,bz+.038),.036,'fur',1.7,1,.95,(0,0,-q*.25)) for q in (-1,1)]; [ball('b7',(bx-.072,by+q*.025,bz+.232),.0075,'eye') for q in (-1,1)]; ball('b8',(bx-.099,by,bz+.207),.009,'eye',.7,1.2,.8)
# bedside table and the night-light
NX,NY=4.22,6.20
box('nt',(NX,NY,.47),(.36,.36,.025),'cab',g,0,.006); [box('nl',(NX+a*.14,NY+b_*.14,.23),(.03,.03,.46),'cab',g,2) for a in (-1,1) for b_ in (-1,1)]; box('ns',(NX,NY,.20),(.30,.30,.016),'cab',g)
lathe('nb',[(0,0),(.045,0),(.045,.012),(.02,.03),(.018,.075),(.03,.085),(0,.085)],(NX,NY,.483),'enamel',g,28); lathe('dome',[(.0,.075),(.035,.07),(.062,.05),(.074,.02),(.074,.0),(.068,.0)],(NX,NY,.56),'dome','bulbc',32)
# desk under the shelf, small chair, the frame
DX,DYY,DZ=3.05,4.20,.62
box('dt',(DX,DYY,DZ-.012),(1.02,.50,.024),'wood',g,0,.006); [box('dl',(DX+a*.46,DYY+b_*.21,(DZ-.024)/2),(.04,.04,DZ-.024),'wood',g,2) for a in (-1,1) for b_ in (-1,1)]; box('da',(DX,DYY+.21,DZ-.07),(.88,.018,.09),'wood',g)
def small(x,y,rz):
    R_=Matrix.Rotation(rz,4,'Z'); W=lambda p:Vector((x,y,0))+R_@Vector(p); Bx=lambda c,d,ax=2,m='red':box('sc',W(c),d,m,g,ax,.004,(0,0,rz)); Bx((0,0,.33),(.30,.28,.02),0); [Bx((a*.125,b_*.115,.16),(.026,.026,.32)) for a in (-1,1) for b_ in (-1,1)]; [Bx((a*.125,.125,.47),(.024,.02,.30)) for a in (-1,1)]; [Bx((0,.125,z),(.24,.014,.05),0) for z in (.46,.58)]
small(2.80,4.78,.45)
FR=Vector((3.18,4.18,DZ)); fz=math.pi-.42; tl=-.20; RM=Matrix.Translation(FR)@Matrix.Rotation(fz,4,'Z')@Matrix.Rotation(tl,4,'X')
def inframe(n,c,d,m,ax=0,bv=.003): o=box(n,(0,0,0),d,m,g,ax,bv); o.matrix_world=RM@Matrix.Translation(Vector(c)); return o
fw,fh=.20,.25
for q in (-1,1): inframe('fr',(q*(fw/2-.010),0,fh/2),(.020,.018,fh),'wood',2); inframe('fr',(0,0,fh/2+q*(fh/2-.010)),(fw,.018,.020),'wood',0)
inframe('mt',(0,.004,fh/2),(fw-.03,.006,fh-.03),'paperw'); inframe('st',(0,.05,.10),(.05,.004,.20),'black').rotation_euler
ph=quad('kph',[(-.062,-.0005,.043),(.062,-.0005,.043),(.062,-.0005,.207),(-.062,-.0005,.207)],'kidphoto',g); ph.matrix_world=RM; u_=ph.data.uv_layers['UVMap']; [setattr(u_.data[l],'uv',q) for l,q in zip(ph.data.polygons[0].loop_indices,((0,0),(1,0),(1,1),(0,1)))]
for i,(x,y,m,l,r_) in enumerate(((2.72,4.16,'red',.15,.4),(2.78,4.22,'blue',.13,1.1),(2.70,4.27,'yellow',.14,-.3))): box('cr',(x,y,DZ+.005),(l,.008,.008),m,g,0,.002,(0,0,r_))
box('dr',(2.76,4.19,DZ+.001),(.21,.29,.0015),'paperw',g,1,0,(0,0,.25)); 
box('sf',(DX,CY0+.10,1.28),(1.10,.19,.022),'wood',g,0,.004); [box('sb',(DX+q*.45,CY0+.08,1.22),(.02,.13,.10),'wood',g,2) for q in (-1,1)]; x=2.56
for i in range(17):
    w=RND.uniform(.014,.034); h=RND.uniform(.15,.225); box('bk',(x+w/2,CY0+.095,1.291+h/2),(w,RND.uniform(.11,.15),h),RND.choice(['red','blue','yellow','green','paperw','black','cab']),g,2,.002,(0,.0 if i<14 else .16,0)); x+=w+.0015
ball('glb',(3.42,CY0+.10,1.42),.082,'blue',1,1,1); lathe('gs',[(0,0),(.05,0),(.045,.01),(.008,.018),(.008,.05),(0,.05)],(3.42,CY0+.10,1.291),'brass',g,24)
for i,(y,z,r_,w,h) in enumerate(((6.62,1.55,.05,.21,.29),(6.92,1.42,-.07,.29,.21),(6.36,1.36,-.03,.21,.27))): box('pp',(CX0+.004,y,z),(.002,w,h),'paperw',g,1,0,(r_,0,0)); [tube('ln',[(CX0+.006,y+w*(a-.5)*.7,z+h*(.2*math.sin(a*5+i)-.05*i)) for a in (0,.3,.6,1)],.0022,m,g,4) for m in (('red','blue','yellow')[i],)]
# wardrobe by the door, one side not quite shut
box('w1',(1.38,CY0+.29,1.0),(.02,.56,2.0),'cab',g,2); box('w2',(2.18,CY0+.29,1.0),(.02,.56,2.0),'cab',g,2); box('w3',(1.78,CY0+.29,1.99),(.84,.58,.03),'cab',g,0,.006); box('w4',(1.78,CY0+.02,1.0),(.78,.01,1.96),'dark',g,2); box('w5',(1.78,CY0+.29,.06),(.78,.54,.02),'cab',g); box('w6',(1.585,CY0+.575,1.02),(.385,.022,1.9),'cab',g,2,.005); box('w7',(1.985+.03,CY0+.575+.075,1.02),(.385,.022,1.9),'cab',g,2,.005,(0,0,.42)); box('w8',(1.585,CY0+.588,1.02),(.24,.008,1.66),'cab',g,2,.003)
[lathe('wk',[(0,.03),(.014,.028),(.017,.018),(.007,.01),(.007,0),(0,0)],p,'brass',g,16,rot=(-math.pi/2,0,0)) for p in ((1.745,CY0+.586,1.0),)]
# on the floor: a round rug, blocks, a train that stopped, a paper boat
lathe('rug',[(0,.010),(.55,.010),(.70,.009),(.72,.004),(.72,.0)],(2.75,5.62,0),'runner',g,64)
for x,y,z,r_,m in ((2.52,5.35,0,.3,'red'),(2.60,5.36,0,1.1,'yellow'),(2.555,5.36,.06,.7,'blue'),(2.30,5.72,0,.2,'cab'),(3.02,5.98,0,.9,'red')): box('bk',(x,y,z+.04),(.06,.06,.06),m,g,2,.004,(0,0,r_))
for i,m in enumerate(('red','blue','yellow')):
    a=.5; p=Vector((2.95-i*.135*math.cos(a),5.55-i*.135*math.sin(a),0)); box('tr',p+Vector((0,0,.045)),(.11,.055,.045),m,g,0,.006,(0,0,a)); [lathe('wh',[(0,.008),(.017,.008),(.017,0),(0,0)],p+Matrix.Rotation(a,4,'Z')@Vector((u*.034,v*.034+(.0 if v<0 else -.008),.028)),'wood',g,14,rot=Euler((math.pi/2,0,a),'XYZ')) for u in (-1,1) for v in (-1,1)]
    if i==0: lathe('ch',[(0,.045),(.012,.045),(.009,0),(0,0)],p+Vector((.03*math.cos(a),.03*math.sin(a),.065)),'black',g,14); box('cb',p+Vector((-.03*math.cos(a),-.03*math.sin(a),.085)),(.045,.05,.045),m,g,0,.004,(0,0,a))
me=bpy.data.meshes.new('boat'); me.from_pydata([(-.10,0,.05),(.10,0,.05),(0,.03,.045),(0,-.03,.045),(-.045,0,.0),(.045,0,.0),(0,0,.075)],[],[(0,4,2),(4,5,2),(5,1,2),(0,3,4),(4,3,5),(5,3,1),(0,2,6),(2,1,6),(1,3,6),(3,0,6)]); me.update(); o=add('boat',me,g,'paperw'); boxuv(o,0); o.location=(3.42,5.42,.012); o.rotation_euler=(0,0,.9)
# paper stars on threads over the bed
for i in range(6):
    a=i/6*6.283; x,y,z=3.35+.22*math.cos(a),BY-.05+.22*math.sin(a),1.72-.07*(i%3); tube('th',[(x,y,z+.03),(x*.6+3.35*.4,y*.6+(BY-.05)*.4,1.95),(3.35,BY-.05,2.02)],.0008,'black',g,4); v=[(0,0,0)]+[((.036 if k%2==0 else .015)*math.cos(k*math.pi/5+math.pi/2),0,(.036 if k%2==0 else .015)*math.sin(k*math.pi/5+math.pi/2)) for k in range(10)]; me=bpy.data.meshes.new('ps'); me.from_pydata(v,[],[(0,k+1,(k+1)%10+1) for k in range(10)]); me.update(); o=add('ps',me,g,'yellow'); boxuv(o,2); o.location=(x,y,z); o.rotation_euler=(0,0,a*1.3); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.003
tube('th',[(3.35,BY-.05,CH),(3.35,BY-.05,2.3),(3.35,BY-.05,2.02)],.0012,'black',g,4)

# ---- one small living thing in every room
def flower(x,y,z,h,lean,g,r_=.017,leaves=2):
    a=lean; tip=Vector((x+math.cos(a)*h*.28,y+math.sin(a)*h*.28,z+h)); tube('fs',[(x,y,z-.004),(x+math.cos(a)*h*.04,y+math.sin(a)*h*.04,z+h*.5),tuple(tip)],.0014,'stem',g,5)
    n=(Vector((math.cos(a),math.sin(a),1.15))).normalized(); Q=n.to_track_quat('Z','Y').to_matrix().to_4x4()
    for k in range(7):
        t=k/7*6.283; v=[(0,0,0)]; f=[]
        P=lambda l,w,q: Vector((math.cos(t)*l-math.sin(t)*w,math.sin(t)*l+math.cos(t)*w,q))
        pts=[P(.18*r_,0,0),P(.55*r_,.24*r_,.10*r_),P(.95*r_,.20*r_,.16*r_),P(1.12*r_,0,.10*r_),P(.95*r_,-.20*r_,.16*r_),P(.55*r_,-.24*r_,.10*r_),P(.62*r_,0,.03*r_)]
        me=bpy.data.meshes.new('pe'); me.from_pydata([tuple(tip+(Q@p)) for p in pts],[],[(0,6,1),(1,6,2),(2,6,3),(3,6,4),(4,6,5),(5,6,0)][::1]); me.update(); o=add('pe',me,g,'petal'); boxuv(o,2); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.0006
    lathe('po',[(0,.006),(.004,.005),(.0055,.001),(0,0)],tuple(tip),'pollen',g,12,rot=Q.to_euler())
    for k in range(leaves):
        t=a+2.2+k*2.4; b=Vector((x,y,z+h*(.12+.16*k))); d=Vector((math.cos(t),math.sin(t),.55)); s_=Vector((-math.sin(t),math.cos(t),0)); L=h*.34; w=L*.17
        me=bpy.data.meshes.new('lf'); me.from_pydata([tuple(b),tuple(b+d*L*.5+s_*w),tuple(b+d*L+Vector((0,0,-L*.25))),tuple(b+d*L*.5-s_*w),tuple(b+d*L*.5-Vector((0,0,w*.5)))],[],[(0,4,1),(1,4,2),(2,4,3),(3,4,0)]); me.update(); o=add('lf',me,g,'stem'); boxuv(o,2); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.0006
flower(HW-.035,2.62,.0,.13,math.pi+.5,'small')                    # through a gap in the hall floor
flower(3.42,5.42,.03,.10,-2.6,'kid',.016,1)                     # aboard the paper boat

# ---- two more doorways off the hall
def opening(side,y0,y1,xi):
    xo=side*HW; m=(xo+xi)/2; w=abs(xi-xo)+.03
    for y in (y0,y1): box('li',(m,y+(-.012 if y==y0 else .012),DH/2),(w,.024,DH),'trim','trimh',2)
    box('lt',(m,(y0+y1)/2,DH+.012),(w,y1-y0+.05,.024),'trim','trimh',1); a,b_=sorted((xo,xi)); quad('thr3',[(a,y0,.002),(a,y1,.002),(b_,y1,.002),(b_,y0,.002)],'wood','shell2')
    for X,sg in ((xo,-side),(xi,side)):
        for y,q in ((y0,-1),(y1,1)): box('ar',(X+sg*.012,y+q*.055,(DH+.1)/2),(.03,.10,DH+.1),'trim','trimh',2,.008)
        box('at',(X+sg*.012,(y0+y1)/2,DH+.055),(.03,y1-y0+.21,.10),'trim','trimh',1,.008)
opening(-1,OD0,OD1,OX1); opening(1,QD0,QD1,QX0)
def walls(x0,x1,y0,y1,h,m,door,win,far,off=0):                   # door on the hall side, window on the far side
    def q_(a,b_,z0,z1,o_=0): quad('rw',[(*a,z0),(*b_,z0),(*b_,z1),(*a,z1)],m,'shell2',(o_+off,z0))
    d0,d1=door; w0,w1,wb,wt=win; xn=x1 if far==x0 else x0
    q_((x0,y0),(x1,y0),0,h); q_((x0,y1),(x1,y1),0,h,.4); q_((xn,y0),(xn,d0-.1),0,h); q_((xn,d1+.1),(xn,y1),0,h,.3); q_((xn,d0-.1),(xn,d1+.1),DH+.1,h,.2)
    q_((far,y0),(far,w0),0,h); q_((far,w1),(far,y1),0,h,.7); q_((far,w0),(far,w1),0,wb,.5); q_((far,w0),(far,w1),wt,h,.5)
    s_=-1 if far==x0 else 1; o=far+s_*D
    quad('rv',[(far,w0,wb),(far,w0,wt),(o,w0,wt),(o,w0,wb)],'plaster','shell2'); quad('rv',[(far,w1,wb),(far,w1,wt),(o,w1,wt),(o,w1,wb)],'plaster','shell2'); quad('rv',[(far,w0,wt),(far,w1,wt),(o,w1,wt),(o,w0,wt)],'plaster','shell2')
    g='more'; wc_=(w0+w1)/2; box('sill',(far+s_*.03,wc_,wb-.012),(.30,w1-w0+.12,.03),'trim',g,1,.008); return far+s_*(D-.03)
def sk4(x0,x1,y0,y1,d0,d1,xn,g='more'):
    for y in (y0+.011,y1-.011): box('sk',((x0+x1)/2,y,.07),(x1-x0,.022,.14),'trim',g,0,.005)
    xf=x0 if xn==x1 else x1; e=.011 if xf==x0 else -.011; box('sk',(xf+e,(y0+y1)/2,.07),(.022,y1-y0,.14),'trim',g,1,.005)
    for a,b_ in ((y0,d0-.11),(d1+.11,y1)): box('sk',(xn-(.011 if xn==x1 else -.011),(a+b_)/2,.07),(.022,b_-a,.14),'trim',g,1,.005)
g='more'
# ---- the window: a room with a chair that looks out
quad('ofl',[(OX0,OY0,0),(OX0,OY1,0),(OX1,OY1,0),(OX1,OY0,0)],'floor','shell2'); quad('oce',[(OX0,OY0,2.7),(OX1,OY0,2.7),(OX1,OY1,2.7),(OX0,OY1,2.7)],'plaster','shell2')
wx=walls(OX0,OX1,OY0,OY1,2.7,'plaster',(OD0,OD1),(OW0,OW1,OB,OT),OX0); sk4(OX0,OX1,OY0,OY1,OD0,OD1,OX1)
oc=(OW0+OW1)/2; third=(OW1-OW0)/3
for y in (OW0+.03,OW1-.03,OW0+third,OW1-third): box('wf',(wx,y,(OB+OT)/2),(.05,.06,OT-OB),'trim',g,2)
for z in (OB+.03,OT-.03): box('wb',(wx,oc,z),(.05,OW1-OW0,.06),'trim',g,1)
box('wb',(wx,oc,OB+1.22),(.035,OW1-OW0,.04),'trim',g,1); quad('pane3',[(wx,OW0,OB),(wx,OW1,OB),(wx,OW1,OT),(wx,OW0,OT)],'glass','pane3')
tube('rod',[(OX0+.10,OW0-.35,OT+.12),(OX0+.10,oc,OT+.112),(OX0+.10,OW1+.35,OT+.12)],.011,'brass',g)
for q,(a,b_) in enumerate(((OW0-.32,OW0+.16),(OW1-.12,OW1+.32))):
    def cu(u,v,a=a,b_=b_,q=q): return (OX0+.10+.034*math.sin(u*math.pi*13+.5*math.sin(v*3)+q)*(.6+.4*v)+.01*math.sin(u*29+v*4),(a+b_)/2+(u-.5)*(b_-a),OT+.11-v*2.34)
    sheet('curtain',cu,110,40,'linen',g,.002)
for i in range(13): box('ra',(OX0+.085,oc-.72+i*.12,.33),(.10,.055,.46),'sheet',g,2,.018)                     # radiator
box('ra2',(OX0+.085,oc,.10),(.05,1.55,.03),'sheet',g,1); tube('rp',[(OX0+.085,oc+.80,.12),(OX0+.085,oc+.88,.10),(OX0+.085,oc+.88,0)],.012,'sheet',g)
# armchair, turned to the glass
def soft(n,c,d,m,rz,pv,bv=.06,ax=0): R_=Matrix.Rotation(rz,4,'Z'); return box(n,Vector((pv[0],pv[1],0))+R_@Vector(c),d,m,g,ax,bv,(0,0,rz))
mat('velvet','#3f4a44',.95); av=(-3.85,8.28); az=-math.pi/2+.32
soft('a1',(0,0,.27),(.62,.62,.22),'velvet',az,av,.05); soft('a2',(0,-.02,.42),(.56,.58,.14),'velvet',az,av,.06); soft('a3',(0,.31,.62),(.66,.17,.80),'velvet',az,av,.07)
for q in (-1,1): soft('a4',(q*.355,-.02,.42),(.15,.66,.42),'velvet',az,av,.06)
R_=Matrix.Rotation(az,4,'Z'); [lathe('af',[(0,.16),(.022,.16),(.014,0),(0,0)],Vector((av[0],av[1],0))+R_@Vector((a*.27,b_*.26,0)),'wood',g,12) for a in (-1,1) for b_ in (-1,1)]
box('st',(-4.35,8.95,.52),(.40,.40,.025),'wood',g,0,.006); [box('sl',(-4.35+a*.16,8.95+b_*.16,.255),(.028,.028,.51),'wood',g,2) for a in (-1,1) for b_ in (-1,1)]; mugs(-4.40,8.88,.5325,g,2.6); mugs(-4.30,9.03,.5325,g,-.4)     # two cups, one of them clean
for i,(m,rz) in enumerate((('blue',.1),('paperw',-.15),('red',.25))): box('bk',(-4.02,9.12,.018+i*.034),(.15,.21,.03),m,g,1,.003,(0,0,rz))
lathe('pot',[(0,0),(.062,0),(.085,.13),(.092,.135),(.092,.155),(.078,.155),(.074,.12),(0,.12)],(OX0-.02,8.62,OB+.003),'red',g,28); flower(OX0-.02,8.62,OB+.12,.19,2.9,g,.020,2)
box('bc',(-2.35,OY1-.16,.95),(1.5,.28,.03),'wood',g); [box('bs',(-2.35+q*.74,OY1-.16,.95),(.025,.28,1.9),'wood',g,2) for q in (-1,1)]; [box('bh',(-2.35,OY1-.16,z),(1.46,.27,.022),'wood',g) for z in (.10,.50,1.36,1.88)]; box('bb',(-2.35,OY1-.02,.95),(1.5,.012,1.9),'black',g,2)
for z0 in (.111,.511,.966,1.371):
    x=-3.05
    while x<-1.70:
        w=RND.uniform(.016,.042); h=RND.uniform(.19,.30)
        if RND.random()<.86: box('bk',(x+w/2,OY1-.17,z0+h/2),(w,RND.uniform(.14,.20),h),RND.choice(['red','blue','green','paperw','black','wood','cab','velvet']),g,2,.002)
        x+=w+.002
# ---- the room where it rains
quad('qfl',[(QX0,QY0,0),(QX0,QY1,0),(QX1,QY1,0),(QX1,QY0,0)],'floor','shell2'); quad('qce',[(QX0,QY0,2.7),(QX1,QY0,2.7),(QX1,QY1,2.7),(QX0,QY1,2.7)],'plaster','shell2')
wx=walls(QX0,QX1,QY0,QY1,2.7,'paper',(QD0,QD1),(QW0,QW1,QB,QT),QX1,.3); sk4(QX0,QX1,QY0,QY1,QD0,QD1,QX0)
qc_=(QW0+QW1)/2
for y in (QW0+.03,QW1-.03,qc_): box('wf',(wx,y,(QB+QT)/2),(.05,.06,QT-QB),'trim',g,2)
for z in (QB+.03,QT-.03,QB+.88): box('wb',(wx,qc_,z),(.045,QW1-QW0,.05),'trim',g,1)
quad('pane4',[(wx,QW0,QB),(wx,QW1,QB),(wx,QW1,QT),(wx,QW0,QT)],'glass','pane4')
tube('rod',[(QX1-.09,QW0-.28,QT+.11),(QX1-.09,qc_,QT+.104),(QX1-.09,QW1+.28,QT+.11)],.010,'brass',g)
for q,(a,b_) in enumerate(((QW0-.25,QW0+.16),(QW1-.12,QW1+.25))):
    def cu(u,v,a=a,b_=b_,q=q): return (QX1-.09-.030*math.sin(u*math.pi*12+.6*math.sin(v*3)+q)*(.6+.4*v),(a+b_)/2+(u-.5)*(b_-a),QT+.10-v*2.18)
    sheet('curtain',cu,100,36,'linen',g,.002)
# double bed, head at the +y wall; x- side slept in, x+ side untouched
MX,MY0,MY1=3.10,9.30,11.30; hw=.80
box('hb',(MX,MY1+.0,.72),(hw*2+.10,.05,.86),'wood',g,0,.012); box('hb2',(MX,MY1-.01,1.17),(hw*2+.16,.075,.05),'wood',g,0,.014); [box('hp',(MX+q*(hw+.03),MY1,.60),(.06,.07,1.2),'wood',g,2,.01) for q in (-1,1)]; [box('bl',(MX+q*(hw+.01),(MY0+MY1)/2,.27),(.03,MY1-MY0,.16),'wood',g,1,.006) for q in (-1,1)]; box('fb',(MX,MY0,.36),(hw*2+.06,.04,.38),'wood',g,0,.010); [box('fl',(MX+q*hw,y,.10),(.06,.06,.20),'wood',g,2) for q in (-1,1) for y in (MY0+.03,MY1-.03)]
box('mat',(MX,(MY0+MY1)/2+.01,.42),(hw*2-.03,MY1-MY0-.06,.20),'sheet',g,1,.05)
def pl(cx,dent):
    def f(u,v): a=(u-.5)*2; b_=(v-.5)*2; h=max(0,(1-a**4)*(1-b_**4))**.5; return (cx+a*.34*(1-.06*b_*b_),MY1-.30+b_*.20*(1-.06*a*a),.535+.105*h-dent*.055*math.exp(-(a*a*4+b_*b_*3))+dent*.008*math.sin(a*9+b_*5))
    sheet('pil',f,34,28,'sheet',g,.004)
pl(MX-.39,1); pl(MX+.39,0)
def dv(u,v):                                                    # the cover: thrown back on one side, still tucked on the other
    t=u*2.16-1.08; used=ss1(.12,-.18,t); top=MY1-.62-used*(.34+.30*ss1(-.05,-.75,t)); y=MY0+.03+v*(top-MY0-.03); f=used*(.016*math.sin(t*9+v*7)+.013*math.sin(v*15-t*5)+.010*math.sin(t*19+v*17)+.012)+.004*math.sin(t*30)*math.sin(v*21); z=.545+max(0,f)+used*.05*ss1(.78,1.,v)
    if abs(t)>hw: d=abs(t)-hw; sg=1 if t>0 else -1; return (MX+sg*(hw+.020+.010*math.sin(v*21+sg)*min(1,d*7)),y,.548-d*.95+max(0,f)*max(0,1-d*8))
    return (MX+t,y,z)
sheet('duvet',dv,96,80,'linen',g,.03)
for q in (-1,1):
    x=MX+q*(hw+.36); box('bt',(x,MY1-.24,.50),(.42,.38,.025),'wood',g,0,.006); box('bb',(x,MY1-.24,.36),(.38,.34,.24),'wood',g,0,.006); box('bd',(x,MY1-.435,.36),(.34,.012,.18),'wood',g,0,.004); lathe('kn',[(0,.022),(.012,.02),(.012,.008),(.006,0),(0,0)],(x,MY1-.441,.37),'brass',g,14,rot=(math.pi/2,0,0)); [box('bl',(x+a*.17,MY1-.24+b_*.15,.12),(.03,.03,.24),'wood',g,2) for a in (-1,1) for b_ in (-1,1)]
x=MX-hw-.36; lathe('lb',[(0,0),(.055,0),(.055,.012),(.018,.03),(.016,.16),(0,.165)],(x,MY1-.22,.5125),'brass',g,28); lathe('ls',[(.062,.16),(.108,0),(.105,0),(.059,.158)],(x,MY1-.22,.64),'dome','bulbd',36)
glassp2=[(0,.006),(.027,.006),(.031,.10),(.0325,.10),(.029,0),(0,0)]; lathe('g3',glassp2,(x+.12,MY1-.33,.5125),'glass','glass',28); lathe('w3',[(0,.007),(.0265,.007),(.029,.075),(0,.075)],(x+.12,MY1-.33,.5125),'glass','glass',28)
box('nt',(MX+hw+.36,MY1-.26,.5135),(.11,.15,.0015),'paperw',g,1,0,(0,0,.2))
# buckets, a chair with nothing on it, one pair of shoes
def pail(x,y,s_): lathe('pail',[(0,.008),(.095*s_,.008),(.125*s_,.22*s_),(.132*s_,.225*s_),(.132*s_,.232*s_),(.121*s_,.225*s_),(.09*s_,.0),(0,0)],(x,y,0),'enamel',g,36); lathe('pw',[(0,.15*s_),(.112*s_,.15*s_)],(x,y,0),'glass','glass',30)
pail(2.02,9.25,1.0); pail(4.42,9.02,.82); lathe('bowl',[(0,.006),(.05,.006),(.12,.07),(.126,.07),(.055,0),(0,0)],(1.75,10.35,0),'ceramic',g,36)
chair('cQ',1.55,10.86,-.6+math.pi*.0,'more')
for q in (-1,1): 
    def sh(u,v,q=q): a=u*2*math.pi; L=(v-.5); w=.040*(1-(2*abs(L))**5*.5)*(1+.12*math.cos(v*6)); h=.05+.02*ss1(.2,.9,v) if True else 0; c=max(0,1-(2*abs(L))**8)**.5; return (2.06+q*.055+w*c*math.cos(a),9.92+q*.012+L*.25,.002+max(0,math.sin(a))*h*c)
    sheet('shoe',sh,20,16,'black',g,.004)
flower(QX1-.14,8.42,0,.15,2.6,g,.019,2)

# ==== what comes back while you remember =====================================================
for n,c,q in (('icing','#c9b7a6',.45),('sponge','#a8763e',.9),('choc','#2c1710',.35),('jam','#7c1c1e',.2),('crust','#9a6430',.8),('apple','#8e2620',.3),('pear','#8f8f3a',.45),('orange','#b8641c',.5),('grape','#33203c',.3),('cream','#d6ccb8',.6),('pinki','#b97f80',.45),('mint','#8fa68c',.45),('tea','#5a2c10',.1),('petal2','#a8433c',.7),('petal3','#c78a3c',.7),('petal4','#b57f93',.7),('rose','#8a4a56',.8)): mat(n,c,q)
g='feast'; at=lambda dx,dy,z=0:(TX+dx,TY+dy,TZ+z)
def disc(c,r_,h,m,bv=.006,n=44,gg=None): return lathe('ds',[(0,h),(r_-bv,h),(r_-bv*.3,h-bv*.3),(r_,h-bv),(r_,0),(0,0)],c,m,gg or g,n)
def stand(c,r_,h): lathe('sd',[(0,h),(r_,h+.004),(r_+.004,h+.010),(r_+.004,h),(.02,h-.012),(.012,h*.5),(.05,.004),(.052,0),(0,0)],c,'ceramic',g,44)
# cake on a stand
C_=at(-.24,-.02); stand(C_,.150,.075); z=.082; disc((C_[0],C_[1],C_[2]+z),.128,.085,'cream',.012,56); disc((C_[0],C_[1],C_[2]+z+.085),.086,.065,'pinki',.010,48)
for k in range(18): a=k/18*6.283; ball('bd',(C_[0]+.128*math.cos(a),C_[1]+.128*math.sin(a),C_[2]+z+.006),.010,'icing',grp=g); ball('bd',(C_[0]+.112*math.cos(a+.17),C_[1]+.112*math.sin(a+.17),C_[2]+z+.090),.0095,'jam' if k%3==0 else 'icing',grp=g)
for k in range(7): a=k/7*6.283; x_,y_=C_[0]+.056*math.cos(a),C_[1]+.056*math.sin(a); lathe('cn',[(0,.055),(.0035,.055),(.0035,0),(0,0)],(x_,y_,C_[2]+z+.150),'candle',g,10); lathe('fl',[(0,.024),(.0035,.010),(.0042,.005),(0,0)],(x_,y_,C_[2]+z+.207),'glow','flame',8)
# the plates are full
def slice_(c,rz,m1='sponge',m2='cream'):
    for k,(m,h) in enumerate(((m1,.018),(m2,.006),(m1,.018),(m2,.007))):
        zz=sum((.018,.006,.018,.007)[:k]); v=[(0,0,zz),(.095,-.030,zz),(.095,.030,zz),(0,0,zz+h),(.095,-.030,zz+h),(.095,.030,zz+h)]; me=bpy.data.meshes.new('sl'); me.from_pydata(v,[],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]); me.update(); o=add('sl',me,g,m,bevel=.002); boxuv(o,0); o.location=c; o.rotation_euler=(0,0,rz)
slice_(at(-.035,-.47,.011),.7); ball('st',at(.028,-.42,.062),.012,'jam',grp=g); slice_(at(-.01,.40,.013),-.5,'choc','cream'); ball('st',at(.05,.37,.064),.012,'jam',grp=g)
# fruit
B_=at(-.27,-.40); lathe('fb',[(0,.012),(.05,.012),(.115,.062),(.135,.085),(.139,.083),(.12,.055),(.055,0),(0,0)],B_,'blue',g,48)
for dx,dy,dz,rr,m in ((-.045,-.03,.075,.042,'apple'),(.045,-.035,.075,.040,'orange'),(.0,.05,.075,.042,'pear'),(-.005,-.005,.125,.040,'apple'),(.055,.035,.085,.036,'orange'),(-.06,.045,.082,.037,'pear')): ball('fr',(B_[0]+dx,B_[1]+dy,B_[2]+dz),rr,m,1,1,.95,grp=g)
for k in range(26): a=k*2.4; q=k/26; ball('gr',(B_[0]+.085+.028*math.cos(a)*(1-q*.6),B_[1]+.0+.028*math.sin(a)*(1-q*.6),B_[2]+.105-q*.075),.0115,'grape',grp=g)
# pie, bread, croissants
P_=at(-.25,.50); disc(P_,.128,.022,'ceramic',.006); lathe('pi',[(0,.040),(.09,.040),(.112,.036),(.122,.046),(.128,.038),(.112,.010),(0,.010)],P_,'crust',g,48); disc((P_[0],P_[1],P_[2]+.036),.103,.006,'jam',.002)
for k in range(5):
    q=(k-2)*.042; L=2*math.sqrt(max(0,.108**2-q*q)); box('lt',(P_[0]+q,P_[1],P_[2]+.046),(.013,L,.006),'crust',g,1,.002); box('lt',(P_[0],P_[1]+q,P_[2]+.049),(L,.013,.006),'crust',g,0,.002)
box('bb',at(.27,.50,.009),(.20,.30,.016),'wood',g,1,.005,(0,0,.12)); 
def loaf(u,v): a=(u-.5)*2; t=v*math.pi; rr=(1-abs(a)**5)**.5; c=.004*math.sin(a*22)*math.sin(t); return (TX+.27+.055*math.cos(t)*rr*(1+c*8)+a*.012,TY+.50+a*.115,TZ+.018+(.070+c)*math.sin(t)**.8*rr)
sheet('lf',loaf,40,24,'crust',g,.003)
def crois(cx,cy,rz,m='crust'):
    def f(u,v): t=(u-.5)*2.6; a=v*6.283; rr=.030*(1-abs(u-.5)**2*3.4)*(1+.10*abs(math.sin(u*22))); R2=.062; px,py=(R2+rr*math.cos(a))*math.cos(t),(R2+rr*math.cos(a))*math.sin(t); return (TX+cx+px*math.cos(rz)-py*math.sin(rz),TY+cy+px*math.sin(rz)+py*math.cos(rz),TZ+.030+rr*math.sin(a)*.9)
    sheet('cr',f,44,14,m,g,.002)
crois(.29,-.50,2.6); crois(.24,-.56,.7); crois(.31,-.41,3.7)
# biscuits, cupcakes, macarons, sweets
K_=at(.02,-.20); disc(K_,.088,.010,'ceramic',.004)
for k in range(9): a=k*2.4; q=.052*math.sqrt(k/9); disc((K_[0]+q*math.cos(a),K_[1]+q*math.sin(a),K_[2]+.011+.009*(k%3)),.027,.009,'sponge',.004,22); [ball('cc',(K_[0]+q*math.cos(a)+.011*math.cos(b_*2.1+k),K_[1]+q*math.sin(a)+.011*math.sin(b_*2.1+k),K_[2]+.020+.009*(k%3)),.0032,'choc',grp=g) for b_ in range(4)]
for k,(dx,dy,m) in enumerate(((.03,.20,'pinki'),(-.055,.17,'mint'),(-.02,.265,'icing'))):
    c=at(dx,dy); lathe('cu',[(0,.036),(.027,.036),(.030,.034),(.021,0),(0,0)],c,'choc' if k!=1 else 'crust',g,24); lathe('ci',[(0,.040),(.007,.036),(.013,.027),(.012,.024),(.021,.017),(.020,.013),(.028,.004),(.026,0),(0,0)],(c[0],c[1],c[2]+.035),m,g,26); ball('ch',(c[0],c[1],c[2]+.078),.0075,'jam',grp=g)
for k in range(11): a=k*2.39; q=.020+.012*(k%3); x_,y_=at(.33,.02+.0)[0]+q*math.cos(a)*1.0,TY+.29+q*math.sin(a)*1.3; ball('sw',(x_,y_,TZ+.008+.012*(k%2)),.0085,('apple','petal3','mint','pinki','orange')[k%5],1.2,1,1,grp=g)
# teapot and two full cups, by the clean plate
Q_=at(-.31,.25); ball('tp',(Q_[0],Q_[1],Q_[2]+.058),.062,'blue',1,1,.92,grp=g); lathe('tl',[(0,.034),(.008,.030),(.009,.022),(.004,.016),(.030,.008),(.036,0),(0,0)],(Q_[0],Q_[1],Q_[2]+.108),'blue',g,26); tube('ts',[(Q_[0]+.045,Q_[1]-.02,Q_[2]+.045),(Q_[0]+.085,Q_[1]-.04,Q_[2]+.070),(Q_[0]+.105,Q_[1]-.05,Q_[2]+.105)],.0095,'blue',g,12); tube('th',[(Q_[0]-.050,Q_[1]+.02,Q_[2]+.090),(Q_[0]-.095,Q_[1]+.04,Q_[2]+.085),(Q_[0]-.090,Q_[1]+.04,Q_[2]+.035),(Q_[0]-.050,Q_[1]+.02,Q_[2]+.030)],.006,'blue',g,10)
for dx,dy,ro in ((.13,-.60,1.2),(-.10,.60,-1.)): c=at(dx,dy); mugs(c[0],c[1],c[2],g,ro); disc((c[0],c[1],c[2]+.070),.034,.002,'tea',.0005,20)
# the flowers, alive again and more of them
g='bloom'
for i in range(13):
    a=i*2.4; q=.045+.085*math.sqrt(i/13); hgt=.20+.05*math.cos(i*1.7)+(.05 if i<4 else 0); c=Vector((TX+.04,TY,TZ+.15)); tip=c+Vector((q*math.cos(a),q*math.sin(a),hgt)); tube('sb',[tuple(c),tuple(c+Vector((q*.35*math.cos(a),q*.35*math.sin(a),hgt*.55))),tuple(tip)],.0019,'stem',g,5)
    n_=(tip-c); n_.z*=.75; Q=n_.normalized().to_track_quat('Z','Y').to_matrix().to_4x4(); col=('petal','petal2','petal3','petal4')[i%4]; rr=.026 if i%4 else .030
    for ring,(np_,k2,lift) in enumerate(((8,1.,.28),(6,.66,.62),(4,.36,1.0))):
        for k in range(np_):
            t=(k+.5*ring)/np_*6.283; P2=lambda l,w,h_: Q@Vector(((l*math.cos(t)-w*math.sin(t))*rr*k2,(l*math.sin(t)+w*math.cos(t))*rr*k2,h_*rr*lift+ring*.0016)); me=bpy.data.meshes.new('pe'); me.from_pydata([tuple(tip+P2(*p)) for p in ((.12,0,0),(.6,.30,.35),(1.0,.26,.75),(1.12,0,.85),(1.0,-.26,.75),(.6,-.30,.35),(.62,0,.22))],[],[(0,6,1),(1,6,2),(2,6,3),(3,6,4),(4,6,5),(5,6,0)]); me.update(); o=add('pe',me,g,col); boxuv(o,2); [setattr(p,'use_smooth',True) for p in me.polygons]
    lathe('po',[(0,.006),(.005,.004),(.006,0),(0,0)],tuple(tip+Q@Vector((0,0,.004))),'pollen',g,10,rot=Q.to_euler())
    if i%2: t=a+1.2; b_=c+Vector((q*.4*math.cos(a),q*.4*math.sin(a),hgt*.5)); d_=Vector((math.cos(t),math.sin(t),.4)); s_=Vector((-math.sin(t),math.cos(t),0)); me=bpy.data.meshes.new('lf'); me.from_pydata([tuple(b_),tuple(b_+d_*.03+s_*.010),tuple(b_+d_*.058-Vector((0,0,.010))),tuple(b_+d_*.03-s_*.010),tuple(b_+d_*.03-Vector((0,0,.004)))],[],[(0,4,1),(1,4,2),(2,4,3),(3,4,0)]); me.update(); o=add('lf',me,g,'stem'); boxuv(o,2)
# ---- toys, everywhere
g='toys'
ball('bal',(2.02,6.02,.115),.115,'red',grp=g); [lathe('bn',[(.0005,.1155),(.030,.1115),(.060,.0985)],(2.02,6.02,.115),'paperw',g,30,rot=(q,.3,0)) for q in (.5,2.6)]
for i,(dx,dy,z,rz,m) in enumerate(((0,0,0,.1,'blue'),(.075,.01,0,.4,'yellow'),(.035,.075,0,-.2,'red'),(.02,.02,.062,.5,'mint'),(.055,.04,.062,-.1,'pinki'),(.035,.03,.124,.3,'orange'),(.035,.03,.186,.9,'blue'),(.13,.10,0,.9,'red'),(-.10,.06,0,.2,'yellow'),(.05,-.13,0,1.2,'mint'))): box('bk',(3.78+dx,5.30+dy,z+.031),(.060,.060,.060),m,g,2,.004,(0,0,rz))
def doll(x,y,rz,dress,hair,k=1.,z0=0):
    R_=Matrix.Translation((x,y,z0))@Matrix.Rotation(rz,4,'Z'); W=lambda a,b_,c:tuple((R_@Vector((a*k,b_*k,c*k)))); lathe('dd',[(0,.0),(.085*k,.0),(.080*k,.012*k),(.040*k,.105*k),(.030*k,.128*k),(0,.13*k)],W(0,0,.008),dress,g,26,sx=1,sy=.9); ball('dh',W(0,0,.170),.046*k,'skin',grp=g); ball('hh',W(0,-.012,.180),.050*k,hair,1,.95,.98,grp=g); [ball('hp',W(q*.055,-.012,.165),.018*k,hair,1,1,1.7,grp=g) for q in (-1,1)]; [tube('da',[W(q*.030,0,.115),W(q*.070,.020,.085),W(q*.078,.045,.060)],.011*k,'skin',g,8) for q in (-1,1)]; [tube('dl',[W(q*.026,.03,.02),W(q*.034,.10,.018),W(q*.036,.135,.018)],.0125*k,'paperw',g,8) for q in (-1,1)]; [ball('df',W(q*.037,.145,.024),.015*k,'black',grp=g) for q in (-1,1)]; [ball('de',W(q*.016,.044,.172),.0045*k,'eye',grp=g) for q in (-1,1)]
doll(2.93,6.28,2.75,'rose','hair',1.25); doll(3.20,6.36,3.2,'yellow','crust',1.15); doll(3.46,6.30,3.6,'blue','hair',1.05)          # three of them, in a row
# rabbit
rx,ry=2.22,6.42; ball('r1',(rx,ry,.085),.085,'paperw',.9,1,1.05,grp=g); ball('r2',(rx+.01,ry-.02,.205),.058,'paperw',grp=g); [tube('r3',[(rx+q*.022,ry-.01,.245),(rx+q*.035,ry+.005,.30),(rx+q*.045,ry+.0,.355)],.016,'paperw',g,10) for q in (-1,1)]; [ball('r4',(rx+q*.05,ry-.085,.035),.032,'paperw',.8,1.6,.8,grp=g) for q in (-1,1)]; [ball('r5',(rx+q*.022,ry-.072,.215),.006,'eye',grp=g) for q in (-1,1)]; ball('r6',(rx,ry-.078,.198),.006,'pinki',grp=g)
# tea party on the rug
for i,(dx,dy) in enumerate(((0,0),(.17,.06),(.05,.19),(-.14,.11))): c=(2.62+dx,5.86+dy,.012); lathe('ts',[(0,.004),(.030,.004),(.036,.008),(.037,.006),(.02,0),(0,0)],c,('pinki','mint','petal3','icing')[i],g,22); lathe('tc',[(0,.004),(.011,.004),(.020,.026),(.022,.026),(.013,0),(0,0)],(c[0],c[1],c[2]+.006),('pinki','mint','petal3','icing')[i],g,20)
ball('tp2',(2.56,5.98,.045),.034,'icing',grp=g); tube('tq',[(2.585,5.96,.04),(2.615,5.94,.055),(2.625,5.935,.075)],.006,'icing',g,8)
# doll's house, with its lights on
hx,hy=4.10,4.98; box('h1',(hx,hy,.005),(.30,.52,.01),'wood',g); box('h2',(hx+.145,hy,.21),(.01,.52,.40),'rose',g,2); [box('h3',(hx,hy+q*.255,.21),(.30,.01,.40),'cream',g,2) for q in (-1,0,1)]; [box('h4',(hx,hy,z),(.30,.52,.01),'cream',g,1) for z in (.21,.41)]; [box('h5',(hx,hy+q*.145,.52),(.34,.375,.012),'jam',g,1,.002,(-q*.72,0,0)) for q in (-1,1)]; [box('h6',(hx+.02,hy+a,.03+z),(.07,.09,.035),m,g) for a,z,m in ((.13,0,'blue'),(-.13,.21,'pinki'),(.12,.21,'mint'),(-.12,0,'yellow'))]; [lathe('hl',[(0,.012),(.010,.010),(.012,0),(0,0)],(hx+.03,hy+a,z),'glow','fairy',10) for a,z in ((.13,.185),(-.13,.185),(.13,.385),(-.13,.385))]
# rocking horse
qx,qy=1.78,6.72; [tube('k1',[(qx-.02+q*.10,qy-.34,.13),(qx-.02+q*.10,qy-.12,.022),(qx-.02+q*.10,qy+.12,.022),(qx-.02+q*.10,qy+.34,.13)],.016,'red',g,10) for q in (-1,1)]; ball('k2',(qx-.02,qy,.38),.105,'cream',.85,1.75,.95,grp=g); tube('k3',[(qx-.02,qy-.13,.42),(qx-.02,qy-.22,.54),(qx-.02,qy-.25,.62)],.055,'cream',g,14); ball('k4',(qx-.02,qy-.31,.62),.055,'cream',.85,1.7,.9,grp=g); [tube('k5',[(qx-.02+a*.065,qy+b_*.13,.32),(qx-.02+a*.095,qy+b_*.17,.04)],.020,'cream',g,10) for a in (-1,1) for b_ in (-1,1)]; box('k6',(qx-.02,qy+.02,.478),(.13,.16,.02),'red',g,0,.008); tube('k7',[(qx-.02,qy-.17,.60),(qx-.02,qy-.13,.52),(qx-.02,qy-.07,.47)],.022,'hair',g,8); tube('k8',[(qx-.02,qy+.17,.42),(qx-.02,qy+.24,.36),(qx-.02,qy+.25,.24)],.020,'hair',g,8)
# top, drum, crayons and paper on the boards
lathe('tpn',[(0,.115),(.005,.113),(.005,.075),(.045,.062),(.050,.052),(.030,.028),(.004,.003),(0,0)],(2.42,5.02,0),'blue',g,28,rot=(.16,.1,0)); lathe('dr',[(0,.12),(.088,.12),(.092,.116),(.092,.004),(.088,0),(0,0)],(3.46,5.02,0),'red',g,36); lathe('dr2',[(0,.123),(.084,.122),(.084,.12)],(3.46,5.02,0),'paperw',g,36); [lathe('dr3',[(.0925,z+.010),(.096,z+.008),(.096,z),(.0925,z-.002)],(3.46,5.02,0),'yellow',g,36) for z in (.004,.106)]
def drawing(c,w,rz,m,face=None):
    h=w*560/760; o=quad('dw',[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],m,g); u2=o.data.uv_layers['UVMap']; [setattr(u2.data[l],'uv',q) for l,q in zip(o.data.polygons[0].loop_indices,((0,0),(1,0),(1,1),(0,1)))]; o.location=c; o.rotation_euler=(math.pi/2,rz,math.pi) if face else (0,0,rz); return o
drawing((2.72,5.42,.0135),.30,-1.9,'drawC'); drawing((3.05,5.20,.004),.30,-1.2,'drawB')
for i in range(6): a=i*1.3; box('cy',(2.86+.05*math.cos(a)+i*.02,5.36+.07*math.sin(a),.016),(.085,.008,.008),('red','blue','yellow','mint','orange','rose')[i],g,0,.002,(0,0,a))
# bunting over the bed
pts=[(1.25+i*.29,CY1-.03,2.20-.13*math.sin((i%5)/5*math.pi)) for i in range(12)]; tube('bn',pts,.003,'paperw',g,5)
for i in range(11): p,q=Vector(pts[i]),Vector(pts[i+1]); m_=(p+q)/2; me=bpy.data.meshes.new('fg'); me.from_pydata([tuple(p*.9+q*.1),tuple(p*.1+q*.9),(m_.x,m_.y,m_.z-.17)],[],[(0,1,2)]); me.update(); o=add('fg',me,g,('red','yellow','mint','blue','pinki')[i%5]); boxuv(o,2); k_=o.modifiers.new('s','SOLIDIFY'); k_.thickness=.002
# ---- around the picture: drawings on the wall, a string of small lights
g='notes'
drawing((3.34,CY0+.004,.98),.27,.05,'drawA',1); drawing((2.96,CY0+.004,1.02),.23,-.06,'drawB',1); drawing((2.68,CY0+.004,.90),.20,.09,'drawC',1)
def smallframe(c,rz,w,h,m):
    R_=Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(-.18,4,'X')
    for d_,p,mm in (((w,.014,h),(0,0,h/2),'wood'),((w-.024,.004,h-.024),(0,-.0065,h/2),'paperw')): o=box('sf',(0,0,0),d_,mm,g,0,.002); o.matrix_world=R_@Matrix.Translation(p)
def inside(c,rz,w,h,m,uvb):
    smallframe(c,rz,w,h,m); o=quad('sq',[(-(w-.045)/2,-.0092,.0225),((w-.045)/2,-.0092,.0225),((w-.045)/2,-.0092,h-.0225),(-(w-.045)/2,-.0092,h-.0225)],m,g); o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(-.18,4,'X'); u2=o.data.uv_layers['UVMap']; a_,b_,c_,d_=uvb; [setattr(u2.data[l],'uv',q) for l,q in zip(o.data.polygons[0].loop_indices,((a_,b_),(c_,b_),(c_,d_),(a_,d_)))]
inside((3.44,4.14,DZ),math.pi+.45,.105,.135,'drawA',(.60,.05,.90,.48)); inside((2.98,4.10,DZ),math.pi-.15,.12,.095,'drawB',(.2,.05,.85,.85))
ln=[(2.50+i*.115,CY0+.075+.02*math.sin(i*1.9),1.235-.055*abs(math.sin(i*.9))) for i in range(11)]; tube('lw',ln,.0016,'black',g,5); [lathe('lb',[(0,.0),(.006,-.004),(.0075,-.013),(.004,-.021),(0,-.022)],p,'glow','fairy2',10) for p in ln]
for k,(y,rz) in enumerate(((TY-.44,math.pi/2+.08),(TY-.01,math.pi/2),(TY+.43,math.pi/2-.1))): chair('cF',TX-.70,y,rz,'feast')      # three more places, on the window side
