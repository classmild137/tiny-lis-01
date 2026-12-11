import os,bisect as b
p='/input/'
f=os.listdir(p)[0]
d=[*map(int,open(p+f).read().split())]
w=open(f'/output/{f[:-2]}out','w')
d=d[1:]
while d:
 n,*d=d;t=[]
 for x in d[:n]:t[(j:=b.bisect_left(t,x)):j+1]=x,
 d=d[n:];print(len(t),file=w)
