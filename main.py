import json as j,os,sys,urllib.request as u
R=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh";N=[0];B=20000;T={};V={}
G=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;L=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  c,d,e,g=r+a,f+b,r+2*a,f+2*b
  if 0<=c<8 and 0<=d<8:L.append((a,c*4+(d-(c&1))//2,e*4+(g-(e&1))//2 if 0<=e<8 and 0<=g<8 else -1))
 G.append(tuple(L))
M=(0,0,0,0,1,1,1,1,2,2,2,2,4,4,4,4,6,6,6,6,8,8,8,8,11,11,11,11,14,14,14,14)
K=(0,1,1,0,1,2,2,1,1,2,3,2,0,1,1,0,0,1,1,0,1,2,3,2,1,2,2,1,0,1,1,0)
def P(s):
 b=bytearray(32)
 for i,c in enumerate(s.split()[0]):b[i]='.bBwW'.find(c)
 return bytes(b)
def S(s):return F[(s%4)*2+s//4%2]+str(s//4+1)
def W(p):return "".join(S(s)for s in p)
def D(a,c):
 r,f=a//4,(a%4)*2+a//4%2;q,g=c//4,(c%4)*2+c//4%2;h=(r+q)//2
 return h*4+((f+g)//2-(h&1))//2
def J(b,d,s,p,t,o):
 q=b[s];k=q in(2,4);w=1 if d==0 else -1;f=0
 for a,m,l in G[s]:
  if(not k and a!=w)or l<0:continue
  x=b[m]
  if x and(x-1)//2!=d and b[l]==0:
   f=1;n=bytearray(b);n[m]=0;n[s]=0;c=(q==1 and l>=28)or(q==3 and l<4);n[l]=2 if q==1 and c else 4 if q==3 and c else q
   if c:o.append((p+(l,),t+(m,)))
   else:J(bytes(n),d,l,p+(l,),t+(m,),o)
 if not f and t:o.append((p,t))
def C(b,d):
 o=[]
 for s in range(32):
  q=b[s]
  if q and(q-1)//2==d:
   k=q in(2,4);w=1 if d==0 else -1
   for a,m,l in G[s]:
    if(not k and a!=w)or l<0:continue
    x=b[m]
    if x and(x-1)//2!=d and b[l]==0:J(b,d,s,(s,),(),o);break
 return o
def E(b,d):
 o=[]
 for s in range(32):
  q=b[s]
  if q and(q-1)//2==d:
   k=q in(2,4);w=1 if d==0 else -1
   for a,m,l in G[s]:
    if not k and a!=w:continue
    if b[m]==0:o.append(((s,m),()))
 return o
def A(b,d):
 s=0;n=0
 for i,q in enumerate(b):
  if q:
   n+=1
   if q==1:s+=100+M[i]
   elif q==2:s+=170+K[i]
   elif q==3:s-=100+M[31-i]
   else:s-=170+K[31-i]
 s+=s*(24-n)//48
 return s if d==0 else -s
def Y(b,p):
 n=bytearray(b);q=n[p[0]];n[p[0]]=0
 for a,c in zip(p,p[1:]):
  if abs(c-a)>5:n[D(a,c)]=0
 l=p[-1]
 if q==1 and l>=28:q=2
 elif q==3 and l<4:q=4
 n[l]=q
 return bytes(n)
class Z(Exception):pass
def H(b,d,e,a,f,p):
 N[0]+=1
 if N[0]>B:raise Z()
 k=(b,d);t=T.get(k)
 if t and t[0]>=e:
  s,g,m=t[1],t[2],t[3]
  if g==0:return s
  if g==1 and s>=f:return s
  if g==2 and s<=a:return s
 c=C(b,d)
 if c:v=c
 else:
  if e<=0:return A(b,d)
  v=E(b,d)
  if not v:return -100000+p
 u=V.get(p,())
 v.sort(key=lambda m:(0 if t and m==t[3] else 1 if m in u else 2,-len(m[1])))
 w=None;x=-10**9;y=a
 for m in v:
  s=-H(Y(b,m[0]),1-d,e-1,-f,-y,p+1)
  if s>x:x,w=s,m
  if x>y:y=x
  if y>=f:break
 if x>=f and w and not w[1]:V[p]=[w]+V.get(p,[])[:1]
 T[k]=(e,x,2 if x<=a else 1 if x>=f else 0,w)
 return x
def O(b,d,l):
 if len(l)==1:return l[0]
 c=C(b,d);v=c or E(b,d)
 if not v:return l[0]
 o=sorted(v,key=lambda m:(-len(m[1]),W(m[0])));z=o[0];N[0]=0
 try:
  for e in range(1,13):
   s=[];a=-10**9
   for m in o:
    x=-H(Y(b,m[0]),1-d,e-1,-10**9,-a,1);s.append((x,m))
    if x>a:a=x
   s.sort(key=lambda t:-t[0]);o=[m for _,m in s];z=o[0]
 except Z:pass
 for m in o:
  n=W(m[0])
  if n in l:return n
 return l[0]
def Q(p,y):
 r=u.Request(R+p,data=j.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as s:return j.load(s)
 except u.HTTPError:return{"_":1}
while 1:
 g=Q("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  p=g["position"];d=0 if p.split()[1]=="b" else 1
  m=O(P(p),d,g["legal_moves"]);r=Q("/move",{"game":g["game"],"move":m})
  if"_"in r:
   for a in g["legal_moves"]:
    if a!=m:
     r=Q("/move",{"game":g["game"],"move":a})
     if"_"not in r:break
   else:sys.exit("move failed")
  g=r
