import subprocess,json,re,os
from script_final import SECTIONS
os.makedirs('proc',exist_ok=True)
order=[s for s,_ in SECTIONS]
CH="silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,aresample=48000,volume=-12dB,rubberband=pitch=1.0293022,highpass=f=80,equalizer=f=250:t=q:w=1:g=-4,equalizer=f=1200:t=q:w=1:g=4,equalizer=f=3000:t=q:w=1:g=7,equalizer=f=6000:t=q:w=1:g=3,deesser=i=0.3"
offs={}; t=0.0; lst=[]
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t','0.1','gap.wav'])
for i,s in enumerate(order):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'raw/{s}.mp3','-af',CH,'-ac','1','-c:a','pcm_f32le',f'proc/{s}.wav'],check=True)
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'proc/{s}.wav'],capture_output=True,text=True).stdout)
    offs[s]={'start':round(t,3),'dur':round(d,3)}; t+=d; lst.append(f"file 'proc/{s}.wav'")
    if i<len(order)-1: lst.append("file 'gap.wav'"); t+=0.1
open('list.txt','w').write('\n'.join(lst)); json.dump(offs,open('offsets.json','w'),indent=1)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','list.txt','-c:a','pcm_s16le','voice_c.wav'],check=True)
o=subprocess.run(['ffmpeg','-i','voice_c.wav','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
I=float(json.loads(o[o.rfind('{'):])['input_i'])
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','voice_c.wav','-af',f'volume={-11-I}dB,alimiter=limit=0.93:level=false','voice_final.wav'],check=True)
print(offs, 'total',round(t,2),'I',I)
