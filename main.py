import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
def P(p,b):
 with u.urlopen(E+p,json.dumps(b).encode()) as s:return json.load(s)
S=[-1]*128
for a in range(32):
 r=a>>2;f=(a&3)*2+(r&1)
 for d in range(4):
  x=1-d//2*2;y=2*(d%2)-1;m,n=r+x,f+y
  if 0<=m<8 and 0<=n<8:S[a*4+d]=m*4+(n>>1)
J=[S[S[i]*4+i%4] if S[i]>=0 else-1 for i in range(128)]
C=(0xF0000000,15)
M=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
G=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
D=8000;T={};K=[0]*128;H=[0]*1024;N=[0];L=[10**9];A=M+G
def Y(a,s,g,d0,d1,o,t,p,e,z):
 f=False
 for d in range(d0,d1+1):
  x=J[s*4+d]
  if x<0 or(o>>x)&1:continue
  y=S[s*4+d]
  if not(t>>y)&1:continue
  f=True;q=p|(1<<y)
  if not g and(C[e]>>x)&1:z.append((a|(x<<5)|1024,q))
  else:Y(a,x,g,d0,d1,o^(1<<y),t^(1<<y),q,e,z)
 if not f and p:z.append((a|(s<<5),p))
def V(b,w,k,e):
 u=b if e==0 else w;t=w if e==0 else b;o=b|w;z=[];m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;g=(k>>s)&1
  d0,d1=(0,3)if g else(e*2,e*2+1)
  for d in range(d0,d1+1):
   x=J[s*4+d]
   if x>=0 and not(o>>x)&1 and(t>>S[s*4+d])&1:Y(s,s,g,d0,d1,o^(1<<s),t,0,e,z);break
 if z:return z
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;g=(k>>s)&1
  d0,d1=(0,3)if g else(e*2,e*2+1)
  for d in range(d0,d1+1):
   x=S[s*4+d]
   if x>=0 and not(o>>x)&1:z.append((s|(x<<5)|((not g and(C[e]>>x)&1)<<10),0))
 return z
def W(b,w,k,e,v,p,a,ev,n):
 f=v&31;t=(v>>5)&31;c=(v>>10)&1;q=p;sg=1 if e==0 else-1
 while q:
  l=q&-q;s=l.bit_length()-1;q^=l;h=(k>>s)&1;n-=1;j=31-s if e==0 else s
  a+=sg*(130 if h else 100);ev+=sg*A[j+32*h]
 g=(k>>f)&1;k&=~p;ft=(1<<f)|(1<<t)
 if e==0:b^=ft;w&=~p
 else:w^=ft;b&=~p
 u,v=(31-f,31-t) if e else(f,t)
 ev+=sg*(A[v+32*(g or c)]-A[u+32*g])
 if c and not g:a+=sg*30
 if g:k=k^(1<<f)|(1<<t)
 elif c:k|=(1<<t)
 return b,w,k,a,ev,n
def F(b,w,k,e,dp,al,be,py,qu,a,ev,n):
 N[0]+=1
 if N[0]>=L[0]:raise EOFError
 if qu>=40:return 0
 v=V(b,w,k,e)
 if not v:return-100000+py
 if dp<=0 and not v[0][1]:
  s=a+ev+int(a*(24-n)/96);return s if e==0 else-s
 ky=(b,w,k,e,qu)
 q=T.get(ky);tm=tc=-1
 if q is not None:
  tm,tc=q[3],q[4]
  if q[0]>=dp:
   s=q[1]+py*((q[1]<-99872)-(q[1]>99872))
   if q[2]==0 or(q[2]==1 and s>=be)or(q[2]==2 and s<=al):return s
 o=sorted([(-(600000 if mv==tm and cc==tc else 500000+cc.bit_count()*4 if cc else 300000 if mv==K[py] else H[mv&1023]),mv,cc) for mv,cc in v])
 bs=-100001;bm=o[0][1];bc=o[0][2];a0=al
 for _,mv,cc in o:
  nb,nw,nk,na,ne,nn=W(b,w,k,e,mv,cc,a,ev,n)
  s=-F(nb,nw,nk,e^1,dp-1,-be,-al,py+1,0 if cc else qu+1,na,ne,nn)
  if s>bs:bs=s;bm=mv;bc=cc
  if s>al:al=s
  if al>=be:
   if cc==0 and not(mv>>10)&1:K[py]=mv;H[mv&1023]+=dp*dp+1
   break
 ss=bs+py*((bs>99872)-(bs<-99872))
 T[ky]=(dp,ss,0 if a0<bs<be else 1 if bs>=be else 2,bm,bc)
 return bs
def Q(p,lg):
 global K,H
 z=p.split();b=w=k=a=ev=n=0
 for i,ch in enumerate(z[0]):
  if ch in"bB":b|=1<<i
  if ch in"wW":w|=1<<i
  if ch in"BW":k|=1<<i
  if ch!=".":
   sg=1 if ch in"bB" else-1;j=i if sg>0 else 31-i;h=ch in"BW"
   a+=sg*(130 if h else 100);ev+=sg*A[j+32*h];n+=1
 e=0 if z[1]=="b" else 1;qu=int(z[2]);rt=[]
 for s in lg:
  ix=[(ord(s[i+1])-49)*4+((ord(s[i])-97)>>1) for i in range(0,len(s),2)]
  fr,to=ix[0],ix[-1];cc=0
  for x,y in zip(ix,ix[1:]):
   if abs((y>>2)-(x>>2))==2:cc|=1<<((x+y+((x>>2)&1))//2)
  g=(k>>fr)&1;cr=not g and((C[e]>>to)&1)
  rt.append((fr|(to<<5)|(cr<<10),cc,s))
 if len(rt)==1:return rt[0][2]
 T.clear();K=[0]*128;H=[0]*1024;od=list(range(len(rt)));bi=od[0];bs=0
 for d in range(1,65):
  N[0]=0;L[0]=10**9 if d==1 else D;al=-100001;sc=[]
  try:
   for i in od:
    mv,cc,_=rt[i]
    nb,nw,nk,na,ne,nn=W(b,w,k,e,mv,cc,a,ev,n)
    s=-F(nb,nw,nk,e^1,d-1,-100001,-al,1,0 if cc else qu+1,na,ne,nn)
    sc.append((s,i))
    if s>al:al=s
  except EOFError:break
  sc.sort(key=lambda x:-x[0]);od=[i for _,i in sc];bi=od[0];bs=sc[0][0]
 return rt[bi][2]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":Q(g["position"],g["legal_moves"])})
