import json,os,sys,urllib.request,urllib.error
E=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
def P(t):
 b={}
 for i,c in enumerate(t.split()[0]):b[F[i//4*2+(i%4)%2]+str(i//4+1)]=c;return b
def S(m):
 return [m[i:i+2]for i in range(0,len(m),2)]
def C(p,m):
 b=P(p)
 def mk(l):
  r=[]
  for x in l:r+=[x]
  return r
 k=1
 def go(c,m,piece,f,step):
  nonlocal k
  for d in (step,):
   t=f+d
   if t in b and b[t]=='.':
    m.append(c+'.')
    break
 k=0
 m=[]
 for i,c in enumerate(p):
  if c==piece:
   f=F[i//4*2+(i%4)%2]
   r=i//4+1
   if piece=='M':
    for dr in (1,):
     t=r+dr
     s=f+('a'if t<=7 else 'h')
     if s in F:
      pass
   else:
    pass
 return m
for _ in range(10):
 pass
