
import numpy as np, json, math, cv2
from skimage.morphology import skeletonize
a=cv2.imread('tagmask_clean.png',0)>0
sk=skeletonize(a)
ys,xs=np.nonzero(sk); pts=set(zip(ys.tolist(),xs.tolist()))
N=[(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
def nb(p): return [(p[0]+dy,p[1]+dx) for dy,dx in N if (p[0]+dy,p[1]+dx) in pts]
deg={p:len(nb(p)) for p in pts}
key={p for p in pts if deg[p]!=2}
visited=set(); paths=[]
def walk(a,b):
    path=[a,b]; prev,cur=a,b
    while cur not in key:
        nxt=[q for q in nb(cur) if q!=prev and q not in path[-3:]]
        if not nxt: break
        prev,cur=cur,nxt[0]; path.append(cur)
    return path
for k in key:
    for q in nb(k):
        e=frozenset((k,q))
        if e in visited: continue
        p=walk(k,q)
        for i in range(len(p)-1): visited.add(frozenset((p[i],p[i+1])))
        paths.append(p)
# loops with no key nodes
rest=[p for p in pts if not any(frozenset((p,q)) in visited for q in nb(p))]
seen=set()
for p in rest:
    if p in seen: continue
    loop=[p]; prev=None; cur=p
    while True:
        nxt=[q for q in nb(cur) if q!=prev and q not in loop]
        if not nxt: break
        prev,cur=cur,nxt[0]; loop.append(cur)
    seen.update(loop); loop.append(p); paths.append(loop)
paths=[p for p in paths if len(p)>=10]
# merge chains through degree-2-like junctions: greedily join paths whose ends meet with small angle change
def ends(p): return p[0],p[-1]
def dirv(p,end):
    q = p[:8] if end==0 else p[-8:][::-1]
    dy=q[0][0]-q[-1][0]; dx=q[0][1]-q[-1][1]; n=math.hypot(dx,dy) or 1; return (dy/n,dx/n)
changed=True
while changed:
    changed=False
    for i in range(len(paths)):
        for j in range(len(paths)):
            if i==j: continue
            A,B=paths[i],paths[j]
            for ea in (0,1):
                for eb in (0,1):
                    pa=A[0] if ea==0 else A[-1]; pb=B[0] if eb==0 else B[-1]
                    if abs(pa[0]-pb[0])<=2 and abs(pa[1]-pb[1])<=2:
                        va=dirv(A,ea); vb=dirv(B,eb)
                        # continuing straight means outward directions opposite
                        if va[0]*vb[0]+va[1]*vb[1] < -0.6:
                            A2=A if ea==1 else A[::-1]; B2=B if eb==0 else B[::-1]
                            paths[i]=A2+B2[1:]; paths.pop(j); changed=True; break
                if changed: break
            if changed: break
        if changed: break
def rdp(p,eps):
    if len(p)<3: return p
    a,b=np.array(p[0],float),np.array(p[-1],float); ab=b-a; L=np.hypot(*ab)
    pts_=np.array(p,float)
    if L==0: dists=np.hypot(*(pts_-a).T)
    else: dists=np.abs(ab[0]*(pts_-a)[:,1]-ab[1]*(pts_-a)[:,0])/L
    i=int(dists.argmax())
    if dists[i]>eps: return rdp(p[:i+1],eps)[:-1]+rdp(p[i:],eps)
    return [p[0],p[-1]]
out=[]
for p in paths:
    s=rdp(p,1.2)
    # orient: start from left-most / upper end
    if (s[-1][1],s[-1][0]) < (s[0][1]-30,s[0][0]): s=s[::-1]
    out.append([(x,y) for y,x in s])

dist=np.load('dist.npy')
res=[]
for s in out:
    w=max(dist[int(y),int(x)] for x,y in s)
    L=sum(math.dist(s[i],s[i+1]) for i in range(len(s)-1))
    xs=[x for x,_ in s]; ys=[y for _,y in s]
    vert=(max(ys)-min(ys))>2.5*(max(xs)-min(xs)+1) and min(ys)>150
    res.append({'p':s,'w':round(2*w+14),'L':L,'x':min(xs),'drip':vert and L>40})
res.sort(key=lambda r:(r['drip'],r['x']))
json.dump(res,open('tagstrokes.json','w'))
print(len(res),'strokes',sum(r['drip'] for r in res),'drips', round(sum(r['L'] for r in res)))
pv=cv2.imread('/mnt/user-data/uploads/1c1e144c-image.jpg')//3
import colorsys
for i,r in enumerate(res):
    c=tuple(int(v*255) for v in colorsys.hsv_to_rgb(i/len(res),.9,1))
    pts=np.array(r['p'],np.int32)
    cv2.polylines(pv,[pts],False,c,3)
cv2.imwrite('tagskel.jpg',pv[0:480,250:1450])
