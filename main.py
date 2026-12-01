import json,os,sys,urllib.request as r,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
S=[-1]*128;J=[-1]*128;M=[0]*32;G=[0]*32
for i in range(32):
 rk=i//4;fl=(i&3)*2+rk%2
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1,f1=rk+dr,fl+df
  if 0<=r1<8 and 0<=f1<8:S[i*4+d]=r1*4+f1//2
  r2,f2=rk+2*dr,fl+2*df
  if 0<=r2<8 and 0<=f2<8:J[i*4+d]=r2*4+f2//2
 v=[0,0,2,4,7,11,16,0][rk]
 if 2<=rk<=5 and 2<=fl<=5:v+=3
 if fl==0 or fl==7:v-=1
 if rk==0:v+=8 if fl in(2,6) else 4 if fl==4 else 0
 M[i]=v;G[i]=3*(min(fl,7-fl)+min(rk,7-rk))-6
T={};KL=[0]*256;N=[0];MT=100000
def ev(B,W,K,s):
 m=p=0;x=B|W
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l
  if B>>q&1:
   if K>>q&1:m+=130;p+=G[q]
   else:m+=100;p+=M[q]
  else:
   if K>>q&1:m-=130;p-=G[31-q]
   else:m-=100;p-=M[31-q]
 c=(B|W).bit_count();t=abs(m)*(24-c)//96
 if m<0:t=-t
 v=m+p+t
 if (B|W)&~K==0:
  bk=(B&K).bit_count();wk=(W&K).bit_count()
  if bk==wk:return 0
  O=B|W;e=0;y=W&K if bk>wk else B&K
  while y:
   l=y&-y;q=l.bit_length()-1;y^=l;e+=4-sum(1 for d in range(4) if (u:=S[q*4+d])>=0 and not O>>u&1)
  v+=e*30 if bk>wk else -e*30
 return v if s==0 else -v
def jmp(a,q,kg,ds,O,V,cap,path,ms,s):
 any=False
 for d in ds:
  l=J[q*4+d]
  if l<0 or O>>l&1:continue
  m=S[q*4+d]
  if not V>>m&1:continue
  any=True;cr=(not kg) and (l>=28 if s==0 else l<4);np=path+(l,)
  if cr:ms.append((a,l,cap|1<<m,True,np))
  else:jmp(a,l,kg,ds,O&~(1<<m),V&~(1<<m),cap|1<<m,np,ms,s)
 if not any and cap:ms.append((a,q,cap,False,path))
def gen(B,W,K,s):
 U=B if s==0 else W;V=W if s==0 else B;O=U|V;ms=[];P=[]
 x=U
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;P.append((q,K>>q&1))
 for q,kg in P:
  ds=(0,1,2,3) if kg else (s+s,s+s+1)
  jmp(q,q,kg,ds,O&~(1<<q),V,0,(q,),ms,s)
 if ms:return ms
 for q,kg in P:
  ds=(0,1,2,3) if kg else (s+s,s+s+1)
  for d in ds:
   t=S[q*4+d]
   if t>=0 and not O>>t&1:ms.append((q,t,0,(t>=28 if s==0 else t<4),(q,t)))
 return ms
def ap(B,W,K,s,mv):
 a,t,cap,cr,path=mv;kg=K>>a&1
 if s==0:B=B&~(1<<a)|1<<t;W&=~cap
 else:W=W&~(1<<a)|1<<t;B&=~cap
 K&=~cap;K&=~(1<<a)
 if cr or kg:K|=1<<t
 return B,W,K
def order(ms,s,pl,tm):
 def k(mv):
  z=mv[0]*32+mv[1];v=mv[2].bit_count()*16
  if mv==tm:v+=10000
  if z==KL[pl]:v+=500
  return -v
 ms.sort(key=k)
def srch(B,W,K,s,d,a,b,pl):
 N[0]+=1
 if N[0]>8000:raise StopIteration
 key=B|W<<32|K<<64|s<<96;tt=T.get(key)
 if tt and tt[0]>=d:
  if tt[2]==0:return tt[1]
  if tt[2]==1 and tt[1]>a:a=tt[1]
  if tt[2]==2 and tt[1]<b:b=tt[1]
  if a>=b:return tt[1]
 ms=gen(B,W,K,s)
 if not ms:return -MT+pl
 if d<=0 and ms[0][2]==0:return ev(B,W,K,s)
 order(ms,s,pl,tt[3] if tt else -1)
 bv=-MT;best=ms[0];a0=a
 for i,mv in enumerate(ms):
  B2,W2,K2=ap(B,W,K,s,mv)
  if i==0:v=-srch(B2,W2,K2,1-s,d-1,-b,-a,pl+1)
  else:
   v=-srch(B2,W2,K2,1-s,d-1,-a-1,-a,pl+1)
   if a<v<b:v=-srch(B2,W2,K2,1-s,d-1,-b,-a,pl+1)
  if v>bv:bv=v;best=mv
  if v>a:a=v
  if a>=b:
   KL[pl]=best[0]*32+best[1];T[key]=(d,bv,1,best);return bv
 T[key]=(d,bv,0 if a>a0 else 2,best)
 return bv
def root(B,W,K,s):
 ms=gen(B,W,K,s)
 if len(ms)==1:return ms[0]
 best=ms[0];N[0]=0
 for d in range(1,13):
  try:
   srch(B,W,K,s,d,-MT,MT,0)
   best=T[B|W<<32|K<<64|s<<96][3]
  except StopIteration:break
 return best
def post(p,b):
 q=r.Request(U+p,data=json.dumps(b).encode())
 try:
  with r.urlopen(q) as x:return json.load(x)
 except E.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
def parse(pos):
 B=W=K=0
 for i,ch in enumerate(pos[:32]):
  if ch in"bB":B|=1<<i
  if ch in"wW":W|=1<<i
  if ch.isupper():K|=1<<i
 return B,W,K,0 if pos[33]=="b" else 1
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,s=parse(g["position"]);mv=root(B,W,K,s)
  st="".join(F[(q&3)*2+(q//4)%2]+str(q//4+1) for q in mv[4]);lg=g["legal_moves"]
  if st not in lg:
   for L in lg:
    if L[:2]==st[:2] and L[-2:]==st[-2:] and len(L)==len(st):st=L;break
   else:st=lg[0]
  g=post("/move",{"game":g["game"],"move":st})
print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
