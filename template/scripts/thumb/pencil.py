"""Vẽ lại ảnh đã tách nền thành tranh chì màu (nét XDoG + màu phẳng + nét gạch chì + giấy).
Dùng: python scripts/thumb/pencil.py <cut.png> <ra.png> <chiều cao px>
Chiều cao = đúng chiều cao sẽ đặt trên thumbnail (nét chì giữ độ dày thật, không phóng to sau).
Tối/đậm quá: giảm hệ số 0.6 ở dòng line=1-.6*... hoặc gamma .8 cuối hàm."""
import sys, cv2, numpy as np
from PIL import Image
def strokes(h,w,angle,spacing,seed,length=40):
    r=np.random.default_rng(seed);t=np.zeros((h,w),np.float32)
    a=np.deg2rad(angle);dx,dy=np.cos(a),np.sin(a)
    n=int(h*w/(spacing*length)*1.6)
    xs=r.uniform(0,w,n);ys=r.uniform(0,h,n);ls=r.uniform(.5,1.2,n)*length;vs=r.uniform(.5,1,n)
    for x,y,l,v in zip(xs,ys,ls,vs):
        j=r.normal(0,.08)
        cv2.line(t,(int(x),int(y)),(int(x+(dx+j)*l),int(y+(dy+j)*l)),float(v),1,cv2.LINE_AA)
    return np.clip(t,0,1)
def xdog(g,s=1.0,k=1.6,p=20,eps=.5,phi=12):
    a=cv2.GaussianBlur(g,(0,0),s);b=cv2.GaussianBlur(g,(0,0),s*k)
    u=(1+p)*a-p*b
    return np.where(u>=eps,1,1+np.tanh(phi*(u-eps)))
def run(src,dst,H):
    o=Image.open(src);w0,h0=o.size;W=int(w0*H/h0);o=o.resize((W,H),Image.LANCZOS)
    o=np.asarray(o);rgb=o[...,:3].astype(np.float32)/255;a=o[...,3]
    h,w=a.shape
    g=cv2.cvtColor(o[...,:3],cv2.COLOR_RGB2GRAY).astype(np.float32)/255
    gs=cv2.cvtColor(cv2.bilateralFilter(cv2.bilateralFilter(o[...,:3],9,40,7),9,40,7),cv2.COLOR_RGB2GRAY).astype(np.float32)/255
    line=np.clip(xdog(gs,1.0,1.6,28,.62,6),0,1)
    line=1-.6*(1-line)
    line=cv2.GaussianBlur(line,(0,0),.6)
    # màu phẳng (giảm số sắc)
    col=cv2.bilateralFilter(o[...,:3],9,80,9)
    for _ in range(2): col=cv2.bilateralFilter(col,9,80,9)
    col=(np.round(col.astype(np.float32)/255*10)/10)
    hsv=cv2.cvtColor(col.astype(np.float32),cv2.COLOR_RGB2HSV);hsv[...,1]=np.clip(hsv[...,1]*1.5,0,1);hsv[...,2]=np.clip(hsv[...,2]*1.05+.16,0,1);col=cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB)
    dark=1-cv2.GaussianBlur(g,(0,0),2)
    s1=strokes(h,w,-60,5,1,30);s2=strokes(h,w,25,6,2,26);s3=strokes(h,w,-15,7,3,22)
    cover=np.clip(.45+s1*(.3+.5*dark)+s2*np.clip(dark*1.2-.3,0,1)*.7,0,1)
    tex=1-.18*s3*np.clip(dark*1.4-.4,0,1)
    paper=np.array([.98,.96,.91],np.float32)
    out=paper*(1-cover[...,None])+col*cover[...,None]
    out=out*line[...,None]*tex[...,None]
    # viền đen chì quanh người
    edge=cv2.morphologyEx((a>127).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype(np.float32)
    out=out*(1-.7*cv2.GaussianBlur(edge,(0,0),.7)[...,None])
    out=np.power(np.clip(out,0,1),.8)
    Image.fromarray(np.dstack([(np.clip(out,0,1)*255).astype(np.uint8),a])).save(dst); print(dst)
if __name__=='__main__':
    run(sys.argv[1],sys.argv[2],int(sys.argv[3]))
