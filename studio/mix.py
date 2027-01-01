import sys,numpy as np,wave,json,re,subprocess
v=sys.argv[1];d=json.load(open(v+'.json'))['dur'];sr=48000;n=int(d*sr);t=np.arange(n)/sr
ends=[float(a) for a in re.findall(r'\},(\d+\.?\d*)\]',open(v+'.js').read()) if float(a)<98]
rng=np.random.default_rng(4);b=sum(a*np.sin(2*np.pi*f*t+p)*(1+.35*np.sin(2*np.pi*r*t+p)) for f,a,r,p in[(55,.5,.07,0),(82.4,.34,.11,1),(110,.2,.05,2),(130.8,.12,.09,3),(164.8,.07,.13,4)])*.05
k=np.ones(300)/300;b+=np.convolve(rng.normal(0,1,n),k,'same')*.06
for e in ends:
    i=int((e-.03)*sr);m=int(.35*sr);q=np.arange(m)/sr
    h=np.sin(2*np.pi*(70*q-60*q*q))*np.exp(-q*13)*.16+np.convolve(rng.normal(0,1,m),np.ones(6)/6,'same')*np.exp(-q*40)*.07
    if i+m<n:b[i:i+m]+=h
f=np.minimum(1,np.minimum(t/.3,(d-t)/1.2));b*=f
w=wave.open(f'out/{v}_bed.wav','wb');w.setparams((1,2,sr,n,'NONE',''));w.writeframes((np.clip(b,-1,1)*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/{v}_silent.mp4','-i',f'audio/{v}.wav','-i',f'out/{v}_bed.wav','-filter_complex','[1:a]aresample=48000,highpass=f=60,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,apad[a];[a][2:a]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-14.5:TP=-1.5:LRA=8,aresample=48000[o]','-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(d),'-movflags','+faststart',f'out/{sys.argv[2]}'],check=True)
