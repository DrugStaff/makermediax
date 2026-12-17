import json, math, random
d=json.load(open('paths.json')); W,H=d['w'],d['h']
random.seed(7)
def plen(s): return sum(math.dist(s[i],s[i+1]) for i in range(len(s)-1))
paths=[s for s in d['paths'] if plen(s)>=38]
def P(s): return 'M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in s)
def jit(s,a): return [(x+random.uniform(-a,a),y+random.uniform(-a,a)) for x,y in s]
ink=[];mist=[];sp=[]
for i,s in enumerate(paths):
    ink.append(f'<g data-i="{i}"><path class="a" d="{P(s)}"/><path class="b" d="{P(jit(s,3))}"/><path class="c" d="{P(jit(s,4))}"/></g>')
    mist.append(f'<path d="{P(s)}"/>')
    dots=[]
    L=plen(s); acc=0
    for j in range(len(s)-1):
        (x1,y1),(x2,y2)=s[j],s[j+1]; seg=math.dist(s[j],s[j+1]) or 1
        nx,ny=-(y2-y1)/seg,(x2-x1)/seg
        k=0
        while k<seg:
            if random.random()<.55:
                t=k/seg; x=x1+(x2-x1)*t; y=y1+(y2-y1)*t
                for _ in range(2):
                    o=random.choice([-1,1])*random.uniform(18,48)
                    dots.append(f'<circle cx="{x+nx*o+random.uniform(-5,5):.0f}" cy="{y+ny*o+random.uniform(-5,5):.0f}" r="{random.uniform(1.2,3.6):.1f}"/>')
            k+=16
    sp.append(f'<g data-i="{i}">{"".join(dots)}</g>')
cands=sorted(paths,key=lambda s:-plen(s))[:16]
drips=[]
for s in random.sample(cands,7):
    x,y=max(s,key=lambda p:p[1]); L=random.randint(40,130); dx=random.choice([-2,0,2])
    drips.append(f'<path class="drip" d="M{x},{y} Q{x+dx/2},{y+L*.6} {x+dx},{y+L}"/><circle class="drop" cx="{x+dx}" cy="{y+L}" r="7"/>')
pad=150
svg=f'''<svg class="tagsvg" viewBox="{-pad} {-pad} {W+2*pad} {H+2*pad+140}" aria-hidden="true">
  <g class="mist">{''.join(mist)}</g>
  <g class="spray">{''.join(sp)}</g>
  <g class="ink">{''.join(ink)}</g>
  <g class="drips">{''.join(drips)}</g>
  <circle class="nozzle" r="40" cx="-999" cy="-999"/>
</svg>'''
open('tag.svg.html','w').write(svg)
print(len(paths),'strokes', sum(x.count('<circle') for x in sp),'dots', len(svg)//1024,'KB')
