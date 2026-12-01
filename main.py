import json,os,random,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+(i//4)%2 for i in range(32)]
ST=[[-1]*4 for _ in range(32)]
JM=[[-1]*4 for _ in range(32)]
MD=[[-1]*4 for _ in range(32)]
for i in range(32):
 r,c=R[i],C[i]
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r2,c2=r+dr,c+df
  if 0<=r2<8 and 0<=c2<8:
   ST[i][d]=r2*4+c2//2
   r3,c3=r+2*dr,c+2*df
   if 0<=r3<8 and 0<=c3<8:JM[i][d]=r3*4+c3//2;MD[i][d]=r2*4+c2//2
MP=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
KP=tuple(3*(min(C[i],7-C[i])+min(R[i],7-R[i]))-6 for i in range(32))
_r=random.Random(9)
Z=tuple(tuple(_r.getrandbits(64) for _ in range(32)) for _ in range(5))
ZS=_r.getrandbits(64)
T={}
N=0
B=18000
LIM=20000
KL=[0]*256
class A(Exception):pass
PT=(tuple(-KP[31-i] for i in range(32)),tuple(-MP[31-i] for i in range(32)),0,MP,KP)
VT=(-130,-100,0,100,130)
def ev(b):
 v=0;n=0;m=0
 for i,p in enumerate(b):
  if p:
   w=VT[p+2];v+=w+PT[p+2][i];m+=w;n+=1
 return v+m*(24-n)//96
DT=((0,1,2,3),(2,3),(),(0,1),(0,1,2,3))
def jumps(b,i,p,path,caps,out):
 s=1 if p>0 else -1
 any=False
 for d in DT[p+2]:
  m=MD[i][d];l=JM[i][d]
  if m>=0 and l>=0 and b[m]*s<0 and not b[l]:
   any=True;t=b[m];b[m]=0
   if abs(p)==1 and (l<4 or l>27):out.append((path+(l,),caps+(m,)))
   else:jumps(b,l,p,path+(l,),caps+(m,),out)
   b[m]=t
 if not any and caps:out.append((path,caps))
def gen(b,s):
 out=[];qm=[]
 for i,p in enumerate(b):
  if p*s>0:
   b[i]=0
   for d in DT[p+2]:
    m=MD[i][d];l=JM[i][d]
    if m>=0 and l>=0 and b[m]*s<0 and not b[l]:
     t=b[m];b[m]=0
     if abs(p)==1 and (l<4 or l>27):out.append(((i,l),(m,)))
     else:jumps(b,l,p,(i,l),(m,),out)
     b[m]=t
   if not out:
    for d in DT[p+2]:
     t=ST[i][d]
     if t>=0 and not b[t]:qm.append(((i,t),()))
   b[i]=p
 return out or qm
def appl(b,m,s,h):
 nb=b[:];f=m[0][0];t=m[0][-1];p=nb[f];nb[f]=0
 h^=ZS^Z[p+2][f]
 for c in m[1]:
  h^=Z[nb[c]+2][c];nb[c]=0
 q=p*2 if abs(p)==1 and (t<4 or t>27) else p
 nb[t]=q;h^=Z[q+2][t]
 return nb,h
def srch(b,s,d,a,be,ply,q,h):
 global N
 N+=1
 if N>=LIM:raise A
 if q>=40:return 0
 ms=gen(b,s)
 if not ms:return -100000+ply
 if d<=0 and not ms[0][1]:return ev(b)*s
 z=T.get(h)
 tm=None
 if z and z[4]==q and z[0]>=d:
  sc=z[1]-ply if z[1]>90000 else z[1]+ply if z[1]<-90000 else z[1]
  if z[2]==1 or z[2]==2 and sc>=be or z[2]==3 and sc<=a:return sc
  tm=z[3]
 ms.sort(key=lambda m:(m==tm,m==KL[ply*2] or m==KL[ply*2+1],len(m[1])),reverse=True)
 bst=-100001;bm=ms[0];a0=a
 for m in ms:
  nb,h2=appl(b,m,s,h)
  v=-srch(nb,-s,d-1,-be,-a,ply+1,0 if m[1] else q+1,h2)
  if v>bst:bst=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:KL[ply*2+1]=KL[ply*2];KL[ply*2]=m
   break
 T[h]=(d,bst+ply if bst>90000 else bst-ply if bst<-90000 else bst,3 if bst<=a0 else 2 if bst>=be else 1,bm,q)
 if len(T)>400000:T.clear()
 return bst
def root(b,s,q,h):
 global N,LIM
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 N=0
 LIM=B*2 if sum(1 for p in b if p)<=6 else B
 od=[(m,0) for m in ms]
 bst=ms[0]
 for d in range(1,17):
  try:
   a=-100001
   for i in range(len(od)):
    m=od[i][0]
    nb,h2=appl(b,m,s,h)
    v=-srch(nb,-s,d-1,-100001,-a,1,0 if m[1] else q+1,h2)
    od[i]=(m,v)
    if v>a:a=v
   od.sort(key=lambda x:-x[1])
   bst=od[0][0]
   if od[0][1]>90000:break
  except A:
   break
 return bst
def post(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except e.HTTPError as x:sys.exit(f"{p} {x.code}")
def parse(t):
 f=t.split()
 return [(0,1,2,-1,-2)[".bBwW".index(c)] for c in f[0]],1 if f[1]=='b' else -1,int(f[2])
def main():
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,s,q=parse(g["position"])
   h=ZS if s<0 else 0
   for i,p in enumerate(b):
    if p:h^=Z[p+2][i]
   m=root(b,s,q,h)
   mv="".join(F[C[x]]+str(R[x]+1) for x in m[0])
   g=post("/move",{"game":g["game"],"move":mv})
if __name__=="__main__":main()
