# banners/q*.webp: quiz design assets cut from the owner's two pictures of 28-11-2026 (quiz_ref1.png = question box + answer bars, quiz_ref2.png = coloured rings)
# usage (from the site root): python3 tools/design_refs/make_quiz_assets.py
import cv2,numpy as np
from PIL import Image
R1=cv2.imread('tools/design_refs/quiz_ref1.png');R2=cv2.imread('tools/design_refs/quiz_ref2.png')
def outside_alpha(bgr,tol=0,seed_pts=None):
    """alpha = 0 outside the gold outline: the gold line is sealed (closing) and the outside is flood-filled from the corners"""
    h,w=bgr.shape[:2];hsv=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV)
    gold=((hsv[:,:,0]>=12)&(hsv[:,:,0]<=38)&(hsv[:,:,1]>80)&(hsv[:,:,2]>110)).astype(np.uint8)
    gold=cv2.morphologyEx(gold,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    free=(1-gold).astype(np.uint8)
    m=np.zeros((h+2,w+2),np.uint8)
    for (x,y) in seed_pts or [(0,0),(w-1,0),(0,h-1),(w-1,h-1)]:
        if free[y,x]:cv2.floodFill(free.copy(),m,(x,y),2,0,0,cv2.FLOODFILL_MASK_ONLY|(255<<8)|4)
    out=(m[1:-1,1:-1]>0).astype(np.uint8)*255
    a=255-out;a=cv2.GaussianBlur(a,(3,3),0)
    return a
def save(bgr,a,name,scale=1.0):
    im=Image.fromarray(np.dstack([cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB),a]),'RGBA')
    if scale!=1:im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
    im.save('banners/'+name,quality=92,method=6);print(name,im.size)
# ---- ring (from the bottom ring of ref2): circle mask, letter removed
cx,cy,r=1190,952,101
ring=R2[cy-r-2:cy+r+3,cx-r-2:cx+r+3].copy();H,W=ring.shape[:2]
g=cv2.cvtColor(ring,cv2.COLOR_BGR2GRAY);yy,xx=np.mgrid[:H,:W];d=np.hypot(xx-W/2,yy-H/2)
inner=(d<58)&(g<150)   # dark green letter inside the cream disc
inner=cv2.dilate(inner.astype(np.uint8)*255,np.ones((7,7),np.uint8))
ring=cv2.inpaint(ring,inner,7,cv2.INPAINT_TELEA)
a=np.clip((r+0.5-d)*255,0,255).astype(np.uint8)
save(ring,a,'qring.webp',0.8)
# ---- answer bars (4 colours of the left end), ring area cut off on the right
rows=[(365,527),(555,717),(745,907),(935,1097)]
ref=cv2.cvtColor(R1[rows[3][0]:rows[3][1],88:330],cv2.COLOR_BGR2GRAY).astype(np.float32)
def best(y0):
    bs=(1e18,0)
    for dy in range(-6,7):
        c=cv2.cvtColor(R1[y0+dy:y0+dy+162,88:330],cv2.COLOR_BGR2GRAY).astype(np.float32)
        e=float(np.abs(c[:,:60]-ref[:,:60]).mean())
        if e<bs[0]:bs=(e,dy)
    return bs[1]
rows=[(y0+best(y0),y0+best(y0)+162) if k<3 else (y0,y1) for k,(y0,y1) in enumerate(rows)]
print(rows)
for i,(y0,y1) in enumerate(rows,1):
    cap=R1[y0:y1,88:330];body=R1[y0:y1,500:524];end=R1[y0:y1,520:544]
    img=np.hstack([cap,body,end]);al=outside_alpha(img,12,[(0,0),(0,img.shape[0]-1),(img.shape[1]-1,0),(img.shape[1]-1,img.shape[0]-1)])
    save(img,al,'qopt%d.webp'%i,0.8)
# ---- question frame: the text is removed (inpainted) so the middle slice is clean
y0,y1=106,330
fr=R1[y0:y1,40:1272].copy();h,w=fr.shape[:2];cream=np.median(fr[60:70,300:320].reshape(-1,3),axis=0)
dist=np.abs(fr.astype(int)-cream.astype(int)).sum(axis=2)
mk=np.zeros((h,w),np.uint8);mk[28:h-28,50:w-50]=(dist[28:h-28,50:w-50]>45).astype(np.uint8)*255
mk=cv2.dilate(mk,np.ones((9,9),np.uint8));fr=cv2.inpaint(fr,mk,6,cv2.INPAINT_TELEA)
q=np.hstack([fr[:,:160],fr[:,960:980],fr[:,-160:]])
save(q,outside_alpha(q,12),'qbox.webp',0.8)
# ---- green pill: text removed
p=R1[6:99,410:900].copy();g=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY)
txt=((p[:,:,0]>135)&(np.arange(p.shape[1])[None,:]>60)&(np.arange(p.shape[1])[None,:]<430)).astype(np.uint8)*255
txt[:5,:]=0;txt[-5:,:]=0
txt=cv2.dilate(txt,np.ones((11,11),np.uint8))
# fill the text area with the green of its own row (median of the text-free pixels), then soften the seam
for y in range(p.shape[0]):
    ok=(txt[y,90:400]==0)
    if ok.sum()>10:
        mcol=np.median(p[y,90:400][ok],axis=0);row=p[y]
        sel=txt[y]>0;row[sel]=mcol
soft=cv2.GaussianBlur(p,(9,1),0);m3=cv2.GaussianBlur(txt,(11,11),0)[:,:,None]/255.0
p=(soft*m3+p*(1-m3)).astype(np.uint8)
pp=np.hstack([p[:,:120],p[:,235:255],p[:,-120:]]);save(pp,outside_alpha(pp,12),'qpill.webp',0.8)
