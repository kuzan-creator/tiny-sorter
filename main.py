import os
n=os.listdir(os.getenv('MAKEFUN_INPUT_DIR'))[0]
d=sorted(open(os.getenv('MAKEFUN_INPUT_DIR')+'/'+n,'rb').read().split(b'\n'))[1:]
open(os.getenv('MAKEFUN_OUTPUT_DIR')+'/'+n[:-2]+'out','wb').write(b'\n'.join(d+[b'']))