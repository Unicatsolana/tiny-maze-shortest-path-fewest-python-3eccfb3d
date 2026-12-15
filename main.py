import os
f,=os.listdir('/input')
t=open('/input/'+f).read().split()
o='';i=1
while t[i:]:
 a=t[i+2:(i:=i+int(t[i])+2)];w=len(a[0])+1;g='#'*w+'#'.join(a)+'#'*w;q=[g.find('S')];d=[0]*99999
 for x in q:
  for j in x-1,x+1,x-w,x+w:
   if(g[j]!='#')>d[j]:d[j]=d[x]+1;q+=j,
 o+=f"{d[g.find('E')]or-1}\n"
open('/output/'+f[:-2]+'out','w').write(o)