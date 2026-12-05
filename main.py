import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except e.HTTPError as y:sys.exit(f"{p}:{y.code}")
def nb(i,d,f):
 r=i//4;g=(i%4)*2+r%2;r+=d;g+=f
 return r*4+(g-(r&1))//2 if 0<=r<8 and 0<=g<8 and (r+g)%2==0 else -1
def md(a,c):
 r1=a//4;f1=(a%4)*2+r1%2;r2=c//4;f2=(c%4)*2+r2%2;r=(r1+r2)//2;f=(f1+f2)//2
 return r*4+(f-(r&1))//2
def ix(n):
 f=F.index(n[0]);r=int(n[1])-1;return r*4+(f-(r&1))//2
def nm(i):
 r=i//4;f=(i%4)*2+r%2;return F[f]+str(r+1)
def jc(b,i,s,pa,out):
 p=b[i];k=p.isupper()
 D=[(1,-1),(1,1),(-1,-1),(-1,1)] if k else [(s,-1),(s,1)]
 E='wW' if s==1 else 'bB';n=0
 for d,f in D:
  m=nb(i,d,f)
  if m<0 or b[m] not in E:continue
  l=nb(m,d,f)
  if l<0 or b[l]!='.':continue
  n=1;q=b[:];q[m]='.';q[i]='.';q[l]=p
  if not k and l//4==(7 if s==1 else 0):q[l]=p.upper();out.append(pa+[l])
  else:jc(q,l,s,pa+[l],out)
 if not n and len(pa)>1:out.append(pa)
def gen(b,s):
 O='bB' if s==1 else 'wW';c=[]
 for i,p in enumerate(b):
  if p in O:jc(b,i,s,[i],c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p not in O:continue
  D=[(1,-1),(1,1),(-1,-1),(-1,1)] if p.isupper() else [(s,-1),(s,1)]
  for d,f in D:
   l=nb(i,d,f)
   if l>=0 and b[l]=='.':o.append([i,l])
 return o
def ap(b,pa):
 q=b[:];p=q[pa[0]];q[pa[0]]='.'
 for a,c in zip(pa,pa[1:]):
  if abs(a//4-c//4)==2:q[md(a,c)]='.'
 q[pa[-1]]=p.upper() if p.islower() and pa[-1]//4 in(0,7) else p
 return q
P="01101221133124422442133112210110"
def ev(b):
 s=0
 for i,p in enumerate(b):
  r=i//4
  if p=='b':s+=100+8*r+(12 if r==0 else 0)
  elif p=='B':s+=300+3*int(P[i])
  elif p=='w':s-=100+8*(7-r)+(12 if r==7 else 0)
  elif p=='W':s-=300+3*int(P[i])
 return s
T={};N=[0];C=5000;K={};H={}
class A(Exception):pass
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>C:raise A
 ms=gen(b,s)
 if not ms:return -9999+pl
 if d<=0:
  v=s*ev(b)+4
  if pl>10:return v
  cp=[m for m in ms if abs(m[0]//4-m[1]//4)==2]
  if not cp:return v
  if v>=be:return v
  a=max(a,v)
 else:
  k=(tuple(b),s,d);t=T.get(k)
  if t and t in ms:ms.remove(t);ms.insert(0,t)
  ms.sort(key=lambda m:(-(m==K.get(pl))*999,-H.get((m[0],m[1]),0),-sum(300 if b[md(a,c)] in 'BW' else 100 for a,c in zip(m,m[1:]) if abs(a//4-c//4)==2),-len(m)))
 best=-99999;bm=None
 for m in ms:
  v=-sr(ap(b,m),-s,d-1,-be,-a,pl+1)
  if v>best:best=v;bm=m
  if best>=be:K[pl]=m;H[(m[0],m[1])]=H.get((m[0],m[1]),0)+1;break
  a=max(a,best)
 if d>0:T[(tuple(b),s,d)]=bm
 return best
def choose(pos,legal):
 f=pos.split();b=list(f[0]);s=1 if f[1]=='b' else -1
 pa=[[ix(n[j:j+2]) for j in range(0,len(n),2)] for n in legal]
 if len(pa)==1:return legal[0]
 best=pa[0];sc={}
 for d in(2,4,6,8):
  N[0]=0
  try:
   bv=-99999;bb=None
   for p in pa:
    v=-sr(ap(b,p),-s,d-1,-99999,99999,0);sc[tuple(p)]=v
    if v>bv:bv=v;bb=p
   best=bb;pa.sort(key=lambda p:-sc.get(tuple(p),0))
  except A:break
 return ''.join(nm(i) for i in best)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 T.clear();K.clear();H.clear()
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
