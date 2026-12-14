from glob import*
from bisect import*
f,=glob("/input/*")
o=open(f.replace("in","out"),"w")
for s in list(open(f))[2::2]:
 t=[]
 for x in map(int,s.split()):
  i=bisect_left(t,x);t[i:i+1]=[x]
 print(len(t),file=o)
