import os,bisect as B
L=os.listdir('/input')[0]
f=open('/input/'+L)
for _ in' '*int(next(f)):
 next(f);d=[]
 for x in map(int,next(f).split()):j=B.bisect_left(d,x);d[j:j+1]=x,
 print(len(d),file=open('/output/'+L[:-2]+'out','a'))
