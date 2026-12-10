import os,bisect as B
L=os.listdir('/input')[0]
m=map(int,open('/input/'+L).read().split())
for _ in' '*next(m):
 d=[]
 for _ in' '*next(m):j=B.bisect_left(d,x:=next(m));d[j:j+1]=x,
 print(len(d),file=open('/output/'+L[:-2]+'out','a'))
