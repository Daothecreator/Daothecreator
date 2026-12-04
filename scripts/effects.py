"""Deterministic vector motion studies for the 32 historical marks."""
import math, random
TAU=math.tau
PROFILES=[
 ('quintessence','refraction'),('black sulfur','carbonization'),('salt','halite'),('sulfur','oxidation'),
 ('alembic','distillation'),('gold / sun','solar'),('earth','geodesy'),('spirit','spirit'),
 ('iron / mars','ferromagnetism'),('mercury','coalescence'),('sublimation','sublimation'),('arsenic','arsenic'),
 ('fire','combustion'),('water','capillary'),('silver / moon','lunar'),('aqua vitae','evaporation'),
 ('bath of vapours','steam'),('copper / venus','copper'),('air','advection'),('nitre','nitre'),
 ('bismuth ore','terraces'),('tin / jupiter','tin'),('lodestone','dipole'),('lead / saturn','lead'),
 ('vitriol','vitriol'),('caput mortuum','ash'),('earth','sediment'),('sal ammoniac','dendrites'),
 ('cinnabar','cinnabar'),('caduceus','counterflow'),('amalgam','amalgamation'),('quick lime','slaking')]

def anim(attr,values,dur,delay=0,extra=''):
 return f'<animate attributeName="{attr}" values="{values}" dur="{dur:.3f}s" begin="{-delay:.3f}s" repeatCount="indefinite" {extra}/>'
def path(points):
 return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in points)
def line(d,width=.8,opacity=1):
 return f'<path d="{d}" fill="none" stroke="#dcecf7" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round"/>'
def bead(d,r,dur,delay,opacity=.9):
 return f'<circle r="{r}" fill="url(#bead)" opacity="0"><animateMotion path="{d}" dur="{dur}s" begin="{-delay}s" repeatCount="indefinite" calcMode="paced"/>'+anim('opacity',f'0;{opacity};{opacity};0',dur,delay, 'keyTimes="0;.16;.72;1"')+'</circle>'
def grow(d,length,dur,delay,width=.7):
 return f'<path d="{d}" fill="none" stroke="url(#silver)" stroke-width="{width}" stroke-dasharray="{length}" stroke-dashoffset="{length}" stroke-linecap="round">'+anim('stroke-dashoffset',f'{length};0;0;{length}',dur,delay,'keyTimes="0;.45;.75;1"')+anim('opacity','0;.9;.75;0',dur,delay)+'</path>'
def curves(count,kind,seed):
 out=[];rng=random.Random(seed)
 for i in range(count):
  phase=i*TAU/count;dur=7.8+i*.37;frames=[]
  for k in range(9):
   t=k/8*TAU
   pts=[]
   for j in range(45):
    v=j/44
    if kind in ('spirit','steam','advection','combustion'):
     x=110+(i-(count-1)/2)*4.5+(12+v*17)*math.sin(v*6+phase+t)*(math.sin(math.pi*v)**.6)
     y=186-v*142
     if kind=='advection':x,y=45+v*140,110+(i-(count-1)/2)*5+17*math.sin(v*5+phase+t)
     if kind=='combustion':x=110+(x-110)*(1-v*.6);y=178-v*(112+10*math.sin(t+phase))
    elif kind=='counterflow':
     x=110+29*math.sin(v*math.pi*3+t+(i%2)*math.pi);y=38+v*146
    else:
     angle=v*TAU;rad=48+i*5+4*math.sin(angle*3+t+phase)
     x=110+rad*math.cos(angle);y=110+rad*(.35+.08*i)*math.sin(angle)
    pts.append((x,y))
   frames.append(path(pts))
  out.append(f'<path d="{frames[0]}" fill="none" stroke="url(#silver)" stroke-width="{.45+i%3*.18}" opacity="{.32+i%3*.15}">'+anim('d',';'.join(frames),dur,phase)+'</path>')
 return ''.join(out)
