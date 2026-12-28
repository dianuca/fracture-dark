# Denoises the baked light, packs moon / lamp / hall into one picture per part, and copies the models over.
import numpy as np,cv2,json,shutil,pyoidn,sys
O='/home/claude/dark/out/'; A='/home/claude/dark/site/assets/'
def den(a):
    d=pyoidn.Device(); d.commit(); a=np.ascontiguousarray(a.astype(np.float32)); out=np.zeros_like(a); f=pyoidn.Filter(d,'RT'); f.set_image('color',a,pyoidn.OIDN_FORMAT_FLOAT3,a.shape[1],a.shape[0]); f.set_image('output',out,pyoidn.OIDN_FORMAT_FLOAT3,a.shape[1],a.shape[0]); f.set_bool('hdr',True); f.commit(); f.execute(); return out
import os,subprocess
if len(sys.argv)<2:                                                 # one part per process, so memory is given back
    import glob
    meta={}
    for k in sorted({os.path.basename(f)[:-9] for f in glob.glob(O+'*_moon.npy')}): meta[k]=json.loads(subprocess.run([sys.executable,__file__,k],check=True,capture_output=True,text=True).stdout.strip().splitlines()[-1])
    json.dump(meta,open(A+'light.json','w')); print(meta); shutil.copy(O+'house.glb',A); shutil.copy(O+'ext.glb',A); sys.exit()
for k in sys.argv[1:2]:
    ch=[];sc=[]
    for l in ('moon','lamp','hall'):
        a=np.load(O+f'{k}_{l}.npy',mmap_mode='r').mean(2,dtype=np.float32); a=np.repeat(a[...,None],3,2); a=np.minimum(a,np.percentile(a,99.97)*1.5)
        try: a=den(a)
        except Exception as e: print('denoise',e); a=cv2.bilateralFilter(a,5,.2,2)
        g=np.maximum(a.mean(2),0); s=float(max(.05,np.percentile(g,99.9))); sc.append(round(s**.5,4)); ch.append(np.sqrt(np.clip(g/s,0,1)))
    im=np.dstack(ch); im=im+(np.random.default_rng(1).random(im.shape)-.5)/255*.9; im=(np.clip(im,0,1)*255+.5).astype(np.uint8)[::-1]
    cv2.imwrite(A+f'light-{k}.webp',im[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,95]); cv2.imwrite(O+f'p_{k}.jpg',cv2.resize(im[...,::-1],(900,900))); print(json.dumps(sc))
