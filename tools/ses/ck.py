import sys,subprocess,numpy as np;from faster_whisper import WhisperModel
m=WhisperModel('/opt/tts/w',compute_type='int8',cpu_threads=4)
for k in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'par/out/{k}.mp3','-f','f32le','-ar','16000','-ac','1','-'],capture_output=True).stdout,np.float32)
    for bs in(1,5):print(k,bs,[(w.word,round(float(w.start),2),round(float(w.end),2)) for s in m.transcribe(a,language='az',beam_size=bs,word_timestamps=True)[0] for w in s.words])
    e=[round(20*np.log10(np.sqrt((a[i:i+800]**2).mean())+1e-6)) for i in range(0,len(a)-800,800)];print(e)
