import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
N=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);q=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=-1,-1
  if 0<=r+dr<8 and 0<=f+df<8: a=(r+dr)*4+((f+df)//2)
  if 0<=r+2*dr<8 and 0<=f+2*df<8: b=(r+2*dr)*4+((f+2*df)//2)
  q.append((a,b))
 N.append(q)
PM=[-1,8,4,8,0,0,0,-1,1,5,5,1,4,7,7,3,6,10,10,6,11,14,14,10,15,19,19,15,0,0,0,-1]
PK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
INF=10**9
TT={}
ND=[0]
LIM=[50000]
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r: return json.load(r)
def brd(pos):
 s=pos.split()[0];b=[0]*32
 for i,c in enumerate(s): b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b
def nm(i): return F[(i%4)*2+(i//4&1)]+str(i//4+1)
def jmps(b,i,p,path,cap,out):
 k=abs(p)==2
 for d in (range(4) if k else range(2) if p>0 else range(2,4)):
  s,j=N[i][d]
  if s>=0 and j>=0 and b[s]*p<0 and b[j]==0:
   c=b[:];c[i]=0;c[s]=0;c[j]=p
   np=path+(j,);nc=cap+(s,)
   if (p>0 and j>=28) or (p<0 and j<4): out.append((np,nc))
   else:
    n0=len(out);jmps(c,j,p,np,nc,out)
    if len(out)==n0: out.append((np,nc))
def gen(b,s,c=0):
 caps=[];steps=[]
 for i,p in enumerate(b):
  if p*s<=0: continue
  k=abs(p)==2
  if not c:
   for d in (range(4) if k else range(2) if s>0 else range(2,4)):
    st=N[i][d][0]
    if st>=0 and b[st]==0: steps.append(((i,st),()))
  o=[];jmps(b,i,p,(i,),(),o);caps+=o
 return caps or steps
def app(b,m):
 c=b[:];p=c[m[0][0]];c[m[0][0]]=0
 for x in m[1]: c[x]=0
 e=m[0][-1];c[e]=2 if p==1 and e>=28 else -2 if p==-1 and e<4 else p
 return c
def ev(b,s):
 t=0;p=0;n=0
 for i,x in enumerate(b):
  if not x: continue
  n+=1;m=100 if abs(x)==1 else 130
  q=(PM[i] if x>0 else PM[31-i]) if abs(x)==1 else (PK[i] if x>0 else PK[31-i])
  t+=(m+q) if x>0 else -(m+q);p+=m if x>0 else -m
 return (t+int(p*(24-n)/96))*s
def qs(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM[0]: raise TimeoutError
 ms=gen(b,s,1)
 if not ms:
  if not gen(b,s): return -INF+pl
  v=ev(b,s);return v if v>a else a
 v=ev(b,s)
 if v>=be: return v
 if v>a: a=v
 ms.sort(key=lambda m:-sum(abs(b[x]) for x in m[1]))
 for m in ms:
  v=-qs(app(b,m),-s,-be,-a,pl+1)
  if v>=be: return v
  if v>a: a=v
 return a
def sr(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM[0]: raise TimeoutError
 if d<=0: return qs(b,s,a,be,pl)
 key=(bytes([x+2 for x in b]),s)
 e=TT.get(key);bm=None
 if e:
  if e[0]>=d:
   z,fl=e[1],e[2]
   if fl==0: return z
   if fl==1 and z>=be: return z
   if fl==2 and z<=a: return z
  bm=e[3]
 ms=gen(b,s)
 if not ms: return -INF+pl
 def rk(m):
  v=sum(120 if abs(b[x])==2 else 100 for x in m[1])
  e=m[0][-1]
  if (s>0 and e>=28) or (s<0 and e<4): v+=60
  return -v-(m==bm)*1000
 ms.sort(key=rk)
 best=-INF;bb=ms[0];ao=a
 for m in ms:
  v=-sr(app(b,m),-s,d-1,-be,-ao,pl+1)
  if v>best: best,bb=v,m
  if best>ao: ao=best
  if ao>=be: break
 if not e or d>=e[0]: TT[key]=(d,best,0 if a<best<be else 1 if best>=be else 2,bb)
 return best
def choose(pos,legal):
 b=brd(pos);s=1 if pos.split()[1]=="b" else -1
 if len(legal)==1: return legal[0]
 if len(TT)>200000: TT.clear()
 ms=gen(b,s)
 best=legal[0];bv=-INF
 for d in (2,4,6,8):
  ND[0]=0
  try:
   for m in ms:
    v=-sr(app(b,m),-s,d-1,-INF,INF,1)
    if v>bv: bv,best=v,"".join(nm(x) for x in m[0])
  except TimeoutError: break
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done": break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
