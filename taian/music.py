import numpy as np
from scipy.io.wavfile import write
R=44100
a=np.zeros(32*R)
def add(t,m,d,v,kind=0):
 x=np.arange(int(d*R))/R
 f=440*2**((m-69)/12)
 if kind==1:y=np.sin(310*x+12*(1-np.exp(-30*x)))*np.exp(-7*x)
 elif kind==2:y=sum(np.sin(6.283185*(f+b)*x) for b in [-.65,0,.65])*.33*np.sin(np.pi*x/d)**1.4
 else:y=sum(np.sin(6.283185*f*k*x)*np.exp(-x*2.8*k/d)/k**1.45 for k in (1,2.005,3,4.01,5))
 n=int(R*t);a[n:n+len(x)]+=(y*v*np.minimum(1,x*420)*np.minimum(1,(d-x)*22))[:len(a)-n]
for j,b in enumerate([50,47,43,45,50,47,43,45,47,43,50,45,43,47,45,50]):
 t=j*2
 for k in [0,7,12,19]:add(t,b+k,3,.125,2)
 for k in range(8):add(t+k*.25,b+[12,19,24,19,26,24,19,7][k],1.4,.059 if j<14 else .025)
 if j<15:
  for k in ([0,1.5] if j<4 or j>=12 else [0,.75,1,1.5,1.75]):add(t+k,0,1,.39 if not k else .16,1)
 for k,m in enumerate([[69,74,76,78],[81,0,78,76],[74,71,69,66],[64,0,69,0],[74,76,78,81],[83,81,78,76],[74,0,71,69],[76,0,0,0]][j%8] if j<15 else [74,0,0,0]):
  if m:
   add(t+.5*k,m,2,.24);add(t+.5*k+.375,m,2,.063);add(t+.5*k,m-12,1,.105,2)
a*=np.clip((32-np.arange(len(a))/R)/1.5,0,1)
write('music.wav',R,(np.tanh(a)*30000).astype('int16'))
