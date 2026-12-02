import subprocess,numpy as np,librosa,json,soundfile as sf
S=[l.strip() for l in open('sent.txt') if l.strip()]
sr=16000;bounds=[];pcs=[];t=0
for i,s in enumerate(S):
    f=f'ref/{i}.wav'
    subprocess.run(['espeak-ng','-v','fr','-s','165','-w',f,s.replace('«','').replace('»','')],check=True)
    y,_=librosa.load(f,sr=sr); y,_=librosa.effects.trim(y,top_db=35)
    pad=np.zeros(int(0.35*sr))
    bounds.append((t,t+len(y)/sr)); pcs+= [y,pad]; t+= (len(y)+len(pad))/sr
ref=np.concatenate(pcs)
vo,_=librosa.load('vo.wav',sr=sr)
hop=int(0.04*sr)
def feat(y):
    m=librosa.feature.mfcc(y=y,sr=sr,n_mfcc=20,hop_length=hop,n_fft=1024)[1:]
    m=(m-m.mean(1,keepdims=True))/(m.std(1,keepdims=True)+1e-6)
    return m.astype(np.float32)
A,B=feat(ref),feat(vo)
print(A.shape,B.shape)
D,wp=librosa.sequence.dtw(X=A,Y=B,metric='cosine',band_rad=0.25)
wp=wp[::-1]
ra=wp[:,0]*0.04; vb=wp[:,1]*0.04
def m(x): return float(np.interp(x,ra,vb))
out=[dict(i=i,t=S[i],s=round(m(a),2),e=round(m(b),2)) for i,(a,b) in enumerate(bounds)]
json.dump(out,open('align_dtw.json','w'),ensure_ascii=False,indent=0)
