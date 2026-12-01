import os,sys,urllib.request,urllib.error,json as J
E=os.environ['MAKEFUN_ENV_URL']
V={'.':0,'b':1,'B':2,'w':-1,'W':-2}
N=32
D=((-1,-1),(-1,1),(1,-1),(1,1))
def P(t):
 b=[0]*32
 for i,c in enumerate(t.split()[0]):b[i]=V[c]
 return b
def G(p):
 return [i for i in range(32) if p[i]>0]
def fu(p):
 o=[]
 for i in range(32):
  if p[i]<0:
   fs=i%4;dr=1 if fs<2 else -1
   for df in (-1,1):
    nf=fs+df;nr=i//4+dr
    if 0<=nf<8 and 1<=nr<=8:
     ni=nf+nr
     if ni%2==1:o.append(nr*4+nf//2)
 return o
def jp(p,i,c):
 f=i%4;dr=1 if i<16 else -1
 o=[]
 for df in (-1,1):
  nf=f+df;mr=i//4+dr;er=i//4+dr+1
  if 0<=nf<8 and 1<=mr<=8 and 1<=er<=8:
   mid=nf+mr
   if mid%2==1:midr=mr-1;midn=mid//2
   else:midr=mr-1;midn=(mid-1)//2
   end=nf+er
   if end%2==1:endr=er-1;endn=end//2
   else:endr=er-1;endn=(end-1)//2
   if p[mid]==-c and p[midn*4+midn-1+endn]==0:
    o.append(nr*4+nf//2)
 return o
def mg(p,B):
 for i in G(p):
  if p[i]>0:
   for d in D:
    nf=i+d[0];nr=i//4+d[1]
    if 0<=nf<8 and 1<=nr<=8:
     ni=nf+nr
     if ni%2==1:
      if B[nr*4+nf//2]==0:
       B[nr*4+nf//2]=-p[i];B[i]=-p[i]*3;return B
   for q in jp(p,i,p[i]):
    B=p[:];B[q]=-p[i];B[i]=-p[i]*3
    if B:
     for q2 in jp(B,q,-p[i]):
      if B[q2]==0:B[q2]=-p[i];B[q]=-p[i]*3;B[i]=-p[i]*3;return B
 return B
def mnm(p):
 return sum(p[i] for i in range(32) if p[i]>0)
def nega(alpha,beta,depth,p,n):
 if depth<=0:return mnm(p)*n
 o=[]
 for i in G(p):
  if p[i]>0:
   for d in D:
    nf=i+d[0];nr=i//4+d[1]
    if 0<=nf<8 and 1<=nr<=8:
     ni=nf+nr
     if ni%2==1:
      if p[ni*4+nf//2]==0:
       B=p[:];B[ni*4+nf//2]=-p[i];B[i]=-p[i]*3
       o.append(-nega(-beta,-alpha,depth-1,B,-n))
 if o:
  bv=min(o);return max(bv,alpha) if n==1 else min(bv,beta)
 bv=0
 for i in range(32):
  if p[i]<0:
   fs=i%4;dr=1 if i<16 else -1
   for df in (-1,1):
    nr=i//4+dr
    if 0<=nf<8 and 1<=nr<=8:
     ni=nf+nr
     if ni%2==1:
      if p[ni*4+nf//2]==0:
       B=p[:];B[ni*4+nf//2]=-p[i];B[i]=-p[i]*3
       o.append(-nega(-beta,-alpha,depth-1,B,-n))
 if o:return max(min(o,beta) if n==1 else max(o,alpha),alpha) if False else (max(o) if n==1 else min(o))
 return 0
def best(s,d,n):
 for i in G(s):
  if s[i]>0:
   for d in D:
    nf=i+d[0];nr=i//4+d[1]
    if 0<=nf<8 and 1<=nr<=8:
     ni=nf+nr
     if ni%2==1:
      if s[ni*4+nf//2]==0:return nr*4+nf//2
 return fu(s)[0] if fu(s) else None
def main():
 r=urllib.request.urlopen(E+'/game').read().decode()
 J.loads(r)
 s=P(r)
 c=0
 while 1:
  t=urllib.request.urlopen(E+'/move',data=J.dumps({"game":1,"move":best(s,t%2)}).encode(),timeout=10).read().decode()
  r=J.loads(t)
  if r['status']=='over':break
  s=P(r['position'])
  c+=1
  if c>=100:break
