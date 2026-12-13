"""One Arc: original score, stereo orchestra, plucked strings and location effects."""
import ctypes as c, os
import numpy as np
from scipy import signal as s
from scipy.io.wavfile import write
R=44100
rng=np.random.default_rng(82)
n=64*R
a=np.zeros((n,2))
def layer(t,w,p=.5):
    i=int(t*R)
    w=w[:n-i]
    a[i:i+len(w)]+=w[:,None]*np.sqrt([1-p,p])
def time(d):return np.arange(int(d*R))/R
def tone(t,f,amp,dec=1,p=.5,metal=False):
    u=time(min(9,dec*6))
    v=np.zeros_like(u)
    for i,k in enumerate([1,2.02,2.78,4.13,5.43,7.1] if metal else [1,2.002,3.008,4.02,5.025,6.06]):
        v+=np.sin(6.283185*f*k*(u+.00019*(1-np.exp(-u*58))))*np.exp(-u*(1+i*.72)/dec)/(1+i*.81)
    layer(t,v*(1-np.exp(-u*640))*amp,p)
def drum(t,b=49,amp=.4,p=.5):
    u=time(2.6)
    v=sum(np.sin(2*np.pi*k*(b*u+1.37*(1-np.exp(-36*u))))*np.exp(-u*d)*g for k,d,g in [(1,4,1),(1.59,7,.49),(2.25,12,.35),(3.8,19,.14)])
    v+=s.sosfilt(s.butter(2,1400,fs=R,output='sos'),rng.normal(size=len(u)))*np.exp(-u*35)*2
    layer(t,v*amp*(1-np.exp(-1000*u)),p)
def air(t,d,lo,hi,amp,p=.5,rise=1):
    u=time(d)
    noise=s.sosfilt(s.butter(3,[lo,hi],'bandpass',fs=R,output='sos'),rng.normal(size=len(u)))
    layer(t,noise/noise.std()*amp*np.sin(u*np.pi/d)**rise,p)
for i in range(2):
    for t,d in [(0,10),(7,10),(38,9),(42,9),(48,15)]:air(t,d,96,660,.012,i)
    air(22.8,4.5,2500,9000,.009,i)
    for t in [43,45.3,46.7]:air(t,2.4,650,4800,.008,i)
for t in (8,12,16,23,31,34,38,48,54):
    air(t-1.8,2.35,170,2600,.029,.55,4)
    air(t-.5,4,90,410,.024,.35)
    drum(t,43,.52 if t in [8,38,54] else .32)
for t in (8,10,12,14,32,34,36,48,50,52):
    for j,o in enumerate([0,.75,1,1.5,1.75]):
        if j>2 and t not in (14,36,52):continue
        drum(t+o,[62,117,83,114,128][j],(.25 if j!=1 else .13)*(.65 if t==32 else 1),[.41,.71,.31,.62,.75][j])
for t,f in [(.3,146.83),(16,220),(20.18,880),(20.65,1174.66),(34,293.66),(54,146.83),(58,440)]:tone(t,f,.14 if f>400 else .23,1.85,.57,True)
# D pentatonic melody over a moving bass
def note(t,m,v=.15,p=.4,dec=1.2):tone(t,440*2**((m-69)/12),v,dec,p)
for t,m in [(1,50),(2.5,57),(3.25,62),(4,64),(5,69),(6.5,66),(7,64),(8,62),(12,57),(14,59),(16,62),(17.5,66),(18,69),(19,71),(21,69),(22.5,64),(23,66),(24.5,62),(25,64),(26,57),(27,59),(28,62),(29.5,66),(30,64),(31,62),(33,69),(34,74),(35,71),(35.5,69),(36,66),(37,64),(37.5,62),(38,69),(41,66),(43,64),(44.5,62),(46,57),(47.5,59),(48,62),(49,64),(50,66),(51.5,69),(52,71),(53.5,76),(54,74),(56.5,69),(57.5,66),(58,62),(60,50)]:
    note(t,m,.18,.35)
    note(t+.375,m,.049,.8)
