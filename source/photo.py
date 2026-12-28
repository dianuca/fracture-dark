# The picture in the frame: someone small, seen from behind, already standing at the two doors.
exec(open('/home/claude/dark/src/run1.py').read())
import cv2
for o in G['end']+G['endL']+G['endR']: o.location.y-=E-7.6
g='me'; x,y=.02,5.95; M=lambda n,p,m,**k: lathe(n,p,(x,y,0),m,g,36,**k)
mat('coaty','#40566a',.9); mat('hat','#a39a84',.95); mat('boot','#3a2420',.4)
M('coat',[(0,.36),(.165,.36),(.172,.38),(.150,.55),(.118,.72),(.095,.80),(.062,.835),(0,.84)],'coaty',sx=1.05,sy=.82)
M('scarf',[(0,.80),(.07,.80),(.082,.82),(.078,.85),(.06,.862),(0,.862)],'coatk'); ball('hd',(x,y,.94),.092,'hair',.96,1,1.04,grp=g)
lathe('hatb',[(0,.0),(.100,.0),(.104,.012),(.103,.034),(.096,.04),(.090,.075),(.066,.112),(.03,.130),(0,.133)],(x,y,.935),'hat',g,40); ball('pom',(x,y,1.085),.030,'hat',grp=g)
for q in (-1,1): tube('leg',[(x+q*.06,y,.38),(x+q*.062,y+.004,.22),(x+q*.064,y,.10)],.034,'blue',g); lathe('bt',[(0,.17),(.047,.17),(.049,.15),(.044,.06),(.052,.03),(.052,.0),(0,0)],(x+q*.064,y+.008,0),'boot',g,24,sx=.92,sy=1.25)
tube('arm',[(x-.10,y,.77),(x-.165,y+.01,.63),(x-.178,y+.02,.50)],.036,'coaty',g); tube('arm',[(x+.10,y,.77),(x+.17,y,.64),(x+.19,y-.01,.51)],.036,'coaty',g); ball('hd',(x+.192,y-.012,.468),.026,'skin',grp=g); ball('hd',(x-.180,y+.022,.462),.026,'skin',grp=g)
bx,by,bz=x+.215,y-.03,.20
ball('b',(bx,by,bz),.062,'fur',.9,.8,1.1,grp=g); ball('b',(bx+.005,by,bz+.098),.05,'fur',1,.9,.95,grp=g); [ball('b',(bx+q*.036,by,bz+.14),.018,'fur',grp=g) for q in (-1,1)]; [ball('b',(bx+q*.03,by,bz-.075),.024,'fur',.9,.9,1.7,grp=g) for q in (-1,1)]; tube('b',[(bx-.03,by,bz+.03),(bx-.03,by+.01,bz+.13),(bx-.022,by+.015,bz+.25)],.017,'fur',g); tube('b',[(bx+.045,by,bz+.04),(bx+.085,by,bz-.01)],.018,'fur',g)
for q,c in ((-.415,(1,.6,.28)),(.415,(.72,.86,1))): light('sl','AREA',(q,7.585,.02),aim((0,0,0),(0,-1,-.02)),3.2,c,shape='RECTANGLE',size=.62,size_y=.03); light('sg','AREA',(q,7.4,.012),aim((0,0,0),(0,.4,1)),1.6,c,shape='RECTANGLE',size=.6,size_y=.25)
light('fl','AREA',(.1,3.0,1.7),aim((.1,3.0,1.7),(0,6.6,.8)),34,(1,.86,.68),shape='RECTANGLE',size=.5,size_y=.5)
for q in LM+[LK,LK2]: q.hide_render=True
S.cycles.samples=110; S.cycles.use_denoising=True; S.render.resolution_x=620; S.render.resolution_y=820; S.view_settings.view_transform='AgX'; S.view_settings.exposure=1.3
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co; c.lens=40; co.location=(-.05,3.35,1.12); co.rotation_euler=aim((-.05,3.35,1.12),(.02,6.6,.88)); S.render.filepath='/home/claude/dark/out/photo.png'; bpy.ops.render.render(write_still=True)
def finish(src,dst):
    a=cv2.imread(src).astype(np.float32)/255; g_=a.mean(2,keepdims=True); a=a*.62+g_*.38; a=a*.80+np.array([.085,.115,.135]); a=a*np.array([.88,.97,1.04]); h,w=a.shape[:2]; Y_,X_=np.mgrid[0:h,0:w]; v=((X_/w-.5)**2+(Y_/h-.5)**2)*2; a*=(1-.35*v)[...,None]; a+=np.random.default_rng(2).normal(0,.016,(h,w,1)); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),.9); im=(np.clip(a,0,1)*255).astype(np.uint8); cv2.imwrite(dst,im); return im
O='/home/claude/dark/out/'; im=finish(O+'photo.png',O+'photo.jpg'); cv2.imwrite(T+'kidphoto_c.png',cv2.resize(im,(1024,1024),interpolation=cv2.INTER_CUBIC)); cv2.imwrite(T+'kidphoto_n.png',np.full((64,64,3),(255,128,128),np.uint8)); cv2.imwrite(T+'kidphoto_r.png',np.full((64,64,3),(0,110,0),np.uint8))
# the same picture, remembered: both doors open
for o in G['endL']+G['endR']: o.hide_render=True
for q,c_ in ((-.415,(1,.66,.34)),(.415,(.86,.93,1))):
    m=bpy.data.materials.new('op'); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(0,0,0,1); p.inputs['Emission Color'].default_value=(*c_,1); p.inputs['Emission Strength'].default_value=5; me=bpy.data.meshes.new('op'); me.from_pydata([(q-.33,8.3,0),(q+.33,8.3,0),(q+.33,8.3,2.1),(q-.33,8.3,2.1)],[],[(0,1,2,3)]); me.materials.append(m); S.collection.objects.link(bpy.data.objects.new('op',me)); light('ol','AREA',(q,7.75,1.05),aim((0,0,0),(-q*.2,-1,-.12)),60,c_,shape='RECTANGLE',size=.6,size_y=2)
S.view_settings.exposure=.7; S.render.filepath=O+'photo2.png'; bpy.ops.render.render(write_still=True); im=finish(O+'photo2.png',O+'photo2.jpg'); cv2.imwrite('/home/claude/dark/site/assets/photo-open.jpg',cv2.resize(im,(620,820)),[cv2.IMWRITE_JPEG_QUALITY,88])
