import sys,subprocess,soundfile as sf,numpy as np
sys.path.insert(0,'.')
from bench import psd_db,bandwidth
for fn in sys.argv[1:]:
  dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",fn],capture_output=True,text=True).stdout)
  st=max(0,dur*0.4-15)
  subprocess.run(["ffmpeg","-v","error","-y","-ss",str(st),"-t","30","-i",fn,"-ac","2","-ar","44100","/tmp/bp50scr.wav"],check=True)
  x,sr=sf.read("/tmp/bp50scr.wav",dtype="float32");f,db=psd_db(x,sr)
  e=lambda a,b: db[(f>a)&(f<b)].mean()
  print(f"{bandwidth(f,db):6.0f}Hz  16-19k:{e(16000,19000)-db.max():6.1f}dB  19-21k:{e(19000,21000)-db.max():6.1f}dB peak{20*np.log10(np.abs(x).max()):5.1f} st={st:.0f} dur={dur:.0f} {fn}")
