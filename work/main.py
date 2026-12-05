import json,os,sys,urllib.request,urllib.error
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as f:return json.load(f)
 except urllib.error.HTTPError as e:sys.exit(e.read().decode())
F="abcdefgh"
def ix(s):return (int(s[1])-1)*4+F.index(s[0])//2
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;l=[]
 for a in(-1,1):
  for b in(-1,1):
   if 0<=r+a<8 and 0<=f+b<8:l.append((r+a)*4+(f+b)//2)
 N.append(l)
def fw(s,r):return r+1 if s=='b' else r-1
def cap(bd,i,s,kg,path):
 o=[]
 r1=i//4
 for j in N[i]:
  t=bd[j]
  if t=='.' or t.lower()==s:continue
  r2=j//4
  if not kg and r2!=fw(s,r1):continue
  f1=(i%4)*2+r1%2;f2=(j%4)*2+r2%2
  r3=r2*2-r1;f3=f2*2-f1
  if not(0<=r3<8 and 0<=f3<8):continue
  k=r3*4+f3//2
  if bd[k]!='.':continue
  b2=bd[:];b2[i]='.';b2[j]='.'
  cr=not kg and r3==(7 if s=='b' else 0)
  b2[k]=('B' if s=='b' else 'W') if(kg or cr) else s
  np=path+[k]
  if cr:o.append(np)
  else:
   q=cap(b2,k,s,kg,np)
   o+=q if q else [np]
 return o
def mv(bd,s):
 c=[];m=[]
 for i,x in enumerate(bd):
  if x=='.' or x.lower()!=s:continue
  kg=x.isupper()
  q=cap(bd,i,s,kg,[i])
  if q:c+=q;continue
  r=i//4
  for j in N[i]:
   if bd[j]!='.':continue
   if not kg and j//4!=fw(s,r):continue
   m.append([i,j])
 return c or m
def ap(bd,p):
 b=bd[:];c=b[p[0]];b[p[0]]='.';i=p[0]
 for j in p[1:]:
  if abs(j//4-i//4)>1:
   r1=i//4;f1=(i%4)*2+r1%2;r2=j//4;f2=(j%4)*2+r2%2
   b[((r1+r2)//2)*4+((f1+f2)//2)//2]='.'
  i=j
 e=p[-1];r=e//4
 if c=='b' and r==7:c='B'
 if c=='w' and r==0:c='W'
 b[e]=c
 return b
def ev(bd):
 v=0
 for i,c in enumerate(bd):
  if c=='.':continue
  r=i//4
  if c=='b':v+=100+r*3
  elif c=='B':v+=135
  elif c=='w':v-=100+(7-r)*3
  else:v-=135
 return v
ND=[0]
CAP=60000
def ab(bd,s,d,a,b):
 ND[0]+=1
 m=mv(bd,s)
 if not m:return -9000-d
 if d<1 or ND[0]>CAP:return ev(bd) if s=='b' else -ev(bd)
 bs=-99999
 for p in m:
  v=-ab(ap(bd,p),'w' if s=='b' else 'b',d-1,-b,-a)
  if v>bs:bs=v
  if bs>a:a=bs
  if a>=b:break
 return bs
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();bd=list(ps[0]);s=ps[1]
  lm=g["legal_moves"]
  if len(lm)==1:ch=lm[0]
  else:
   ch=lm[0]
   for d in(2,3,4,5,6,7,8):
    ND[0]=0;cur=None;cv=-1e9
    for m in lm:
     p=[ix(m[i:i+2]) for i in range(0,len(m),2)]
     v=-ab(ap(bd,p),'w' if s=='b' else 'b',d-1,-1e9,1e9)
     if v>cv:cv=v;cur=m
     if ND[0]>CAP:break
    if cur:ch=cur
    if ND[0]>CAP:break
  g=P("/move",{"game":g["game"],"move":ch})
 print(f"game {g['game']}: {g.get('outcome')} vs {g.get('opponent_name')}",file=sys.stderr)
print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L",file=sys.stderr)
