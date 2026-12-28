exec(open('/home/claude/dark/src/run1.py').read())
import sys,time
SZ=int(sys.argv[1]); SPP=int(sys.argv[2]); O='/home/claude/dark/out/'
def sel(os): bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os]; bpy.context.view_layer.objects.active=os[0]
def join(name,groups):
    os=[o for g in groups for o in G[g]]; dg=bpy.context.evaluated_depsgraph_get()
    for o in os:
        if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
    sel(os); bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=name; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return o
bpy.context.view_layer.update()
for o in G['shell']+G['shell2']:                                             # every sheet faces into its room
    p=o.data.polygons[0]; c=o.matrix_world@p.center; t=Vector((-3.1,3.3 if c.y<5.7 else 7.7,1.3)) if c.x<-1.0 else Vector((2.8,5.4 if c.y<7.55 else 9.6,1.3)) if c.x>1.0 else Vector((0,c.y if abs(c.x)>.5 or c.z<.1 or c.z>2.7 else 3.,1.35))
    if p.normal.dot(t-c)<0: p.flip(); o.data.update()
shell=join('shell',['shell']); things=join('things',['trimh','kit','small']); A,B,C=[join(k,[k]) for k in ('chairA','chairB','chairC')]; end=join('end',['end']); glass=join('glass',['glass']); pane=join('pane',['pane']); bh=join('bulbh',['bulbh']); bk=join('bulbk',['bulbk']); kid=join('kid',['kid']); eL=join('endL',['endL']); eR=join('endR',['endR']); pane2=join('pane2',['pane2']); bc=join('bulbc',['bulbc']); more=join('more',['more']); shell2=join('shell2',['shell2']); pane3=join('pane3',['pane3']); pane4=join('pane4',['pane4']); bd=join('bulbd',['bulbd']); MEMO=[join(k,[k]) for k in ('wilt','bloom','feast','toys','notes')]; EXTRA=[join(k,[k]) for k in ('note','flame','fairy','fairy2')]
def lm(os,margin):
    for o in os: u=o.data.uv_layers.new(name='LM'); o.data.uv_layers.active=u
    sel(os); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0,area_weight=0,correct_aspect=True,scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=margin,rotate=True,margin_method='FRACTION'); bpy.ops.object.mode_set(mode='OBJECT')
lm([shell],.0025); lm([things,A,B,C],.0011); lm([kid],.0013); lm([shell2],.0025); lm([more],.0013); lm(MEMO,.0009)
for o in (shell,things,A,B,C,end,kid,eL,eR,more,shell2): print(o.name,len(o.data.polygons),flush=True)
imgs={k:bpy.data.images.new(k,SZ,SZ,float_buffer=True,is_data=True) for k in ('shell','things','kid','shell2','more','memo')}
for m in bpy.data.materials:                                     # every material bakes into the picture of whatever wears it
    n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.name='BAKE'
def target(k):
    for m in bpy.data.materials: n=m.node_tree.nodes['BAKE']; n.image=imgs[k]; m.node_tree.nodes.active=n; [setattr(q,'select',q==n) for q in m.node_tree.nodes]
S.cycles.samples=SPP; S.cycles.max_bounces=6; S.cycles.diffuse_bounces=6; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.02; S.cycles.sample_clamp_indirect=4; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False
bk_=S.render.bake; bk_.use_pass_direct=True; bk_.use_pass_indirect=True; bk_.use_pass_color=False; bk_.margin=6; bk_.use_clear=False
eL.hide_render=eR.hide_render=end.hide_render=C.hide_render=True; glass.hide_render=True; [setattr(o,'hide_render',True) for o in MEMO[1:]+EXTRA]; b.inputs['Emission Strength'].default_value=0
L={'hall':[LH],'moon':LM,'lamp':[LK,LK2,LK4]}
if __name__=='__main__' and 'nobake' not in sys.argv:
  for ln,ls in L.items():
    for q in (LH,LK,LK2,LK4,*LM): q.hide_render=q not in ls
    for k,os in (('shell',[shell]),('things',[things,A,B]),('kid',[kid]),('shell2',[shell2]),('more',[more]),('memo',MEMO)):
        if 'only='+k not in sys.argv and any(a.startswith('only=') for a in sys.argv): continue
        if ln=='hall' and k not in ('shell','things'): np.save(O+f'{k}_{ln}.npy',np.zeros((SZ,SZ,3),np.float32)); continue      # the hall lamp never reaches these
        im=imgs[k]; im.pixels.foreach_set(np.zeros(SZ*SZ*4,np.float32)); target(k); t=time.time()
        for o in os:
            if k=='memo': [setattr(m_,'hide_render',m_ is not o) for m_ in MEMO]
            sel([o]); o.data.uv_layers.active=o.data.uv_layers['LM']; bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},use_clear=False,margin=6,uv_layer='LM')
        px=np.empty(SZ*SZ*4,np.float32); im.pixels.foreach_get(px); np.save(O+f'{k}_{ln}.npy',px.reshape(SZ,SZ,4)[...,:3]); [setattr(m_,'hide_render',m_ is not MEMO[0]) for m_ in MEMO]; print(ln,k,round(time.time()-t),'s',px.max(),flush=True)
for o in (A,B,C,end,eL,eR,glass,*MEMO,*EXTRA): o.hide_render=False
end.location.y=-100; eL.location=(.725,-100,0); eR.location=(-.725,-100,0); sel([end,eL,eR]); bpy.ops.object.transform_apply(location=True)
b.inputs['Emission Strength'].default_value=1
for m in bpy.data.materials: m.node_tree.nodes.remove(m.node_tree.nodes['BAKE'])
for o in (shell,things,A,B,C,end,kid,eL,eR,more,shell2,*MEMO): o.data.uv_layers.active=o.data.uv_layers['UVMap']; o.data.uv_layers['UVMap'].active_render=True
sel([shell,things,A,B,end,glass,pane,bh,bk,kid,eL,eR,pane2,bc,more,shell2,pane3,pane4,bd,*MEMO,*EXTRA]); bpy.ops.export_scene.gltf(filepath=O+'house.glb',use_selection=True,export_image_format='WEBP',export_image_quality=82,export_yup=True,export_apply=False,export_tangents=False)
print('done',flush=True)
