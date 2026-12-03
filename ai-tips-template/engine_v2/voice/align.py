"""Per-line timings on the final voice timeline.
MiniMax gives chunk-level times per section; inside a chunk, split by character weight,
then snap each boundary to the nearest detected pause in the section audio."""
import json, re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from script_final import SECTIONS, spoken
D = os.path.dirname(os.path.abspath(__file__))
offs = json.load(open(f"{D}/offsets.json"))

def lead_trim(sid):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{D}/raw/{sid}.mp3", "-af",
                          "silencedetect=noise=-45dB:d=0.03", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"silence_start: (-?[\d.]+)\n.*?silence_end: ([\d.]+)", out)
    if m and float(m.group(1)) <= 0.01:
        return float(m.group(2)) - 0.03
    return 0.0

def pauses(sid):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{D}/proc/{sid}.wav", "-af",
                          "silencedetect=noise=-38dB:d=0.07", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return [(a + b) / 2 for a, b in zip(s, e)]

def weight(line):
    w = 0.0
    for ch in spoken(line):
        if ch in "，、：；": w += 0.9
        elif ch in "。？！": w += 1.4
        elif ch in "“”‘’…": w += 0.0
        elif re.match(r"[A-Za-z]", ch): w += 0.45
        else: w += 1.0
    return w

lines_out = []
for sid, lines in SECTIONS:
    sub = json.load(open(f"{D}/raw/{sid}_sub.json"))
    lt = lead_trim(sid)
    ps = pauses(sid)
    dur = offs[sid]["dur"]; base = offs[sid]["start"]
    # assign lines to chunks by consuming chunk text
    li = 0; bounds = []
    for ch in sub:
        t0 = ch["time_begin"] / 1000 - lt; t1 = ch["time_end"] / 1000 - lt
        text = ch["text"]; group = []
        acc = ""
        while li < len(lines) and len(acc) < len(text) - 1:
            acc += spoken(lines[li]); group.append(li); li += 1
        ws = [weight(lines[i]) for i in group]; tot = sum(ws) or 1
        t = t0
        for i, w in zip(group, ws):
            bounds.append([i, t, t + (t1 - t0) * w / tot]); t += (t1 - t0) * w / tot
    assert li == len(lines), (sid, li, len(lines))
    # snap internal boundaries to pauses within 0.35 s
    for k in range(1, len(bounds)):
        b = bounds[k][1]
        near = [p for p in ps if abs(p - b) < 0.35]
        if near:
            p = min(near, key=lambda p: abs(p - b)); bounds[k][1] = p; bounds[k - 1][2] = p
    bounds[0][1] = max(0.0, bounds[0][1]); bounds[-1][2] = dur
    for i, t0, t1 in bounds:
        lines_out.append({"sec": sid, "i": i, "zh": lines[i], "t0": round(base + max(0, t0), 3), "t1": round(base + t1, 3)})
json.dump(lines_out, open(f"{D}/lines.json", "w"), ensure_ascii=False, indent=1)
for l in lines_out: print(f'{l["t0"]:7.2f} {l["t1"]:7.2f} {l["sec"]:10s} {l["zh"]}')
