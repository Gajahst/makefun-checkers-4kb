import json,os,urllib.request as Q
U=os.environ['MAKEFUN_ENV_URL']
def post(p,b):return json.load(Q.urlopen(Q.Request(U+p,json.dumps(b).encode(),{'content-type':'application/json'})))
def bit(r,c):return 4*r+c+(r+1)//2
M=0
for i in range(32):M|=1<<bit(i//4,i%4)
def F(x):return Z[x&4095]<<24|Z[x>>12&4095]<<12|Z[x>>24]
Z=[int(f'{i:012b}'[::-1],2)for i in range(4096)]
def bits(x):
 while x:b=x&-x;yield b.bit_length()-1;x^=b
def jumps(s,P,O,K,k,E,R):
 f=0
 for d in(4,5,-4,-5)[:2+2*k]:
  m=s+d;t=m+d
  if 0<=t<36 and O>>m&1 and E>>t&1:
   f=1;o=O&~(1<<m);q=K&~(1<<m)
   if not k and t>31:R.append((P|1<<t,o,q|1<<t))
   elif not jumps(t,P,o,q,k,E|1<<m,R):R.append((P|1<<t,o,q|k<<t))
 return f
def J(P,O,K):
 E=M&~(P|O);k=P&K
 return((P<<4&O)<<4&E)>>8|((P<<5&O)<<5&E)>>10|((k>>4&O)>>4&E)<<8|((k>>5&O)>>5&E)<<10,E,k
def gen(P,O,K):
 j,E,k=J(P,O,K);R=[]
 if j:
  for s in bits(j):jumps(s,P^1<<s,O,K&~(1<<s),K>>s&1,E|1<<s,R)
  return R,1
 for d in(4,5,-4,-5):
  for t in bits((P<<d if d>0 else k>>-d)&E):
   s=t-d;q=K>>s&1;R.append((P^1<<s|1<<t,O,K^(q<<s)|(q or t>31)<<t))
 return R,0
I=iter("AAADACD?CDACABAA@CB?BBBAABAA@BB;CABA@GAB?BACABDBAF@BG@AH@BE@BJ@BHACGABF@AH@?B[?C[FIBAAAAAAAAAAAA@AI=A?@=<?LH?AD@BJ?WC?SC=@FCCFECI?QC@AGCHJDEE@@I=ELBHFBGICCB@OBBHDBFD?DF=RAALBCEBCC@=SAAHBAEC?>@AAAAAAAAAAAA?7:>7:?39??B@;A>:B>6D?4CA7BA9B@:A@<A@>@@>@A?@A<AA?@@E?A?@A>AA=@@=@@>@A>A@:>?;??<?B>A>[=@@<@@;E43>E:?@<C44C6/@@>>@5<C3M(5>A<<?7<A2?A>A=>><19=>?@@A9):9==<)ACBA41A7/??>>BF8A,C??AAC@?D");Y=[]
for t in range(4):
 p=[0]*36
 for i in range(32):p[bit(i//4,i%4)]=sum(ord(next(I))-33<<12*u for u in range(3))+(200+(100,139,-100,-139)[t]<<36)
 Y.append([[sum(p[9*j+i]for i in range(9)if v>>i&1)for v in range(512)]for j in range(4)])
def S(x,t):return t[0][x&511]+t[1][x>>9&511]+t[2][x>>18&511]+t[3][x>>27]
def G(x):return x|x<<4|x<<5|x>>4|x>>5
def ev(P,O,K,h):
 a=P&~K;b=O&~K;n=(P|O).bit_count();k=P&K;j=O&K;s=S(a,Y[0])+S(k,Y[1])+S(b,Y[2])+S(j,Y[3])
 m=(s>>36)-200*n-56
 for c,v in(6,57),(2,50),(2,56):m+=v*min(8,max(0,(s&4095)-32*n+c))//8;s>>=12
 if K and abs(m)>60:
  x,y,u=(k,O,5)if m>0 else(j,P,-5);t=G(G(x));m+=u*((t&y).bit_count()+(G(t)&y).bit_count())
 return m*(80-h)//80
T={};H={}
def ab(P,O,K,h,d,al,be):
 global N
 N+=1
 if N>L:raise TimeoutError
 if h>39:return 0
 if d<1 and not J(P,O,K)[0]:return ev(P,O,K,h)
 key=(P,O,K,h);e=T.get(key)
 if e and e[0]>=d:
  if(e[1]<=al,1,e[1]>=be)[e[2]+1]:return e[1]
 R,c=gen(P,O,K)
 if not R:return-9000-d
 if not c and d>1:R.sort(key=lambda x:-H.get(x[0]^P,0))
 if e and e[3]in R:R.remove(e[3]);R.insert(0,e[3])
 a0=al;bs=-99999;bm=R[0]
 for i,(p,o,k)in enumerate(R):
  ch=(F(o),F(p),F(k));hh=0 if c else h+1
  if i:
   r=1+(i>2 and d>2 and not c)
   v=-ab(*ch,hh,d-r,-al-1,-al)
   if r>1 and v>al:v=-ab(*ch,hh,d-1,-al-1,-al)
   if al<v<be:v=-ab(*ch,hh,d-1,-be,-v)
  else:v=-ab(*ch,hh,d-1,-be,-al)
  if v>bs:bs=v;bm=(p,o,k)
  if v>al:al=v
  if al>=be:
   if not c:H[p^P]=H.get(p^P,0)+d*d
   break
 T[key]=(d,bs,(bs>=be)-(bs<=a0),bm)
 return bs
def sq(q,w):
 f=ord(q[0])-97;r=int(q[1])-1;b=bit(r,f//2)
 return 35-b if w else b
def play(g,lim):
 global N,L
 s=g['position'].split();w=s[1]=='w';h=int(s[2]);P=O=K=0
 for i,ch in enumerate(s[0]):
  if ch=='.':continue
  b=bit(i//4,i%4)
  if w:b=35-b
  if ch.lower()==s[1]:P|=1<<b
  else:O|=1<<b
  if ch<'a':K|=1<<b
 N=0;ms=g['legal_moves']
 if len(ms)==1:return ms[0]
 C=[]
 for m in ms:
  q=[sq(m[i:i+2],w)for i in range(0,len(m),2)];a=q[0];t=q[-1]
  p=P^1<<a|1<<t;o=O;k=K&~(1<<a)
  for x,y in zip(q,q[1:]):
   if abs(x-y)>5:o&=~(1<<(x+y)//2);k&=~(1<<(x+y)//2)
  if K>>a&1 or t>31:k|=1<<t
  C.append((m,(F(o),F(p),F(k)),0 if o!=O else h+1))
 L=lim;best=ms[0]
 try:
  for d in range(1,60):
   al=-99999;bm=best
   for m,ch,hh in sorted(C,key=lambda x:x[0]!=best):
    v=-ab(*ch,hh,d-1,-99999,-al)
    if v>al:al=v;bm=m
   best=bm
 except TimeoutError:pass
 return best
R=17000000
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  if len(T)>4e5:T.clear()
  lim=min(150000,R//(30*(25-g['game'])))
  m=play(g,lim);R-=N
  g=post('/move',{'game':g['game'],'move':m})
