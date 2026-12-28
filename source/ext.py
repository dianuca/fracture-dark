# One more length of hall, for when it stretches.
exec(open('/home/claude/dark/src/house.py').read())
for g in list(G): G[g]=[]
L=4.8
def sh(p,m,uv=(0,0)): quad('x',p,m,'ext',uv)
sh([(-HW,0,0),(-HW,L,0),(HW,L,0),(HW,0,0)],'floor'); sh([(-HW,0,HH),(HW,0,HH),(HW,L,HH),(-HW,L,HH)],'plaster')
def W2(side,a,b,z0,z1,m): wall(side,a,b,z0,z1,m,'x','ext')
for side,dy in ((-1,1.5),(1,3.3)):
    c0,c1=dy-.517,dy+.517
    for a,b in ((0,c0),(c1,L)): 
        W2(side,a,b,WZ,HH,'paper'); W2(side,a,b,0,WZ,'green'); n=max(1,round((b-a)/.52)); box('sk',(side*(HW-.013),(a+b)/2,.085),(.026,b-a,.17),'green','ext',1,.006); box('ra',(side*(HW-.018),(a+b)/2,WZ),(.036,b-a,.05),'green','ext',1,.012); box('ra',(side*(HW-.008),(a+b)/2,WZ-.075),(.016,b-a,.09),'green','ext',1); box('ra',(side*(HW-.008),(a+b)/2,.215),(.016,b-a,.09),'green','ext',1)
        for i in range(n+1): y=min(max(a+(b-a)*i/n,a+.045),b-.045); box('ms',(side*(HW-.008),y,.595),(.016,.09,.67),'green','ext',2)
    W2(side,c0,c1,2.157,HH,'paper'); box('cor',(side*(HW-.03),L/2,HH-.045),(.06,L,.09),'plaster','ext',1,.02); door('d',side*(HW+.012),dy,0,(math.pi/2 if side<0 else -math.pi/2),'trim','ext',w=.82,h=2.05)
os_=G['ext']; dg=bpy.context.evaluated_depsgraph_get()
for o in os_:
    if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
for o in list(S.collection.objects):
    if o not in os_: bpy.data.objects.remove(o)
[o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active=os_[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name='ext'; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); print(len(o.data.polygons))
bpy.ops.export_scene.gltf(filepath='/home/claude/dark/out/ext.glb',use_selection=True,export_image_format='NONE',export_yup=True)
