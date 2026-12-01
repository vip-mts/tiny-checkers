import json,os,sys,urllib.request
A=0x0101010101010101;H=0x8080808080808080;NA=A|(A<<1);NH=H|(H>>1);D=0xAA55AA55AA55AA55
T=bytes(int(f'{i:08b}'[::-1],2)for i in range(256))
R=lambda x:int.from_bytes(x.to_bytes(8,'little').translate(T)[::-1],'little')
Q=[chr(97+b%8)+str(b//8+1)for b in range(64)]
C=0x3C3C3C3C0000;V=[0,1,3,6,10,15,22]
S=lambda x,d:x<<d if d>0 else x>>-d
TT={};U=[0];L=[0];Z=[False]
def b(x):
 while x:
  y=x&-x;yield y;x^=y
def J(my,en,p,pa,ca,ou,kg):
 o=my|en;a=0
 for d,m in((7,NA),(9,NH),(-7,NH),(-9,NA))if kg else((7,NA),(9,NH)):
  if p&m:continue
  v=S(p,d)&en;l=S(p,2*d)
  if not v or not(l&D)or(l&o):continue
  a=1
  if not kg and l>=1<<56:ou.append((pa+(l,),ca+(v,),1))
  else:J(my,en^v,l,pa+(l,),ca+(v,),ou,kg)
 if not a and ca:ou.append((pa,ca,0))
def G(my,en,mk,ek):
 o=my|en;L=0;O=0
 for d,m in((7,NA),(9,NH)):
  l=S(S(my&~m,d)&en,d)&~o&D;L|=l;O|=S(l,-2*d)
 for d,m in((-7,NH),(-9,NA)):
  l=S(S(mk&~m,d)&en,d)&~o&D;L|=l;O|=S(l,-2*d)
 if L:
  ou=[]
  for p in b(O&my):J(my^p,en,p,(p,),(),ou,bool(mk&p))
  return ou
 ou=[]
 for p in b(my):
  for d,f in((7,A),(9,H),(-7,H),(-9,A)):
   if(mk&p or d>0)and not(p&f):
    t=S(p,d)
    if(t&D)and not(t&o):ou.append(((p,t),(),not(mk&p)and t>=1<<56))
 return ou
def M(p,k,o):return((((p&~A)<<7)|((p&~H)<<9)|((k&~A)<<7)|((k&~H)<<9)|((k&~H)>>7)|((k&~A)>>9))&~o&D).bit_count()
def E(my,en,mk,ek,q):
 a=my&~mk;c=en&~ek;h=lambda p,q,X:(p&X).bit_count()-(q&X).bit_count()
 m=100*(a.bit_count()-c.bit_count())+200*(mk.bit_count()-ek.bit_count())
 p=0
 for r in range(7):p+=V[r]*h(a,c,0xFF<<(8*r))
 p+=3*h(a,c,C)-h(a,c,A|H)
 v=m+p+2*(M(a,mk,my|en)-M(c,ek,my|en))+m*(24-my.bit_count()-en.bit_count())//96
 return v*(40-q)//20 if q>20 else v
def O(mv,my,en,mk,ek,tm):
 def w(x):
  pa,ca,cr=x;z=0
  if tm and pa[0]==tm[0]and pa[-1]==tm[-1]:z+=100000
  if ca:z+=1000+sum(200 if(1<<(63-(c.bit_length()-1)))&ek else 100 for c in ca)+(100 if cr else 0)
  elif cr:z+=100
  return-z
 return sorted(mv,key=w)
def Y(my,en,mk,ek,mv,q):
 pa,ca,cr=mv;f=pa[0];t=pa[-1]
 nm=my^f^t
 nk=mk^f^t if mk&f else mk|t if cr else mk
 for c in ca:
  y=1<<(63-(c.bit_length()-1));en^=y;ek&=~y
 return en,nm,ek,nk,0 if ca else q+1
def N(my,en,mk,ek,q,d,a,b,p):
 U[0]+=1
 if U[0]>L[0]or Z[0]:Z[0]=1;return 0
 if q>=40:return 0
 ms=G(my,R(en),mk,ek)
 if not ms:return-100000+p
 if d<=0 and not ms[0][1]or p>=64:return E(my,en,mk,ek,q)
 k=(my,en,mk,ek,q);e=TT.get(k);tm=None
 if e:
  s,dd,f,v=e;tm=v
  if dd>=d and(f==0 or f==1 and s>=b or f==2 and s<=a):return s
 ms=O(ms,my,en,mk,ek,tm)
 bs=-100001;bm=ms[0];a0=a
 for mv in ms:
  s=-N(*Y(my,en,mk,ek,mv,q),d-1,-b,-a,p+1)
  if Z[0]:return 0
  if s>bs:bs=s;bm=mv
  if s>a:a=s
  if a>=b:break
 TT[k]=(bs,d,0 if a0<bs<b else 1 if bs>=b else 2,bm)
 return bs
def F(my,en,mk,ek,q):
 ms=G(my,R(en),mk,ek)
 if len(ms)==1:return ms[0]
 bs=ms[0]
 for d in range(1,33):
  U[0]=0;Z[0]=0;L[0]=6000
  a=-100001;bb=100001;cb=None;cs=None
  for mv in O(ms,my,en,mk,ek,bs):
   s=-N(*Y(my,en,mk,ek,mv,q),d-1,-bb,-a,1)
   if Z[0]:break
   if cs is None or s>cs:cs=s;cb=mv
   if s>a:a=s
  if Z[0]:break
  bs=cb
  if cs is not None and cs>=99900:break
 return bs
def P(po):
 s=po.split();B=W=0;BK=WK=0
 for i,ch in enumerate(s[0]):
  t=i//4*8+(i%4)*2+(i//4)%2;u=1<<t;y=1<<(63-t)
  if ch=='b':B|=u
  elif ch=='B':B|=u;BK|=u
  elif ch=='w':W|=y
  elif ch=='W':W|=y;WK|=y
 return B,W,BK,WK,s[1]=='w'
ENV_URL=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,bo):
 r=urllib.request.Request(ENV_URL+p,data=json.dumps(bo).encode())
 try:
  with urllib.request.urlopen(r)as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
def choose(po,q):
 B,W,BK,WK,wh=P(po)
 if wh:my,en,mk,ek=W,B,WK,BK
 else:my,en,mk,ek=B,W,BK,WK
 mv=F(my,en,mk,ek,q)
 return"".join(Q[(63-(x.bit_length()-1))if wh else x.bit_length()-1]for x in mv[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],int(g["position"].split()[2]))})
print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
