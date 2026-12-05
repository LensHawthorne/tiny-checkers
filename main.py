import os,json,urllib.request as u
S=[-1]*128;J=[-1]*128;Y=[0]*32;Q=[]
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
for q in range(32):
 r=q//4;f=q%4*2+r%2;Q.append(chr(97+f)+str(r+1))
 Y[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  a=1 if d<2 else -1;b=1-(d%2)*2;n=r+a;m=f+b
  if 0<=n<8 and 0<=m<8:
   S[q*4+d]=n*4+m//2;o=n+a;e=m+b
   if 0<=o<8 and 0<=e<8:J[q*4+d]=o*4+e//2
B=W=G=0;s=q=p=0;T={};N=0;L=0;X=0;HH=[0]*2048
C=lambda k,l:not k and(l>=28 if s==0 else l<4)
R=lambda k:range(4) if k else range(2*s,2*s+2)
def zp(t):
 global B,W,G,s,q
 B=W=G=0;a=t.split()
 for i,c in enumerate(a[0]):
  if c in 'bB':B|=1<<i
  elif c in 'wW':W|=1<<i
  if c in 'BW':G|=1<<i
 s=a[1]=='w';q=int(a[2])
def jp(a,b,k,d,o,e,t,m):
 f=0
 for i in d:
  l=J[b*4+i]
  if l<0 or(o>>l)&1 or not(e>>S[b*4+i])&1:continue
  h=S[b*4+i];f=1
  if C(k,l):m.append(a|(l<<5)|((t|(1<<h))<<10)|(1<<42))
  else:jp(a,l,k,d,o&~(1<<h),e&~(1<<h),t|(1<<h),m)
 if not f and t:m.append(a|(b<<5)|(t<<10))
def gn():
 z=B if s==0 else W;o=W if s==0 else B;c=B|W;m=[];n=z
 while n:
  l=n&-n;t=l.bit_length()-1;n^=l;k=(G>>t)&1
  jp(t,t,k,R(k),c&~(1<<t),o,0,m)
 if m:return m
 n=z
 while n:
  l=n&-n;t=l.bit_length()-1;n^=l;k=(G>>t)&1
  for e in R(k):
   a=S[t*4+e]
   if a>=0 and not(c>>a)&1:m.append(t|(a<<5)|((1<<42) if C(k,a) else 0))
 return m
def mk(v):
 global B,W,G,s,q,p
 f=v&31;t=(v>>5)&31;a=(v>>10)&0xFFFFFFFF;z=(B,W,G,s,q);k=(G>>f)&1;w=a
 while w:
  l=w&-w;w^=l;W&=(~l if s==0 else -1);B&=(~l if s==1 else -1);G&=~l
 if s==0:B&=~(1<<f);B|=1<<t
 else:W&=~(1<<f);W|=1<<t
 if k:G&=~(1<<f);G|=1<<t
 elif (v>>42)&1:G|=1<<t
 q=0 if a else q+1;s^=1;p+=1;return z
def um(z):
 global B,W,G,s,q,p
 B,W,G,s,q=z;p-=1
def ev():
 a=z=n=0
 for i in range(32):
  b=(B>>i)&1;w=(W>>i)&1
  if b or w:
   n+=1;k=(G>>i)&1;v=130 if k else 100;t=(Y if k else P)[i if b else 31-i];a+=v if b else -v;z+=t if b else -t
 return(z+a+int(a*(24-n)/96))*(1,-1)[s]
def od(m,t,y):
 if t and t in m:m.remove(t);m.insert(0,t)
 def k(v):
  a=(v>>10)&0xFFFFFFFF;c=a.bit_count()*100+(a&G).bit_count()*30;z=c*8+(((v>>42)&1)*4)
  return -(z*100000+HH[s*1024+(v&1023)])
 m[1:]=sorted(m[1:],key=k)
def nx(d,a,b,y):
 global N,X
 N+=1
 if L and N>=L:X=1;return 0
 if q>=40:return 0
 k=(B,W,G,s,q,p);e=T.get(k);t=0
 if e:
  t=e[3]
  if e[0]>=d:
   c,f=e[1],e[2];c+=y*(c<-99000)-y*(c>99000)
   if f==1 or(f==2 and c>=b)or(f==3 and c<=a):return c
 m=gn()
 if not m:return -100000+y
 if p>=400:return 0
 h=(m[0]&0x3FFFFFFFC00)!=0
 if y>=128 or(d<=0 and not h):return ev()
 if d<0:d=0
 od(m,t,y);o=a;w=-100001;v=m[0]
 for mv in m:
  z=mk(mv);c=-nx(d-1,-b,-a,y+1);um(z)
  if X:return 0
  if c>w:w=c;v=mv
  if c>a:a=c
  if a>=b:
   if not(mv&0x3FFFFFFFC00) and not((mv>>42)&1):HH[s*1024+(mv&1023)]+=d*d+1
   break
 f=3 if w<=o else(2 if w>=b else 1);z=w+y*(w>99000)-y*(w<-99000);T[k]=(d,z,f,v);return w
def rt(D,C):
 global N,L,X
 m=gn()
 if not m:return None
 if len(m)==1:return m[0]
 o=[(x,0) for x in m];b=m[0];N=0;L=0;X=0
 for d in range(1,D+1):
  L=C if d>1 else 0;a=-100001;ok=1
  for i,(x,_) in enumerate(o):
   z=mk(x);c=-nx(d-1,-100001,-a,1);um(z)
   if X:ok=0;break
   o[i]=(x,c)
   if c>a:a=c
  if not ok:break
  o.sort(key=lambda t:-t[1]);b=o[0][0]
  if o[0][1]>=99800:break
 return b
def tx(v,l):
 f=v&31;t=(v>>5)&31;a=(v>>10)&0xFFFFFFFF;k=(G>>f)&1
 if not a:return Q[f]+Q[t]
 h=[f];c=f;r=a
 while r:
  g=0
  for d in R(k):
   n=S[c*4+d];z=J[c*4+d]
   if n<0 or z<0:continue
   if not(r>>n)&1:continue
   h.append(z);r&=~(1<<n);c=z;g=1;break
  if not g:
   n=a.bit_count()
   for c2 in l:
    if c2[:2]==Q[f] and c2[-2:]==Q[w] and len(c2)//2-1==n:return c2
   return l[0]
 return "".join(Q[x] for x in h)
def po(p,b):
 try:return json.load(u.urlopen(u.Request(U+p,json.dumps(b).encode())))
 except:raise SystemExit
U=os.environ["MAKEFUN_ENV_URL"]
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  zp(g["position"]);p=g["plies"];l=g["legal_moves"];v=rt(16,12000)
  if v is None:raise SystemExit
  t=tx(v,l)
  if t not in l:t=l[0]
  g=po("/move",{"game":g["game"],"move":t})