# Orchestral layers via the system General MIDI instrument bank
lib=c.CDLL('libfluidsynth.so.3')
P=c.c_void_p
def fun(name,result,*types):
    f=getattr(lib,name);f.restype=result;f.argtypes=types;return f
I=c.c_int
cfg=fun('new_fluid_settings',P)()
fun('fluid_settings_setnum',I,P,c.c_char_p,c.c_double)(cfg,b'synth.sample-rate',R)
syn=fun('new_fluid_synth',P,P)(cfg)
assert fun('fluid_synth_sfload',I,P,c.c_char_p,I)(syn,os.getenv('SF2','/usr/share/sounds/sf2/TimGM6mb.sf2').encode(),1)>=0
fun('fluid_synth_set_gain',None,P,c.c_float)(syn,.65)
program=fun('fluid_synth_program_change',I,P,I,I)
for ch,pr in enumerate([49,48,60,75,107,42,46]):program(syn,ch,pr)
on=fun('fluid_synth_noteon',I,P,I,I,I)
off=fun('fluid_synth_noteoff',I,P,I,I)
render=fun('fluid_synth_write_float',I,P,I,P,I,I,P,I,I)
ev=[]
def play(t,d,ch,m,v):
    ev.extend([(int(t*R),1,ch,m,v),(int((t+d)*R),0,ch,m,0)])
D=[38,50,57,62,66,69];B=[35,47,54,62,66,71];G=[31,43,55,59,62,69];A=[33,45,52,57,64,69]
chords=[(0,D),(4,B),(8,G),(12,A),(16,D),(20,G),(23,D),(27,B),(31,G),(34,A),(38,G),(43,D),(46,B),(48,G),(50,B),(52,A),(54,D),(62,[])]
for (t,ns),(e,_) in zip(chords,chords[1:]):
    big=t in [8,12,16,38,48,50,52,54]
    v=83 if big else 54
    for j,m in enumerate(ns):
        play(t,e-t-.08,0,m,v)
        if big:play(t,e-t-.2,1,m,v-12)
        if big and j in [1,2,3]:play(t,min(e-t-.3,3),2,m,65)
    if 8<=t<16 or 31<=t<38 or 48<=t<54:
        for k in range((e-t)*4):
            play(t+k*.25,.19,5,ns[[1,2,1,3,1,2,3,2][k%8]],81 if k%4==0 else 62)
    if 16<=t<38 or 48<=t<54:
        for k in range((e-t)*2):
            play(t+k*.5,.46,4,ns[[2,3,5,4,3,2,4,5][k%8]],72)
for t,m,d in [(4,76,.8),(5,81,1.4),(6.5,78,.4),(7,76,.96),(8,74,2.6),(16,74,1.4),(17.5,78,.42),(18,81,.96),(19,83,1.3),(21,81,1.25),(26.5,69,.48),(27,71,.9),(28,74,1.2),(29.5,78,.45),(30,76,.85),(31,74,1.6),(38,81,2.65),(41,78,1.8),(43,76,1.45),(44.5,74,1.4),(46,69,1.1),(47.5,71,.4),(48,74,.85),(49,76,.9),(50,78,1.4),(51.5,81,.4),(52,83,1.42),(53.5,88,.44),(54,86,3.7)]:play(t,d,3,m,78)
buf=np.zeros_like(a,dtype='f')
pos=0
for end,b,ch,m,v in sorted(ev+[(n,0,0,0,0)]):
    if end>pos:assert render(syn,end-pos,buf.ctypes.data,pos*2,2,buf.ctypes.data,pos*2+1,2)==0
    if b:on(syn,ch,m,v)
    else:off(syn,ch,m)
    pos=end
print('orchestra peak',abs(buf).max())
a+=buf*(.16/buf.std())
for i in range(2):
    u=time(3.4)
    ir=s.sosfilt(s.butter(2,4500,fs=R,output='sos'),rng.normal(size=len(u)))*np.exp(-2*u)*(u>.038)
    a[:,i]+=s.oaconvolve(a[:,1-i],ir/np.linalg.norm(ir))[:n]*.18
a*=np.clip((64-time(64))/4,0,1)[:,None]
write('build/music.wav',R,(np.tanh(a*.99)*30300).astype('int16'))
