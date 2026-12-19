from sheet import sheet
from pathlib import Path
import sys
def collage(keys,name='edit',left=True,w=512,ncol=3,nrow=4):
 paths=['work/design/'+k+'.jpg' for k in keys]
 sheet(paths,name,(0,135,1280,853) if left else None,w,ncol,nrow)
if __name__=='__main__':collage(sys.argv[2:],sys.argv[1])
