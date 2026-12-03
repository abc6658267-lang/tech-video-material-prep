import json, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from script_final import SECTIONS, spoken

KEY = open('/home/claude/.secrets/minimax_key').read().strip()
OUT = os.path.join(os.path.dirname(__file__), 'raw')
os.makedirs(OUT, exist_ok=True)

def call(text):
    body = {
        "model": "speech-2.8-turbo", "text": text, "stream": False,
        "voice_setting": {"voice_id": "LinVoice20261019B", "speed": 1.05, "vol": 2.0, "pitch": 0},
        "audio_setting": {"sample_rate": 32000, "bitrate": 128000, "format": "mp3", "channel": 1},
        "subtitle_enable": True,
    }
    for attempt in range(8):
        req = urllib.request.Request("https://api.minimaxi.com/v1/t2a_v2", data=json.dumps(body).encode(),
            headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req, timeout=180))
        code = r.get("base_resp", {}).get("status_code")
        if code == 0:
            return r
        print("status", code, r.get("base_resp"), flush=True)
        time.sleep(30)
    raise SystemExit("tts failed")

only = sys.argv[1:]
for sid, lines in SECTIONS:
    if only and sid not in only:
        continue
    text = "".join(spoken(l) for l in lines)
    r = call(text)
    open(f"{OUT}/{sid}.mp3", "wb").write(bytes.fromhex(r["data"]["audio"]))
    sub = r["data"].get("subtitle_file")
    if sub:
        try:
            js = json.load(urllib.request.urlopen(sub, timeout=60))
            json.dump(js, open(f"{OUT}/{sid}_sub.json", "w"), ensure_ascii=False)
        except Exception as e:
            print("subtitle fetch failed", sid, e)
    print(sid, r.get("extra_info", {}).get("audio_length"), flush=True)
