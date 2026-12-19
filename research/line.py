from compare import *
def panel1(tt,name,rect=(351,120,636,422),cols=4,width=286,gain=2.4,src=B):
 x0,y0,x1,y1=rect;c=cap(src);h=round(width*(y1-y0)/(x1-x0));board=np.full((math.ceil(len(tt)/cols)*(h+18),cols*width,3),15,np.uint8)
 g=np.minimum(np.round(255*(np.arange(256)/255)**(1/gain)),255).astype('uint8')
 for i,t in enumerate(tt):
  c.set(1,round(t));ok,fr=c.read();fr=fr[y0:y1,x0:x1];fr=cv2.LUT(fr,g)
  y=i//cols*(h+18);x=i%cols*width
  board[y:y+h,x:x+width]=cv2.resize(fr,(width,h),interpolation=cv2.INTER_LANCZOS4)
  cv2.putText(board,str(t)+'   '+str(round(t/c.get(5),3)),(x+5,y+h+14),0,.45,(180,230,255),1,cv2.LINE_AA)
 cv2.imwrite('research/frames/'+name+'.jpg',board,[1,96]);c.release()
if __name__=='__main__':
 panel1([5043,5050,5055,5066,5074,5081,5098,5107,5118,5123,5125,5132,5139,5140,5142,5146],'whipa',(402,171,628,477),4,244)
 panel1([5146,5155,5166,5172,5179,5186,5190,5196,5202,5207,5212,5219],'whipb',(397,119,648,418),4,298)
 panel1([6172,6181,6186,6194,6202,6206,6212,6216],'whipc',(960,340,1380,837),4,281,2.2,A)
