"""v3 sound design: dense foley driven by window.EV, built on lemo-opuscar's sfx.py (MIT)."""
import json, numpy as np, soundfile as sf
import lemo_sfx as X
SR = X.SR
rng = np.random.default_rng(11)
ev = json.load(open('events.json')); DUR = ev['DUR']; EV = sorted(ev['EV'], key=lambda e: e['t'])

def env(n, a=.002, d=.1):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def paper(v=1):
    w = X.noise(.2); x = X.bp(w, 1200 + 800 * rng.random(), 6500) * env(len(w), .008, .05 + .03 * rng.random())
    return X.norm(x, .45 * v)
def tick(v=1):
    w = X.noise(.04); x = X.hp(w, 2500) * env(len(w), .0005, .006); return X.norm(x, .35 * v)
def coin(v=1):
    t = np.arange(int(.35 * SR)) / SR; f = 2400 + 600 * rng.random()
    x = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in [(1, 1), (1.51, .5), (2.27, .3)]) * np.exp(-t / .07)
    return X.norm(x, .3 * v)
def flip(v=1):
    return X.clack(1.4 + .4 * rng.random(), .6 * v)
def alarm(v=1):
    t = np.arange(int(.5 * SR)) / SR; x = np.sign(np.sin(2 * np.pi * 880 * t)) * (np.sin(2 * np.pi * 8 * t) > 0)
    return X.norm(X.lp(x, 3000) * np.exp(-t / .3), .18 * v)
def stamp(v=1):
    th = X.thump(1, 90); ck = X.click(.7, 1); n = max(len(th), len(ck)); x = np.zeros(n); x[:len(th)] += th; x[:len(ck)] += .5 * ck
    return X.norm(x, .8 * v)
def scratch(d, v=1):
    x = X.bp(X.noise(d), 1800, 6000); n = len(x)
    am = .6 + .4 * np.sin(2 * np.pi * (11 + 3 * rng.random()) * np.arange(n) / SR)
    e = np.minimum(1, np.arange(n) / (.05 * SR)) * np.minimum(1, (n - np.arange(n)) / (.08 * SR))
    return X.norm(x * am * e, .16 * v)
def press(v=1):
    return X.norm(np.concatenate([X.creak(.6), X.thump(1, 55)]), .7 * v)
def sweep(v=1):
    out = np.zeros(int(.9 * SR))
    for k in range(3):
        w = X.noise(.22); s = X.bp(w, 900, 5000) * env(len(w), .03, .08); i = int(k * .27 * SR); out[i:i + len(s)] += s
    return X.norm(out, .35 * v)
def keys(d, v=1):
    out = np.zeros(int((d + .2) * SR)); t = 0
    while t < d:
        k = tick(.9 + .4 * rng.random()); i = int(t * SR); out[i:i + len(k)] += k[:len(out) - i]; t += .06 + .06 * rng.random()
    return out * v
def shine(v=1):
    t = np.arange(int(.7 * SR)) / SR; f = 2600 + 900 * t / .7
    x = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in [(1, 1), (2.01, .35), (3.02, .15)]) * np.minimum(1, t / .04) * np.exp(-t / .22)
    return X.norm(x, .22 * v)
GEN = {
    'pop': lambda g: X.pop(.55 * g) * (1 + 0 * rng.random()),
    'paper': lambda g: paper(g),
    'thump': lambda g: X.thump(.7 * g, 60 + 30 * rng.random()),
    'tick': lambda g: tick(g),
    'stamp': lambda g: stamp(g),
    'whoosh': lambda g: X.whoosh(.32 + .18 * rng.random(), .32 * g),
    'coin': lambda g: coin(g),
    'flip': lambda g: flip(g),
    'alarm': lambda g: alarm(g),
    'click': lambda g: X.click(1.0, .8 * g),
    'ding': lambda g: X.ding(.4 * g),
    'press': lambda g: press(g),
    'trash': lambda g: paper(1.2 * g),
    'sweep': lambda g: sweep(g),
    'creak': lambda g: X.norm(X.creak(.7), .5 * g),
    'shine': lambda g: shine(g),
}
out = np.zeros((int((DUR + 1) * SR), 2))
last = {}
for e in EV:
    ty, t, g = e['type'], e['t'], e.get('g', 1)
    if ty == 'typing': x = keys(e.get('dur', 2), .8 * g)
    elif ty == 'scratch': x = scratch(e.get('dur', 1), g)
    else:
        if t - last.get(ty, -9) < (.09 if ty in ('tick', 'flip', 'coin') else .22): continue   # avoid machine-gun repeats of one type
        x = GEN[ty](g) * (.8 + .4 * rng.random())                                              # vary takes
    last[ty] = t
    pan = float(np.clip(rng.normal(0, .25), -.6, .6))
    i = int(t * SR); x = np.asarray(x, dtype=float); j = min(len(out), i + len(x))
    out[i:j, 0] += x[:j - i] * np.sqrt((1 - pan) / 2) * 1.414
    out[i:j, 1] += x[:j - i] * np.sqrt((1 + pan) / 2) * 1.414
print('events', len(EV))
sf.write('sfx.wav', out.astype(np.float32), SR)
