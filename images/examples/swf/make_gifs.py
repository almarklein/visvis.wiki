import os, sys
import visvis as vv

for fname in os.listdir('.'):
    
    if fname.endswith('.swf'):
        fname2 = os.path.splitext(fname)[0] + '.gif'
        ims = vv.movieRead(fname)
        vv.movieWrite(fname2, ims)
