# banners/pg2.webp: multi-volume page banner = pg1 artwork with the ring replaced by a cream RECTANGLE (owner 28-11-2026)
from PIL import Image, ImageDraw
S=4
import cv2,numpy as np
im=Image.open('banners/pg1.webp').convert('RGBA');W,H=im.size
a=np.array(im);rgb=cv2.cvtColor(a[:,:,:3],cv2.COLOR_RGB2BGR)
m=np.zeros((H,W),np.uint8);cv2.circle(m,(298,101),90,255,-1)
rgb=cv2.inpaint(rgb,m,9,cv2.INPAINT_TELEA)
a[:,:,:3]=cv2.cvtColor(rgb,cv2.COLOR_BGR2RGB);im=Image.fromarray(a)
# clean the ring area: repaint the middle with the same artwork is not possible, so draw the panel over it (panel is larger than the ring)
big=im.resize((W*S,H*S),Image.LANCZOS)
d=ImageDraw.Draw(big)
cx,cy=W*S//2,H*S//2
hw,hh=135*S,70*S
def rr(b,r,fill):d.rounded_rectangle(b,r,fill=fill)
rr((cx-hw-8*S,cy-hh-8*S,cx+hw+8*S,cy+hh+8*S),18*S,(120,86,16,255))   # outer dark gold edge
rr((cx-hw-5*S,cy-hh-5*S,cx+hw+5*S,cy+hh+5*S),16*S,(214,168,60,255))   # gold
rr((cx-hw-1*S,cy-hh-1*S,cx+hw+1*S,cy+hh+1*S),13*S,(150,108,24,255))
rr((cx-hw,cy-hh,cx+hw,cy+hh),12*S,(255,250,236,255))                   # cream
out=big.resize((W,H),Image.LANCZOS)
out.save('banners/pg2.webp',quality=92,method=6)
print(out.size,cx/S,cy/S)
