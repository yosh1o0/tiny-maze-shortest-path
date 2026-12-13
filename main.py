import sys,glob
p=glob.glob('/input/*.in')
t=iter((open(p[0])if p else sys.stdin).read().split());o=[]
for _ in range(int(next(t))):
 r,c=int(next(t)),int(next(t));g=[next(t)for _ in range(r)]
 s=[(i,g[i].find('S'))for i in range(r)if'S'in g[i]][0]
 q=[s];v={s:0};a=-1;i=0
 while i<len(q):
  x,y=q[i];i+=1
  if g[x][y]=='E':a=v[x,y];break
  for dx,dy in(1,0),(-1,0),(0,1),(0,-1):
   n=x+dx,y+dy
   if 0<=n[0]<r and 0<=n[1]<c and g[n[0]][n[1]]!='#'and n not in v:v[n]=v[x,y]+1;q.append(n)
 o+=str(a),
r='\n'.join(o)+'\n'
if p:open('/output/'+p[0].split('/')[-1][:-3]+'.out','w').write(r)
else:sys.stdout.write(r)
