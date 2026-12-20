import re,glob
q,=glob.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d+)ms',open(q).read()))),file=open(f'/output/{q[7:-2]}out','w'))