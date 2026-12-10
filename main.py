import os,bisect
f=os.listdir("/input")[0]
a=[*map(int,open("/input/"+f).read().split())]
p=1
r=[]
for _ in range(a[0]):
 t=[]
 for x in a[p+1:p+1+a[p]]:
  i=bisect.bisect_left(t,x)
  t[i:i+1]=[x]
 p+=a[p]+1
 r+=str(len(t)),
open("/output/"+f[:-3]+".out","w").write("\n".join(r))
