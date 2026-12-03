import urllib.request as W,json as K,os
U=os.environ['MAKEFUN_ENV_URL']
def P(a,b):
 try:
  with W.urlopen(W.Request(U+a,data=K.dumps(b).encode())) as r:return K.loads(r.read())
 except W.HTTPError:raise Exception
S=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);s=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;s.append(a*4+(b>>1)if 0<=a<8 and 0<=b<8 else -1)
 S.append(s)
PM=[ord(c)-48 for c in'/848000/155247736::7;>>:?@@@000/']
PK=[ord(c)-48 for c in'*03-063-06936<9339<63960-360-30*']
def L(m):return(m&-m).bit_length()-1
KV=300;NDB=4000
def MK(b,w,k,sd,m,c,qt):
 fr=m&31;to=m>>5&31
 if sd==0:nb=(b&~(1<<fr))|(1<<to);nw=w&~c
 else:nw=(w&~(1<<fr))|(1<<to);nb=b&~c
 nk=(k&~c)&~(1<<fr)
 if k>>fr&1 or m>>10&1:nk|=1<<to
 return nb,nw,nk,0 if c else qt+1
def G(b,w,k,sd,rt=0):
 us=(b,w)[sd];th=(w,b)[sd];oc=b|w;mv=[];qm=[]
 def A(fr,to,cr,tk,pp):
  mv.append((fr|to<<5|1024 if cr else fr|to<<5,tk,pp))
 def D(st,sq,kg,a,e,oc,th,tk,pp):
  n=0
  for d in range(a,e+1):
   l=S[S[sq][d]][d]if S[sq][d]>=0 else-1
   if l<0 or oc>>l&1:continue
   m=S[sq][d]
   if not th>>m&1:continue
   n=1;t=tk|1<<m;cr=not kg and((sd==0 and l>=28)or(sd==1 and l<4));q2=pp+[l]if rt else 0
   if cr:A(st,l,1,t,q2)
   else:D(st,l,kg,a,e,oc&~(1<<m),th&~(1<<m),t,q2)
  if not n and tk:A(st,sq,0,tk,pp)
 p=us
 while p:
  q=L(p);p&=p-1;kg=k>>q&1;a,e=(0,3)if kg else((0,1)if sd==0 else(2,3));D(q,q,kg,a,e,oc&~(1<<q),th,0,[q]if rt else 0)
  for d in range(a,e+1):
   t=S[q][d]
   if t>=0 and not oc>>t&1:qm.append((q|t<<5|1024 if not kg and((sd==0 and t>=28)or(sd==1 and t<4)) else q|t<<5,0,[q,t]if rt else 0))
 return mv if mv else qm
def E(b,w,k,sd):
 mt=ps=n=0
 for x,g in((b,1),(w,-1)):
  m=x
  while m:
   q=L(m);m&=m-1;n+=1;r=q if g>0 else 31-q
   if k>>q&1:mt+=g*KV;ps+=g*PK[r]
   else:mt+=g*100;ps+=g*PM[r]
 s=mt+ps+mt*(24-n)//96
 return s if sd==0 else -s
TT={};ND=0;AB=0;KI=[[0,0]for _ in range(99)];HI=[0]*2048
def R(b,w,k,sd,qt,dp,al,be,pl):
 global ND,AB
 ND+=1
 if ND>=NDB:AB=1;return 0
 if qt>=40:return 0
 mv=G(b,w,k,sd)
 if not mv:return -100000+pl
 cp=mv[0][1]!=0
 if dp<=0 and not cp:return E(b,w,k,sd)+len(mv)*4
 y=b|w<<32|k<<64|sd<<96|qt<<97;e=TT.get(y);tm=-1;tc=0
 if e and e[0]>=dp:
  tm,tc=e[3],e[4];s=e[1]
  if e[2]==1 or e[2]==2 and s>=be or e[2]==3 and s<=al:return s
 sc=[]
 for m,c,_ in mv:
  v=0
  if m==tm and c==tc:v=6000000
  elif c:v=5000000+c.bit_count()*16+(c&k).bit_count()*8+(m>>10&1)
  elif m>>10&1:v=4000000
  elif m in KI[pl]:v=3000000+(m==KI[pl][0])
  else:v=HI[sd*1024+(m&1023)]
  sc.append((v,m,c))
 sc.sort(reverse=True)
 a0=al;bs=-100001;bm=sc[0][1];bc=sc[0][2]
 for v,m,c in sc:
  nb,nw,nk,qt2=MK(b,w,k,sd,m,c,qt)
  s=-R(nb,nw,nk,sd^1,qt2,dp-1,-be,-al,pl+1)
  if AB:return 0
  if s>bs:bs=s;bm=m;bc=c
  if s>al:al=s
  if al>=be:
   if not c and not m>>10&1:
    if KI[pl][0]!=m:KI[pl][1]=KI[pl][0];KI[pl][0]=m
    HI[sd*1024+(m&1023)]+=dp*dp+1
   break
 fl=3 if bs<=a0 else 2 if bs>=be else 1
 TT[y]=(dp,bs,fl,bm,bc)
 return bs
def T(b,w,k,sd,qt):
 global ND,AB
 mv=G(b,w,k,sd,1)
 od=[(0,)+t for t in mv];bs=mv[0]
 for d in range(1,33):
  ND=0;AB=0;al=-100001;sc=[]
  for _,m,c,pp in od:
   nb,nw,nk,qt2=MK(b,w,k,sd,m,c,qt)
   s=-R(nb,nw,nk,sd^1,qt2,d-1,-100001,-al,1)
   if AB:break
   sc.append((s,m,c,pp))
   if s>al:al=s
  if AB:break
  sc.sort(reverse=True);od=sc;bs=sc[0][1:]
  if sc[0][0]>99900:break
 return bs
def CH(g):
 if len(g['legal_moves'])==1:return g['legal_moves'][0]
 f,sd,qt=g['position'].split();sd=sd=='w';qt=int(qt);b=w=k=0
 for i,ch in enumerate(f):
  if ch in'bB':b|=1<<i
  if ch in'wW':w|=1<<i
  if ch in'BW':k|=1<<i
 m,c,pp=T(b,w,k,sd,qt)
 return ''.join('abcdefgh'[(x&3)*2+((x>>2)&1)]+str(x//4+1)for x in pp)
def main():
 while 1:
  g=P('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   try:g=P('/move',{'game':g['game'],'move':CH(g)})
   except Exception:
    g=P('/game',{})
    if g['status']=='your_move':g=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
if __name__=='__main__':main()
