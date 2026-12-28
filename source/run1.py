import sys; sys.path.insert(0,'/home/claude/dark/src'); exec(open('/home/claude/dark/src/house.py').read())
# lights: three, kept apart
def light(name,kind,loc,rot,energy,col,**k):
    l=bpy.data.lights.new(name,kind); l.energy=energy; l.color=col
    for a,b in k.items(): setattr(l,a,b)
    o=bpy.data.objects.new(name,l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
LH=light('LH','POINT',(0,.55,HH-.52),(0,0,0),26,(1,.72,.42),shadow_soft_size=.03)
aim=lambda a,b:(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler()
LM=[light('LM','SPOT',(-9.2,2.3,3.75),aim((-9.2,2.3,3.75),(-3.3,3.5,.9)),5600,(.62,.76,1),spot_size=.7,shadow_soft_size=.10),light('LS','AREA',(KX0-.35,(WY0+WY1)/2,(WB+WT)/2),aim((0,0,0),(1,0,-.12)),14,(.55,.70,1),shape='RECTANGLE',size=WY1-WY0,size_y=WT-WB)]
LM+=[light('LM2','SPOT',(8.7,6.6,3.7),aim((8.7,6.6,3.7),(2.95,4.75,.35)),4600,(.62,.76,1),spot_size=.7,shadow_soft_size=.10),light('LS2','AREA',(CX1+.35,wc,(CB+CT)/2),aim((0,0,0),(-1,0,-.12)),11,(.55,.70,1),shape='RECTANGLE',size=CW1-CW0,size_y=CT-CB)]
LM+=[light('LM3','SPOT',(-9.6,9.3,3.5),aim((-9.6,9.3,3.5),(-3.4,7.55,.35)),5200,(.62,.76,1),spot_size=.8,shadow_soft_size=.12),light('LS3','AREA',(OX0-.35,oc,(OB+OT)/2),aim((0,0,0),(1,0,-.1)),22,(.55,.70,1),shape='RECTANGLE',size=OW1-OW0,size_y=OT-OB),light('LM4','SPOT',(9.4,8.0,4.1),aim((9.4,8.0,4.1),(3.3,9.95,.45)),5400,(.62,.76,1),spot_size=.75,shadow_soft_size=.10),light('LS4','AREA',(QX1+.35,qc_,(QB+QT)/2),aim((0,0,0),(-1,0,-.1)),14,(.55,.70,1),shape='RECTANGLE',size=QW1-QW0,size_y=QT-QB)]
LK4=light('LK4','POINT',(MX-hw-.36,MY1-.22,.70),(0,0,0),12,(1,.62,.30),shadow_soft_size=.05)
LK2=light('LK2','POINT',(NX,NY,.585),(0,0,0),9,(1,.62,.30),shadow_soft_size=.05)
LK=light('LK','POINT',(TX,TY,1.74-.10),(0,0,0),30,(1,.62,.30),shadow_soft_size=.03)
for m in ('glass',): MAT[m].node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1
for o in G['pane']+G['pane2']+G['pane3']+G['pane4']+G['bulbd']+G['flame']+G['fairy']+G['fairy2']+G['bulbh']+G['bulbk']+G['bulbc']+G['glass']: o.visible_shadow=False
for o in G['pane']+G['pane2']+G['pane3']+G['pane4']: o.hide_render=True
b=MAT['glow'].node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.75,.45,1); b.inputs['Emission Strength'].default_value=12
S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; [setattr(n.inputs[1],'default_value',0) for n in S.world.node_tree.nodes if n.type=='BACKGROUND']; S.render.engine='CYCLES'; S.cycles.device='CPU'
