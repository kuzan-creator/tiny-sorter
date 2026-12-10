import os
n=os.listdir('/input')[0]
d=sorted(open('/input/'+n,'br').read().split(b'\n'))[1:]
open('/output/'+n[:-2]+'out','bw').write(b'\n'.join(d+[b'']))