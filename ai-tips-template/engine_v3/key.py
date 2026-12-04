import sys, numpy as np
from PIL import Image
from scipy import ndimage
def key(src, dst, maxw):
    im=np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    r,g,b=im[...,0],im[...,1],im[...,2]
    gr=g-np.maximum(r,b)
    cand=(gr>38)&(g>90)
    lab,n=ndimage.label(cand)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(edge))
    # interior holes: green components whose median color is close to the sampled background
    bgc=np.median(im[bg],axis=0)
    for k in range(1,n+1):
        if k in edge: continue
        m=lab==k
        if m.sum()<30: continue
        if np.linalg.norm(np.median(im[m],axis=0)-bgc)<70: bg|=m
    # soft edge: distance-based feather + partial alpha for semi-green border pixels
    bgd=ndimage.binary_dilation(bg,iterations=2)
    a=np.where(bg,0.0,1.0)
    rim=bgd&~bg
    a[rim]=np.clip(1-(gr[rim]-10)/40,0,1)
    a=ndimage.gaussian_filter(a,0.7); a[bg]=0
    # despill near edges
    near=ndimage.binary_dilation(bg,iterations=6)
    lim=np.maximum(r,b)
    g2=np.where(near&(g>lim),lim+(g-lim)*0.15,g)
    out=np.dstack([r,g2,b,a*255]).clip(0,255).astype(np.uint8)
    o=Image.fromarray(out,'RGBA'); bb=o.getbbox(); o=o.crop(bb)
    if o.width>maxw: o=o.resize((maxw,int(o.height*maxw/o.width)),Image.LANCZOS)
    o.save(dst,optimize=True)
for s,d,w in zip(sys.argv[1::3],sys.argv[2::3],sys.argv[3::3]): key(s,d,int(w)); print(d)
