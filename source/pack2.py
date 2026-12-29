# The same finishing for what came later (rooms2.py): denoise, pack, squeeze, and drop the pictures the house already carries.
import json,subprocess,sys,shutil
src=open('/home/claude/dark/src/pack.py').read().replace("/home/claude/dark/out/","/home/claude/dark/out2/").replace("shutil.copy(O+'house.glb',A); shutil.copy(O+'ext.glb',A)","pass").replace("json.dump(meta,open(A+'light.json','w'))","old=json.load(open(A+'light.json')); old.update(meta); json.dump(old,open(A+'light.json','w'))")
open('/tmp/_pack2.py','w').write(src); subprocess.run([sys.executable,'/tmp/_pack2.py'],check=True)
A='/home/claude/dark/site/assets/'; shutil.copy('/home/claude/dark/out2/pivots.json',A+'pivots.json')
subprocess.run(['node','/home/claude/dark/src/squeeze.mjs','/home/claude/dark/out2/late.glb',A+'late.glb'],check=True)
subprocess.run(['node','/home/claude/dark/src/strip.mjs',A+'late.glb'],check=True)
