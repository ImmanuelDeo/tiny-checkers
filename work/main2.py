import json,os,sys,urllib.request,urllib.error
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as f:return json.load(f)
 except urllib.error.HTTPError as e:sys.exit(e.read().decode())
F="abcdefgh"
def ix(s):return (int(s[1])-1)*4+F.index(s[0])//2
N=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 n=[];j=[]
 for a in(-1,1):
  for b in(-1,1):
   r1,f1=r+a,f+b
   if 0<=r1<8 and 0<=f1<8:n.append(r1*4+f1//2)
   r2,f2=r+2*a,f+2*b
   if 0<=r2<8 and 0<=f2<8:j.append((r1*4+f1//2,r2*4+f2//2))
 N.append(n);J.append(j)
FB=[[x for x in N[i] if x//4-i//4==1] for i in range(32)]
FW=[[x for x in N[i] if x//4-i//4==-1] for i in range(32)]
CB=[[(m,x) for m,x in J[i] if m//4-i//4==1] for i in range(32)]
CW=[[(m,x) for m,x in J[i] if m//4-i//4==-1] for i in range(32)]
def caps(bd,i,c,k,path):
 o=[]
 for m,x in (J[i] if k else (CB[i] if c=='b' else CW[i])):
  if bd[m]=='.' or bd[m].lower()==c or bd[x]!='.':continue
  b2=bd[:];b2[i]='.';b2[m]='.'
  cr=not k and x//4==(7 if c=='b' else 0)
  b2[x]=('B' if c=='b' else 'W') if(k or cr) else c
  if cr:o.append(path+[x])
  else:
   q=caps(b2,x,c,k,path+[x])
   o+=q if q else [path+[x]]
 return o
def gen(bd,c):
 cap=[];mv=[]
 for i in range(32):
  x=bd[i]
  if x=='.' or x.lower()!=c:continue
  k=x.isupper()
  q=caps(bd,i,c,k,[i])
  if q:cap+=q;continue
  for j in (N[i] if k else (FB[i] if c=='b' else FW[i])):
   if bd[j]=='.':mv.append([i,j])
 return cap or mv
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
AD=[0,3,6,10,15,21,28,0]
def ev(bd):
 v=0
 for i,x in enumerate(bd):
  if x=='.':continue
  r=i//4
  if x=='b':v+=100+AD[r]+(6 if r==0 else 0)
  elif x=='B':v+=165
  elif x=='w':v-=100+AD[7-r]+(6 if r==7 else 0)
  else:v-=165
 return v
TT={}
ND=[0]
CAP=300000
def ab(bd,c,d,a,b,ply):
 ND[0]+=1
 if ND[0]>CAP:return ev(bd) if c=='b' else -ev(bd)
 k=(tuple(bd),c,d)
 if k in TT:return TT[k]
 m=gen(bd,c)
 if not m:return -9000+ply
 if d<1:
  v=ev(bd) if c=='b' else -ev(bd)
  TT[k]=v
  return v
 m.sort(key=len,reverse=True)
 bs=-99999
 for p in m:
  v=-ab(ap(bd,p),'w' if c=='b' else 'b',d-1,-b,-a,ply+1)
  if v>bs:bs=v
  if bs>a:a=bs
  if a>=b:break
 if len(TT)>120000:TT.clear()
 TT[k]=bs
 return bs
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();bd=list(ps[0]);c=ps[1]
  lm=g["legal_moves"]
  if len(lm)==1:ch=lm[0]
  else:
   ch=lm[0];bs=-1e9
   for d in range(2,22,2):
    ND[0]=0;cur=None;cv=-1e9
    for m in sorted(lm,key=len,reverse=True):
     p=[ix(m[i:i+2]) for i in range(0,len(m),2)]
     v=-ab(ap(bd,p),'w' if c=='b' else 'b',d-1,-1e9,1e9,1)
     if v>cv:cv=v;cur=m
     if ND[0]>CAP:break
    if cur:ch=cur;bs=cv
    if ND[0]>CAP or abs(bs)>8000:break
  g=P("/move",{"game":g["game"],"move":ch})
 print(f"game {g['game']}: {g.get('outcome')} vs {g.get('opponent_name')}",file=sys.stderr)
print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L",file=sys.stderr)
