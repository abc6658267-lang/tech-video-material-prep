"""Key green-screen video clips into RGBA WebP frame sequences with a fixed crop.
usage: python3 vkey.py <in.mp4> <outdir> <maxw>"""
import sys, os, subprocess, numpy as np
from PIL import Image
from scipy import ndimage

src, out, maxw = sys.argv[1], sys.argv[2], int(sys.argv[3])
os.makedirs(out, exist_ok=True)
w, h = map(int, subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(','))
raw = subprocess.run(['ffmpeg','-loglevel','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
frames = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)

def key(im):
    im = im.astype(np.float32); r, g, b = im[..., 0], im[..., 1], im[..., 2]
    gr = g - np.maximum(r, b)
    border = np.concatenate([gr[:6].ravel(), gr[-6:].ravel(), gr[:, :6].ravel(), gr[:, -6:].ravel()])
    gb = max(np.median(border), 40.0)          # background greenness of this clip (handles darker greens)
    k = gr / gb
    a = np.clip((0.78 - k) / 0.42, 0, 1)        # fully bg when k>=0.78, fully fg when k<=0.36
    # keep only bg regions connected to the border or large enough (avoid eating green-ish details)
    bgm = k > 0.6
    lab, n = ndimage.label(bgm)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    keep = np.zeros(n + 1, bool)
    for i in range(1, n + 1):
        keep[i] = (i in edge) or sizes[i - 1] > 400
    isbg = keep[lab]
    a = np.where(bgm & ~isbg, 1.0, a)
    a = ndimage.gaussian_filter(a, 0.6)
    # un-mix the background colour from semi-transparent pixels (glows, fur, mane strands)
    bgc = np.median(np.concatenate([im[:6].reshape(-1,3), im[-6:].reshape(-1,3)]), axis=0)
    aa = np.clip(a, 0.06, 1)[..., None]
    semi = ((a > 0.02) & (a < 0.98))[..., None]
    fg = np.where(semi, (im - (1 - aa) * bgc) / aa, im).clip(0, 255)
    r, g, b = fg[..., 0], fg[..., 1], fg[..., 2]
    lim = np.maximum(r, b)
    s = np.clip(ndimage.maximum_filter(1 - a, 9) * 1.6, 0, 1)  # despill strength near the background
    g2 = np.where(g > lim, g - (g - lim) * (0.95 * s + 0.5 * (1 - s)), g)
    return np.dstack([r, g2, b, a * 255]).clip(0, 255).astype(np.uint8)

keyed = [key(f) for f in frames]
alpha = np.stack([k[..., 3] for k in keyed]).max(0)
ys, xs = np.where(alpha > 20)
pad = 6
x0, x1 = max(0, xs.min() - pad), min(w, xs.max() + pad)
y0, y1 = max(0, ys.min() - pad), min(h, ys.max() + pad)
for i, k in enumerate(keyed):
    o = Image.fromarray(k[y0:y1, x0:x1], 'RGBA')
    if o.width > maxw:
        o = o.resize((maxw, round(o.height * maxw / o.width)), Image.LANCZOS)
    o.save(f'{out}/{i + 1:04d}.webp', quality=88, method=4)
print(out, len(keyed), o.size, 'crop', (x0, y0, x1, y1))
