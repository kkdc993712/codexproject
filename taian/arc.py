import skia as s,sys,random,numpy as np
from math import *
from scipy.io.wavfile import write
W,H=900,1600
S=s.Surface(W,H)
c=S.getCanvas()
ink='102e40';red='ec4924';gold='ffc15b';paper='fff1cf';blue='236378';mint='62aba4'
def paint(col,w=0):
 p=s.Paint(Color=int('ff'+col,16),AntiAlias=True)
 if w:p.setStyle(s.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(s.Paint.kRound_Cap)
 return p
def circle(x,y,r,col,w=0):c.drawCircle(x,y,r,paint(col,w))
def box(x,y,a,b,col):c.drawRect(s.Rect.MakeXYWH(x,y,a,b),paint(col))
def line(x,y,a,b,col,w):c.drawLine(x,y,a,b,paint(col,w))
def poly(points,col,w=0):c.drawPath(s.Path.Polygon(points,not w),paint(col,w))
def arc(x,y,r,a,d,col,w):c.drawArc(s.Rect.MakeLTRB(x-r,y-r,x+r,y+r),a,d,False,paint(col,w))
face=s.Typeface.MakeFromFile('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',2)
def txt(st,y,z,col,gap=6,x=450):
 f=s.Font(face,z)
 for i,l in enumerate(st):c.drawString(l,x+(i-(len(st)-1)/2)*(z+gap)-z/2,y,f,paint(col))
def ease(u):
 u=max(0,min(1,u));return u*u*(3-2*u)
def mountain(y,col,j):
 a=[(x,y+82*sin(x/183+j)+45*sin(x/80+j)+17*sin(x/24)+9*cos(x*.33+j)) for x in range(-200,1150,5)]
 poly(a+[(1150,H),(-200,H)],col)
 for x,b in a[::3]:line(x,b,x-22,b+65,col,4)
def hall(x,y,k):
 c.save();c.translate(x,y);c.scale(k,k)
 box(-262,-160,524,160,'972f20')
 for i in range(-240,241,60):
  box(i-10,-154,20,154,red);box(i-10,-148,4,144,gold)
  for j in range(3):box(i-18,-158+j*11,36-j*6,7,mint)
 for j in range(2):
  c.save();c.translate(0,-165-j*87);c.scale(1-j*.18,1)
  a=[(i,-58*(i/345)**4) for i in range(-345,346,5)]
  poly(a+[(209,-106),(-209,-106)],ink)
  for i in range(-340,341,10):line(i,-58*(i/345)**4,i*.61,-102,blue,3)
  poly(a,gold,7);line(-225,-106,225,-106,gold,9)
  for i in [-1,1]:
   circle(i*221,-116,10,gold);line(i*309,-29,i*309,19,ink,3);circle(i*309,21,10,gold)
  c.restore()
 box(-291,0,582,13,paper);box(-315,13,630,14,ink)
 c.restore()
def birds(t,col):
 for j in range(7):
  x=(120*t+j*57)%1250-180;y=513+abs(j-3)*24+30*sin(t+j)
  for a in [-1,1]:poly([(x,y),(x+a*12,y-4+10*sin(t*7+j)),(x+a*25,y-11+15*sin(t*7+j)),(x,y+5)],col)
titles=['泰安的弧度','日观峰','十八盘','岱庙','肥城桃花','泰安煎饼','东平湖','泰安']
lines=['一笔画过山与城','云海托起第一缕光','一肩挑起千级石阶','风在飞檐下摇铃','春风一过，十里花开','鏊子一转，满街焦香','一网撒进落日里','登泰山，保平安']
def frame(n):
 t=n/24;i=int(t//4);u=t%4;r=random.Random(25);night=i in (0,6,7)
 bg=ink if night else paper
 c.clear(int('ff'+bg,16))
 if night:
  for j in range(140):circle(r.random()*900,r.random()*1100,1.6+sin(j+t*3),paper)
 if i in (0,1,2,3,7):
  y=890-170*ease(u/3)
  circle(450,y,280,red if i!=2 else gold)
  for j,col in enumerate([mint,blue,'17485b',ink]):mountain(934+j*142,col,3*j+.16*t)
  for j in range(14):
   x=(j*273+t*40)%1300-220;b=690+(j*107)%510
   line(x,b,x+126,b,paper,4);line(x+47,b-10,x+177,b-10,paper,2)
  if i in (0,1,7):
   birds(t,paper if night else ink)
   if i==0:hall(470,1030,.46)
   if i==1:
    for j in range(7):
     x=155+j*92+32*sin(j);b=960+80*sin(j)
     poly([(x-124,1280),(x-40,b+30),(x+42,b),(x+83,1300)],blue)
     for k in range(6):line(x-35+k*11,b+39-k*4,x-59+k*11,b+166+k*12,mint,2)
    hall(614,897,.27)
   if i==7:
    for j in range(27):
     x=j*36;b=1120+r.randrange(245)
     box(x,b,34,500,ink)
     for k in range(10):
      if r.random()<.6:box(x+8,b+15+k*22,16,7,gold)
    hall(450,1250,.74)
  if i==3:
   c.save();c.translate(450,1130);c.scale(1+.045*u,1+.045*u);hall(0,0,1.14);c.restore()
   for j in range(14):box(286-j*14,1166+j*29,328+j*28,8,gold)
  if i==2:
   for j in range(-3,14):
    x=450-j*83+83*(u*2%1);b=1190+j*44-44*(u*2%1)
    box(x-42,b,951,500,ink);box(x-42,b,83,5,paper)
   a=sin(pi*2*u);b=810+11*cos(4*pi*u)
   for d in [-1,1]:
    x=450+d*a*72
    poly([(450,b+157),(482+d*a*45,b+247-24*d*a),(x,1186-39*d*a)],ink,37)
    line(x,1184-39*d*a,x+33,1184-39*d*a,gold,11)
   circle(491,b-54,48,ink);circle(517,b-46,5,paper);poly([(412,b-60),(493,b-159),(568,b-70)],gold)
   poly([(458,b-24),(509,b+5),(486,b+184),(377,b+166)],red)
   poly([(478,b+29),(518,b+87),(580,b+11)],ink,26)
   for d in [-1,1]:
    x=450+d*301;b1=b+60+12*a*d;w=x+24*a
    for k in [-1,1]:line(x,b1,w+k*72,b1+124,ink,4)
    poly([(w-80,b1+124),(w+80,b1+124),(w+60,b1+226),(w-60,b1+226)],gold)
    for k in range(5):line(w-64,b1+141+16*k,w+64,b1+141+16*k,red,3)
   poly([(450+x,b+60*(x/301)**2+12*a*x/301) for x in range(-301,302,7)],ink,16)
 elif i==4:
  circle(450,814,338,'ffb293')
  mountain(1240,mint,t*.1);mountain(1370,ink,1+t*.1)
  for j in range(10):
   x=r.randint(75,900);y=r.randint(510,1190)
   poly([(-50,1390),(x*.64,y+200),(x,y)],ink,13)
   for k in range(8):
    X=x+r.randint(-109,85);Y=y+r.randint(-107,70)
    line(x,y,X,Y,ink,4)
    col=r.choice([red,'ff7769',paper])
    for l in range(5):circle(X+18*cos(l*2*pi/5+t*.23),Y+18*sin(l*2*pi/5+t*.23),17,col)
    circle(X,Y,9,gold)
  for j in range(55):circle(r.random()*900+55*sin(t+j),(r.random()*1200+t*132)%1200+408,7,red)
 elif i==5:
  circle(450,865,406,ink);circle(450,865,374,blue,4)
  circle(450,865,345,gold)
  for j in range(330):
   f=r.random()*tau;rr=332*sqrt(r.random())
   circle(450+rr*cos(f),865+rr*sin(f),r.uniform(1,7),r.choice(['d88833',paper,'e69d48']))
  for j in range(8):arc(450,865,45+j*38,j*45+t*95,235,'df8e33',3)
  c.save();c.translate(450,865);c.rotate(115*u-140)
  line(-55,100,650,600,ink,39);line(-55,100,650,600,'a45529',28);line(-21,-22,-21,322,ink,38);line(-19,-22,-19,322,'be6634',25);c.restore()
 elif i==6:
  circle(450,916+u*30,311,red);mountain(1031,blue,.07*t)
  box(0,1090,900,510,'155369')
  for j in range(176):
   x=r.random()*900;y=r.uniform(1091,1600)
   line(x,y,x+44+29*sin(j+t*3),y,gold if abs(x-420)<r.random()*250 else mint,3)
  x=116+34*u
  poly([(x-171,1140),(x+220,1140),(x+147,1195),(x-102,1195)],ink)
  circle(x,969,27,ink);poly([(x-60,965),(x,914),(x+61,965)],gold)
  poly([(x,976),(x-49,1144),(x+43,1144)],ink);line(x,1024,x+72,987,ink,19)
  for j in range(23):
   f=pi+j*pi/22;R=251*ease(u/2)
   X=x+106+R+R*cos(f);Y=994+R*sin(f)+225*ease((u-2)/1.6)
   line(x+69,990,X,Y,paper,2);circle(X,Y,5,gold)
  birds(t,paper)
 # The same travelling point follows a different arc in each scene
 if i in [0,1,7]:X,Y,R,A,D=450,y,296,180,360
 if i==2:X,Y,R,A,D=450,b+780,780,247.3,45.4
 if i==3:X,Y,R,A,D=450,1130-(1+.045*u)*165-1270,1270,108,-36
 if i==4:X,Y,R,A,D=450,814,352,158,219
 if i==5:X,Y,R,A,D=450,865,354,-90,360
 if i==6:X,Y,R,A,D=x+106+R,994+225*ease((u-2)/1.6),R,180,180
 h=ease((u-.22)/3.18)
 shade=paper if night or i in [2,3] else red
 arc(X,Y,R,A,D*h,shade,5)
 f=radians(A+D*h);xx=X+R*cos(f);yy=Y+R*sin(f)
 circle(xx,yy,15,shade);circle(xx,yy,8,gold)
 for j in range(6):
  angle=t*4+j*pi/3
  line(xx+20*cos(angle),yy+20*sin(angle),xx+32*cos(angle),yy+32*sin(angle),shade,3)
 col=paper if night else ink
 txt(titles[i],292,111 if i!=7 else 155,col,12)
 txt(lines[i],390,38,col,8)
 line(373,128,527,128,gold if night else red,3);circle(450,128,10,gold if night else red)
 # circular iris
 q=ease((abs(u-2)-1.68)/.32)
 if q:
  arc(450,840,1030*(1-q)+540,0,360,ink,1080)
  circle(450,840,1030*(1-q)+10,red,20)
 return S.makeImageSnapshot().tobytes()
if __name__=='__main__':
 for n in range(768):sys.stdout.buffer.write(frame(n))
