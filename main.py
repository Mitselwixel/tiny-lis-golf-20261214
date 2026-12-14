import bisect,glob
f,=glob.glob('/input/*')
o=open(f'/out{f[3:-2]}out','w')
for s in[*open(f)][2::2]:
 t=[]
 for x in map(int,s.split()):t[(i:=bisect.bisect(t,x)):i+1]=x+1,
 print(len(t),file=o)