def effects(index):
 name,kind=PROFILES[index];rng=random.Random(9271+index*193);out=[]
 if kind in ('halite','arsenic','nitre','vitriol','dendrites','terraces'):
  if kind=='terraces':
   for c in range(3):
    cx,cy=80+c*28,85+c*23
    for k in range(6):
     a=6+k*5;pts=[(cx,cy-a),(cx+a,cy-a*.4),(cx+a,cy+a*.5),(cx,cy+a),(cx-a,cy+a*.5),(cx-a,cy-a*.4),(cx,cy-a)]
     out.append(grow(path(pts),a*7,13.7,c*3+k*.55,.65))
  elif kind=='dendrites':
   for i in range(7):
    ang=TAU*i/7;cx,cy=110,155
    pts=[(cx,cy),(cx+math.cos(ang)*35,cy-30),(cx+math.cos(ang)*60,cy-65)]
    out.append(grow(path(pts),110,11.9,i*.8))
    for j in range(1,5):
     v=j/5;x=cx+math.cos(ang)*52*v;y=cy-60*v
     out.append(grow(path([(x-12,y+5),(x,y),(x+13,y-13)]),40,11.9,i*.8+v*2,.45))
  else:
   for i in range(19):
    a=rng.random()*TAU;r=math.sqrt(rng.random())*66;x=110+math.cos(a)*r;y=110+math.sin(a)*r
    size=rng.uniform(4,12);dur=10.9+index*.13;delay=rng.random()*dur
    if kind=='halite':pts=[(x-size,y-size),(x+size,y-size),(x+size,y+size),(x-size,y+size),(x-size,y-size)]
    elif kind=='nitre':pts=[(x,y-size*1.6),(x+size*.45,y),(x,y+size*1.6),(x-size*.45,y),(x,y-size*1.6)]
    elif kind=='vitriol':pts=[(x-size,y+size),(x-size*.4,y-size),(x+size,y-size*.5),(x+size*.5,y+size*.8),(x-size,y+size)]
    else:pts=[(x-size*.3,y+size*1.8),(x,y-size*1.8),(x+size*.3,y+size*1.8),(x-size*.3,y+size*1.8)]
    out.append(grow(path(pts),size*10,dur,delay,.55))
    out.append(bead(path([pts[0],pts[1],pts[2]]),.85,dur,delay+.5,.7))
 elif kind in ('coalescence','amalgamation','tin','cinnabar'):
  count=13 if kind=='amalgamation' else 9
  for i in range(count):
   a=i*TAU/count+.4;rad=78
   x,y=110+math.cos(a)*rad,110+math.sin(a)*rad
   endx,endy=110+math.cos(a+.6)*14,110+math.sin(a+.6)*14
   d=f'M{x:.1f} {y:.1f} C{110+math.cos(a+1)*45:.1f} {110+math.sin(a+1)*45:.1f} {endx:.1f} {endy:.1f} 110 110'
   out.append(bead(d,rng.uniform(2.0,4.4),6.3+i*.31,i*.7))
  for i in range(3):
   d=f'M {82+i*14} 144 C 58 102 106 66 140 100 S 124 154 {82+i*14} 144'
   out.append(grow(d,220,8.3+i*1.1,i*1.9,1.1 if kind=='tin' else .7))
  if kind=='cinnabar':
   out.append(grow('M72 141 L91 70 L151 87 L142 142 Z',240,15.1,0,.8))
 elif kind in ('capillary','lunar','solar','refraction','geodesy'):
  if kind=='capillary':
   for i in range(5):
    out.append('<ellipse cx="110" cy="117" rx="1" ry=".4" fill="none" stroke="url(#silver)" stroke-width=".8">'+anim('rx','2;84',7.3,i*1.46)+anim('ry','1;39',7.3,i*1.46)+anim('opacity','0;.7;.45;0',7.3,i*1.46,'keyTimes="0;.15;.45;1"')+'</ellipse>')
  else:
   out.append(curves(5 if kind=='refraction' else 4,kind,index))
   for i in range(4):
    a=i*math.pi/2;x,y=110+66*math.cos(a),110+43*math.sin(a)
    d=f'M{x} {y} A66 43 0 1 1 {x-.01} {y}'
    out.append(bead(d,1.3 if kind=='solar' else .8,13.3+i*.7,i*2.6,.65))
 elif kind in ('spirit','steam','advection','combustion','counterflow'):
  out.append(curves(2 if kind=='counterflow' else 7,kind,index))
  for i in range(12):
   x=70+rng.random()*80;d=f'M{x:.2f} 180 C{x+20:.2f} 130 {x-25:.2f} 90 {x+8:.2f} 35'
   out.append(bead(d,rng.uniform(.3,.9),4.7+i*.23,i*.43,.6))
 elif kind in ('ferromagnetism','dipole'):
  for i in range(9):
   side=-1 if i<5 else 1;r=12+(i%5)*13
   d=f'M92 107 C{92-r*1.8} {107-side*r*1.8} {129+r*1.8} {107-side*r*1.8} 129 107'
   out.append(f'<path d="{d}" fill="none" stroke="url(#silver)" stroke-width=".65" stroke-dasharray="2 11" opacity=".7">'+anim('stroke-dashoffset','0;-52',8.1+i*.4,i*.3)+'</path>')
   out.append(bead(d,.9,9.1+i*.4,i*.7,.8))
 elif kind in ('distillation','evaporation','sublimation'):
  for i in range(19):
   x=65+rng.random()*90;y=152+rng.random()*15;dur=5.7+rng.random()*3
   if kind=='distillation':d=f'M{x:.1f} 167 Q 151 106 110 60 Q 65 88 84 126 Q 91 151 110 167'
   elif kind=='evaporation':d=f'M{x:.1f} {y:.1f} C{x+13:.1f} 122 {x-11:.1f} 92 {x+20:.1f} 38'
   else:d=f'M{x:.1f} {y:.1f} Q{x-8:.1f} 104 {x+6:.1f} 35'
   out.append(bead(d,1.7 if kind=='distillation' else .55,dur,rng.random()*dur,.85))
  if kind=='distillation':out.append(grow('M78 158 Q51 81 106 52 Q162 76 140 146',220,14.9,0,.45))
 elif kind in ('lead','ash','sediment','slaking'):
  for i in range(26):
   x=58+rng.random()*104;y=48+rng.random()*18;dur=5.9+rng.random()*4
   x2=x+rng.uniform(-17,17);h=rng.uniform(2,5)
   if kind=='slaking':d=f'M110 110 Q{x:.1f} 56 {x2:.1f} 177'
   else:d=f'M{x:.1f} {y:.1f} Q{x2:.1f} 117 {x2+7:.1f} 178'
   out.append(f'<path d="M-1 -{h:.2f} L1.4 0 L-.5 {h:.2f} Z" fill="url(#silver)"><animateMotion path="{d}" dur="{dur:.2f}s" begin="{-i*.43:.2f}s" rotate="auto" repeatCount="indefinite"/>'+anim('opacity','0;.8;.8;0',dur,i*.43)+'</path>')
  if kind in ('lead','sediment'):
   for i in range(4):out.append(grow(f'M65 {166+i*4} Q110 {158+i*4} 159 {168+i*4}',100,14.3,i*2.1,.5))
 elif kind in ('carbonization','oxidation','copper'):
  for i in range(13):
   a=i*TAU/13;rr=51+i%3*12;x,y=110+math.cos(a)*rr,110+math.sin(a)*rr
   d=f'M{x:.2f} {y:.2f} C{90+math.sin(a)*26:.2f} {95+math.cos(a)*31:.2f} {125+math.sin(a)*21:.2f} {130+math.cos(a)*33:.2f} {110+math.cos(a+1)*54:.2f} {110+math.sin(a+1)*54:.2f}'
   out.append(grow(d,170,9.7+i*.23,i*.8,.45 if kind=='carbonization' else .7))
   out.append(bead(d,.75 if kind=='copper' else .45,9.7+i*.23,i*.8,.8))
 else:raise ValueError(kind)
 return ''.join(out)
