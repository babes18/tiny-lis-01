import os,bisect as b
L=os.listdir('/input')[0]
r=open('/input/'+L).readline
for _ in' '*int(r()):
 r();d=[]
 for x in map(int,r().split()):j=b.bisect_left(d,x);d[j:j+1]=x,
 print(len(d),file=open('/output/'+L[:-2]+'out','a'))
