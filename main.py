import json,os,urllib.request as u
B=8000;C=12;I=10**9;M=100000
D=((1,1),(-1,1),(1,-1),(-1,-1))
TT={};KL=[[0,0] for _ in range(128)];N=0
class O(Exception):pass
def ev(b,s):
 t=0;n=0;g=0;h=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=i%4*2+r%2;v=100 if p&1 else 130
   if p&1:
    v+=r*6 if p==1 else(7-r)*6
    if p==1 and r==0:g=1
    if p==3 and r==7:h=1
   else:v+=6-abs(f-3)-abs(r-3)
   t+=v if p<3 else-v
 t+=6*(g-h)
 t=t*(48-n)//24
 return t if s==0 else-t
def jm(b,i,p,pa,out):
 f=i%4*2+(i//4)%2;r=i//4;fd=0
 for df,dr in D:
  if p&1 and dr!=2-p:continue
  f2,r2=f+df,r+dr;f3,r3=f+2*df,r+2*dr
  if 0<=f3<8 and 0<=r3<8:
   j=r2*4+f2//2;l=r3*4+f3//2;q=b[j]
   if q and(q-1)//2!=(p-1)//2 and not b[l]:
    fd=1;n=b[:];n[i]=0;n[j]=0;n[l]=p
    if(p==1 and r3==7)or(p==3 and r3==0):out.append(pa+[l])
    else:jm(n,l,p,pa+[l],out)
 if not fd and len(pa)>1:out.append(pa)
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:jm(b,i,p,[i],c)
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   f=i%4*2+(i//4)%2;r=i//4
   for df,dr in D:
    if p&1 and dr!=2-p:continue
    f2,r2=f+df,r+dr
    if 0<=f2<8 and 0<=r2<8:
     t=r2*4+f2//2
     if not b[t]:q.append([i,t])
 return q
def ap(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(c//4-a//4)==2:
   fa=a%4*2+(a//4)%2;ra=a//4;fc=c%4*2+(c//4)%2;rc=c//4
   n[(ra+rc)//2*4+(fa+fc)//4]=0
 r=m[-1]//4
 if p==1 and r==7:p=2
 if p==3 and r==0:p=4
 n[m[-1]]=p
 return n
def od(ms,b,tt,pl):
 def k(m):
  v=0
  if tt and m==tt:v+=100000
  a=m[0];c=m[1]
  if abs(c//4-a//4)==2:
   v+=1000+20*len(m)
   fa=a%4*2+(a//4)%2;ra=a//4;fc=c%4*2+(c//4)%2;rc=c//4
   q=b[(ra+rc)//2*4+(fa+fc)//4]
   v+=130 if q%2==0 else 100
  p=b[a];r=m[-1]//4
  if(p==1 and r==7)or(p==3 and r==0):v+=500
  kl=KL[pl]
  if kl[0]==m or kl[1]==m:v+=300
  return-v
 return sorted(ms,key=k)
def qs(b,s,a,be,pl):
 global N;N+=1
 if N>B:raise O
 ms=gn(b,s)
 if not ms:return-M+pl
 if abs(ms[0][1]//4-ms[0][0]//4)!=2:return ev(b,s)
 for m in od(ms,b,None,pl):
  sc=-qs(ap(b,m),1-s,-be,-a,pl+1)
  if sc>=be:return sc
  if sc>a:a=sc
 return a
def sr(b,s,d,a,be,pl):
 global N;N+=1
 if N>B:raise O
 if d<=0:return qs(b,s,a,be,pl)
 ms=gn(b,s)
 if not ms:return-M+pl
 ky=(bytes(b),s,d);t=TT.get(ky);tt=None;ao=a
 if t:
  sc,bm,fl=t
  if fl==0:return sc
  if fl==1 and sc>=be:return sc
  if fl==2 and sc<=a:return sc
  tt=bm
 bs=-I;bm=None
 for m in od(ms,b,tt,pl):
  sc=-sr(ap(b,m),1-s,d-1,-be,-a,pl+1)
  if sc>bs:bs=sc;bm=m
  if sc>a:a=sc
  if a>=be:
   if abs(m[1]//4-m[0]//4)!=2 and pl<64:
    KL[pl][1]=KL[pl][0];KL[pl][0]=m
   break
 TT[ky]=(bs,bm,1 if bs>=be else 2 if bs<=ao else 0)
 return bs
def rt(b,s,d,pv):
 ms=od(gn(b,s),b,pv,0)
 bs=-I;bv=ms[0];a=-I
 for m in ms:
  sc=-sr(ap(b,m),1-s,d-1,-I,-a,1)
  if sc>bs:bs=sc;bv=m
  if sc>a:a=sc
 return bs,bv
def best(b,s):
 ms=od(gn(b,s),b,None,0)
 if len(ms)==1:return ms[0]
 global N;N=0
 if len(TT)>100000:TT.clear()
 bv=ms[0]
 for d in range(1,C+1):
  try:sc,bv=rt(b,s,d,bv)
  except O:break
 return bv
def nm(i):
 return chr(97+i%4*2+(i//4)%2)+str(i//4+1)
def ps(st):
 q=st.split();mp={'.':0,'b':1,'B':2,'w':3,'W':4}
 return[mp[c] for c in q[0]],0 if q[1]=='b' else 1
if __name__=='__main__':
 U=os.environ.get('MAKEFUN_ENV_URL','')
 def po(p,o):
  r=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
  return json.loads(u.urlopen(r).read())
 while True:
  g=po('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   b,s=ps(g['position'])
   mv=''.join(nm(i) for i in best(b,s))
   try:g=po('/move',{'game':g['game'],'move':mv})
   except Exception:
    ok=0
    for lm in g.get('legal_moves',[]):
     try:g=po('/move',{'game':g['game'],'move':lm});ok=1;break
     except Exception:pass
    if not ok:break
