import os
n=os.listdir('/input')[0]
d=sorted(open('/input/'+n,'rb').read().split(b'\n'))[1:]
open('/output/'+n[:-2]+'out','wb').write(b'\n'.join(d+[b'']))