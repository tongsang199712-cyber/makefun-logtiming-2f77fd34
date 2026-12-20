import os,re
E=os.getenv
i,o=E('MAKEFUN_INPUT_DIR'),E('MAKEFUN_OUTPUT_DIR')
f,=os.listdir(i)
print(sum(map(int,re.findall('took=(\d+)ms',open(i+'/'+f).read()))),file=open(o+'/'+f[:-2]+'out','w'))