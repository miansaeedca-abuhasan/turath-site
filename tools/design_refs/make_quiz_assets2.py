# 28-11-2026 (owner: «بینر کٹے ہوئے، دائرے گھٹیا»): the owner's OWN artwork, cut COMPLETELY (nothing cropped through a border):
#   banners/qpill.webp  = his green «سوال نمبر» pill: top half of the pill mirrored down (the pill is symmetric; in his picture its lower edge is fused with the frame line), text columns left out
#   banners/qring.webp  = his colourful ring (circle fitted to the gold outline, letter removed)
#   banners/qopt1-4.webp = his answer bars, rows cut with a margin so the top/bottom gold borders are whole
# usage (site root): python3 tools/design_refs/make_quiz_assets2.py
import cv2,numpy as np
from PIL import Image
R1=cv2.imread('tools/design_refs/quiz_ref1.png');R2=cv2.imread('tools/design_refs/quiz_ref2.png')
def goldmask(bgr):
    hsv=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV)
    return ((hsv[:,:,0]>=12)&(hsv[:,:,0]<=38)&(hsv[:,:,1]>80)&(hsv[:,:,2]>110)).astype(np.uint8)
def outside_alpha(bgr,seeds=None,close=7):
    h,w=bgr.shape[:2];g=cv2.morphologyEx(goldmask(bgr),cv2.MORPH_CLOSE,np.ones((close,close),np.uint8))
    free=(1-g).astype(np.uint8);m=np.zeros((h+2,w+2),np.uint8)
    for (x,y) in seeds or [(0,0),(w-1,0),(0,h-1),(w-1,h-1)]:
        if free[y,x]:cv2.floodFill(free.copy(),m,(x,y),2,0,0,cv2.FLOODFILL_MASK_ONLY|(255<<8)|4)
    out=(m[1:-1,1:-1]>0).astype(np.uint8)*255
    return cv2.GaussianBlur(255-out,(3,3),0)
def save(bgr,a,name,scale=1.0):
    im=Image.fromarray(np.dstack([cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB),a]),'RGBA')
    if scale!=1:im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
    im.save('banners/'+name,quality=95,method=6);print(name,im.size)
# ---------------- pill: rows 12..64 (top half, axis y=64.5) mirrored
top=R1[9:65,:]
full=np.vstack([top,top[::-1]])           # 106 rows, symmetric
L=full[:,405:492];M=full[:,496:514];Rr=L[:,::-1]   # right end = mirror of the left end (pill is symmetric; avoids a lighting seam)
pill=np.hstack([L,M,Rr])
# seed the flood fill on the outer columns/rows only (inside is closed by the gold outline)
h,w=pill.shape[:2]
seeds=[(x,0) for x in range(w)]+[(x,h-1) for x in range(w)]+[(0,y) for y in range(h)]+[(w-1,y) for y in range(h)]
a=outside_alpha(pill,seeds)
# the middle slice repeats: make sure its top/bottom rows are the gold border (alpha full) – it is, border rows are inside
save(pill,a,'qpill.webp')
print('pill slices: left',L.shape[1],'mid',M.shape[1],'right',Rr.shape[1],'height',h)
# ---------------- ring from ref2: measured ellipse (centre 1185,364; semi-axes 108.3 x 98.9), then made square (a circle)
ex,ey,ea,eb=1185.0,363.9,108.3,98.9
x0,y0=int(ex-ea)-3,int(ey-eb)-3;x1,y1=int(ex+ea)+4,int(ey+eb)+4
ring=R2[y0:y1,x0:x1].copy();H,W=ring.shape[:2]
yy,xx=np.mgrid[:H,:W];dn=np.hypot((xx-(ex-x0))/ea,(yy-(ey-y0))/eb)
g=cv2.cvtColor(ring,cv2.COLOR_BGR2GRAY)
inner=(dn<0.58)&(g<160)
inner=cv2.dilate(inner.astype(np.uint8)*255,np.ones((9,9),np.uint8))
ring=cv2.inpaint(ring,inner,9,cv2.INPAINT_TELEA)
al=np.clip((1-dn)*ea*255/1.5-0.5*255/1.5,0,255).astype(np.uint8)
ring=cv2.resize(ring,(224,224),interpolation=cv2.INTER_AREA);al=cv2.resize(al,(224,224),interpolation=cv2.INTER_AREA)
save(ring,al,'qring.webp',1.0)
dbg=R2.copy();cv2.ellipse(dbg,(int(ex),int(ey)),(int(ea),int(eb)),0,0,360,(0,0,255),1);cv2.imwrite('/tmp/ring_dbg.png',dbg[240:500,1050:1320])
# ---------------- answer bars: whole rows with a margin
rows=[363,551,740,931]       # top gold border starts here (measured on col 600-700: 363,551,740,931)
for i,y in enumerate(rows,1):
    seg=R1[y-8:y+174,:]
    cap=seg[:,88:330];body=seg[:,500:524];end=seg[:,520:544]
    img=np.hstack([cap,body,end]);hh,ww=img.shape[:2]
    al=outside_alpha(img,[(x,0) for x in range(ww)]+[(x,hh-1) for x in range(ww)]+[(0,y) for y in range(hh)]+[(ww-1,y) for y in range(hh)])
    save(img,al,'qopt%d.webp'%i,0.8)
