"""rig_engine.py - dựng nhân vật dẫn chuyện (nền xanh, không sub) từ giọng + SRT bằng ảnh rig tách tư thế.
Chạy: RIG_DIR=... VOICE_MP3=... SRT=... [FORCE=P13,P14] python rig/rig_engine.py OUT.mp4 BAT_DAU_GIAY THOI_LUONG_GIAY
Env: RIG_DIR thư mục ảnh rig (cấu hình ở bước /vox-video:setup, khóa rig_dir); VOICE_MP3 file giọng; SRT file phụ đề;
FORCE ép danh sách tư thế (để test). Tư thế: P01-P24; thêm tư thế mới = thêm ảnh P<số>_xxxx.jpg vào RIG_DIR,
thêm luật từ khóa vào RULES, trọng số vào POOL.
"""
import subprocess, glob, random, math, sys, re, os
import numpy as np
from PIL import Image
import scipy.ndimage as nd
import cv2
import os as _os
R=_os.environ["RIG_DIR"].rstrip("/")+"/"
MP3=_os.environ["VOICE_MP3"]
SRT=_os.environ["SRT"]
_os.makedirs("/tmp/rig",exist_ok=True)
A0=float(sys.argv[2]) if len(sys.argv)>2 else 22.0
T=float(sys.argv[3]) if len(sys.argv)>3 else 30.0
FPS=24;N=int(T*FPS);OUT=sys.argv[1]
S=(1376,768);W,H=1280,720;SC=W/S[0];OX=-250;FY=712;CX=735
rnd=random.Random(7)
def L(pat):
    g=glob.glob(R+pat)
    return Image.open(g[0]).convert('RGB') if g else None
base=L('stepA_v5_goc_nhe_*.jpg')
P={'P01':base,'P02':L('P2_[0-9a-f]*.jpg'),'P03':L('P3_2_*.jpg'),'P04':L('P4_[0-9a-f]*.jpg'),'P05':L('P5_2_*.jpg'),
   'P06':L('P6_[0-9a-f]*.jpg'),'P07':L('P7_[0-9a-f]*.jpg'),'P08':L('P8_[0-9a-f]*.jpg'),'P09':L('P9_[0-9a-f]*.jpg'),
   'P10':L('P10_[0-9a-f]*.jpg'),'P11':L('P11_[0-9a-f]*.jpg'),'P12':L('P12_[0-9a-f]*.jpg')}
for _n in range(13,25):
    _g=glob.glob(R+f'P{_n}_[0-9a-f]*.jpg')
    if _g: P[f'P{_n}']=Image.open(_g[0]).convert('RGB')
P={k:np.array(v).astype(float) for k,v in P.items() if v is not None}
MO={'M0':base,'M1':L('M1_2_*.jpg'),'M2':L('M2_2_*.jpg'),'M3':L('M3_2_*.jpg'),'M4':L('M4_2_*.jpg'),'M5':L('M5_2_*.jpg')}
MO={k:np.array(v).astype(float) for k,v in MO.items()}
EY={'closed':np.array(L('mat_nham_2_*.jpg')).astype(float),'half':np.array(L('E1_[0-9a-f]*.jpg')).astype(float)}
TL={'D1':np.array(L('D1_[0-9a-f]*.jpg')).astype(float),'D2':np.array(L('D2_[0-9a-f]*.jpg')).astype(float)}
NI={k:np.array(Image.open(R+k+'.jpg').convert('RGB')).astype(float) for k in ('N1','N2','N3') if os.path.exists(R+k+'.jpg')}
B=P['P01']
MB=(640,240,800,335);EB=(610,195,810,268)
def feather(box,r=4):
    x0,y0,x1,y1=box;m=np.zeros((S[1],S[0]),float);m[y0+r:y1-r,x0+r:x1-r]=1
    return nd.gaussian_filter(m,r/2)[...,None]
FM,FE=feather(MB),feather(EB)
FLD={}
# tail masks (rieng cho tung trang thai)
def tailmask(D):
    d=np.abs(D-B).sum(2)
    core=(d>60);core[:380,:]=False;core[:,:700]=False;core[:,1100:]=False
    core=nd.binary_opening(core,structure=np.ones((5,5)),iterations=2)
    lab,k=nd.label(core);sz=nd.sum(core,lab,range(1,k+1));core=lab==(1+int(np.argmax(sz)))
    near=nd.binary_dilation(core,iterations=18)
    wk=(d>25);wk[:380,:]=False;wk[:,:700]=False;wk[:,1100:]=False
    wk=nd.binary_closing(wk,iterations=2)
    lab,k=nd.label(wk);keep=np.zeros_like(wk)
    for i in range(1,k+1):
        c=lab==i
        if (c&near).sum()>0 and c.sum()>60: keep|=c
    m=nd.binary_fill_holes(nd.binary_dilation(keep|core,iterations=13));m[:575,:872]=False;m[:,:735]=False;return nd.gaussian_filter(m.astype(float),2)[...,None]
FT={k:tailmask(v) for k,v in TL.items()}
for k,v in FT.items():
    ys,xs=np.where(v[...,0]>0.5);print('tail mask',k,xs.min(),ys.min(),xs.max(),ys.max())
def patch(a,src,mk): return a*(1-mk)+src*mk
# audio pauses
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(A0),'-t',str(T),'-i',MP3,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32);w=320
db=20*np.log10(np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1))+1e-9)
quiet=np.convolve(db,np.ones(3)/3,'same')<-34
speak=np.ones(N,bool);i=0
while i<len(quiet):
    if quiet[i]:
        j=i
        while j<len(quiet) and quiet[j]: j+=1
        if j-i>=8: speak[int(i*0.02*FPS):min(N,int(round(j*0.02*FPS)))]=False
        i=j
    else:i+=1
pause_start=[f for f in range(1,N) if speak[f-1] and not speak[f]]
# srt
def ts(s):
    h,m,r=s.split(':');sec,ms=r.split(',');return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
def fm(t):
    t=max(t,0);return "%02d:%02d:%02d,%03d"%(t//3600,t%3600//60,int(t%60),round((t%1)*1000)%1000)
out=[]
for b in open(SRT,encoding='utf-8').read().strip().split('\n\n'):
    l=b.split('\n');a,z=[ts(x.strip()) for x in l[1].split('-->')]
    if a>=A0-0.1 and z<=A0+T+0.2: out.append((a-A0,z-A0,' '.join(l[2:])))
open('/tmp/rig/seg_unused.srt','w',encoding='utf-8').write('\n\n'.join(f"{i+1}\n{fm(a)} --> {fm(z)}\n{t}" for i,(a,z,t) in enumerate(out))+'\n')
def text_in(f0,f1): return ' '.join(t for a,z,t in out if a*FPS<f1 and z*FPS>f0).lower()
RULES=[('P23',r'sốc|bất ngờ|không thể tin|giật mình|hoảng'),('P21',r'xin|cầu|nhờ|van'),('P19',r'liệu|phải chăng|thử nghĩ|có lẽ|tại sao'),('P22',r'tôi|mình|bản thân|chính tôi'),('P13',r'tuyệt|đúng rồi|chuẩn xác|\bhay\b|\btốt nhất'),('P16',r'hẹn gặp lại|video bên dưới|đăng ký|link bên dưới'),('P18',r'\btiền\b|lợi nhuận|\bgiá\b|\bđô\b|\btỷ\b|giàu|\blãi\b|kiếm'),('P15',r'giỏi lắm|thật tuyệt vời'),
 ('P08',r'\?'),('P05',r'nhớ|quan trọng|chắc chắn|không bao giờ|luôn luôn|đừng'),('P07',r'tất nhiên|được cho là|nghe có vẻ|tin được không'),
 ('P03',r'nghĩa là|tức là|cơ chế|bởi vì|khác biệt|là kết quả|nếu đặt|vì những'),('P02',r'chào|thú vị|hóa ra|biết không'),
 ('P06',r'hãy xem|nhìn|dưới đây|phía bên|bên phải'),('P04',r'hôm nay|kênh|giới thiệu|cùng|kéo bạn'),
 ('P10',r'xin lỗi|cảm ơn'),('P11',r'đúng|chính xác|tuyệt đối|khẳng định'),('P09',r'cấm|bị cấm|nghiêm|phán')]
DEF=[p for p in ['P01','P12','P01','P03','P01','P12'] if p in P] or ['P01']
POOL=[('P01',3),('P12',2),('P24',2),('P20',2),('P03',1),('P04',1),('P11',1),('P10',1),('P02',1),('P09',1),('P19',1),('P22',1)]
# mouth
fr=np.array([db[int(i/FPS/0.02):int((i+1)/FPS/0.02)+1].mean() for i in range(N)])
mouth=['M0']*N;last='M0';hold=0;tog=0
for f in range(N):
    if not speak[f]: mouth[f]='M0';last='M0';hold=0;continue
    if hold>0: mouth[f]=last;hold-=1;continue
    v=fr[f]
    if v>-26: c=['M2','M4'][tog%2];tog+=1
    elif v>-31: c=rnd.choice(['M5','M3','M2'])
    else: c=rnd.choice(['M1','M3'])
    if c==last: c={'M2':'M5','M4':'M2','M5':'M1','M3':'M1','M1':'M5'}[c]
    mouth[f]=c;last=c;hold=3
# pose track
pose=[];f=0;di=0;prev='';beats=[]
while f<N:
    ln=int(round(rnd.uniform(0.85,1.15)*FPS))
    near=[p for p in pause_start if abs(p-(f+ln))<=6]
    if near: ln=near[0]-f
    ln=max(ln,14);ln=min(ln,N-f)
    tx=text_in(f,f+ln);pn=None
    for k,rx in RULES:
        if k in P and re.search(rx,tx): pn=k;break
    _recent=[b[1] for b in beats[-3:]]
    if pn is None or pn in _recent[-2:]:
        _pool=[k for k,w in POOL if k in P and k not in _recent for _ in range(w)]
        pn=rnd.choice(_pool) if _pool else DEF[di%len(DEF)];di+=1
    if os.environ.get('FORCE'):
        _fl=os.environ['FORCE'].split(',');pn=_fl[len(beats)%len(_fl)]
    beats.append((round(f/FPS,2),pn,tx[:40]))
    pose+=[(pn,k) for k in range(ln)];prev=pn;f+=ln
# blink gan voi doi pose: half, closed, closed(doi pose), half
eye=['open']*N
for f in range(N):
    if pose[f][0] in ('P02','P07'): eye[f]='half'
starts=[f for f in range(1,N) if pose[f][1]==0]
for f0 in starts:
    for k,e in zip(range(f0-1,f0+4),['half','closed','closed','closed','half']):
        if 0<=k<N: eye[k]=e
    for k in (f0,f0+1):
        if 0<=k<N and speak[k]: mouth[k]='M1' if k==f0 else 'M3'
# chuyen dong ca nguoi quanh moi lan doi pose (theo video mau): nhun xuong + truot ngang, nguyen pixel, khong blend
DYC=[0.15,0.5,0.9,1.0,0.8,0.4,0.1,0.0];DY=26;DX=0
SEQ=['base']*8;DD=[0,1,3,5,5,3,1,0];DST={'base':0,'N1':9,'N2':18,'N3':-4}
lg=['base']*N
offx=[0.0]*N;offy=[0.0]*N;cx=0.0;sgn=1;prevx=0.0
ox_t=[0.0]*N
for bi,f0 in enumerate(starts):
    sgn=-sgn;tx=sgn*DX
    for j in range(8):
        k=f0-2+j
        if 0<=k<N:
            offy[k]=DY*DYC[j];lg[k]=SEQ[j];offy[k]=DD[j]
    ox_t[f0-2:]=[tx]*(N-(f0-2))
# ease ngang
import itertools
cur=0.0
for f in range(N):
    cur+= (ox_t[f]-cur)*0.28;offx[f]=cur
# duoi: doi theo nhip doi pose, base -> D1 -> base -> D2
tail=['base']*N;bi=0;cur='base'
for f in range(N):
    if f in starts: bi+=1;cur=['base','D1','base','D2'][bi%4]
    tail[f]=cur
BG=np.array([0x1d,0x2b,0x3c],np.float32);GREEN=(0,255,0)
def key(a):
    a=a.clip(0,255).astype(np.uint8);r,g,b=[a[...,i].astype(int) for i in range(3)];kk=g-np.maximum(r,b)
    al=np.clip((205-kk)/(205-110),0,1);al=nd.grey_erosion(al,size=(2,2));al[:,1060:]=0;al[:,:380]=0;al[560:,985:]=0
    g2=np.minimum(g,np.maximum(r,b));rgb=np.stack([r,g2,b],-1).astype(np.float32)
    return np.dstack([rgb*al[...,None],al]).astype(np.float32)
def patch4(a,src,mk): return a*(1-mk)+src*mk
KP={k:key(v) for k,v in P.items()};KMO={k:key(v) for k,v in MO.items()};KEY={k:key(v) for k,v in EY.items()};KTL={k:key(v) for k,v in TL.items()};KN={k:key(v) for k,v in NI.items()}
for _k in KN:
    d=np.abs(KN[_k]-KP['P01']).sum(2)
    m=d>70;m[:566]=False;m[:,:470]=False;m[:,835:]=False
    m=nd.binary_closing(m,structure=np.ones((3,3)),iterations=3)
    m=nd.binary_fill_holes(nd.binary_dilation(m,iterations=5))
    FLD[_k]=nd.gaussian_filter(m.astype(float),2.5)[...,None]
PRM={};PRE={}
for _p,_v in KP.items():
    _d=(np.abs(_v-KP['P01']).sum(2)>90)
    _d=nd.binary_opening(_d,structure=np.ones((7,7)),iterations=2)
    _d=nd.binary_dilation(_d,iterations=4)
    _m=np.zeros((S[1],S[0]),float);_m[_d]=1;_m=nd.gaussian_filter(_m,2)
    PRM[_p]=(1-np.clip(_m*1.5,0,1))[...,None];PRE[_p]=PRM[_p]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
_gx,_gy=np.meshgrid(np.arange(S[0],dtype=np.float32),np.arange(S[1],dtype=np.float32))
_fc={}
def over(a): return (a[...,:3]+(1-a[...,3:4])*BG).clip(0,255).astype(np.uint8)
def flows(ka,a,kb,b):
    key_=(ka,kb)
    if key_ not in _fc:
        ga=cv2.cvtColor(over(a),cv2.COLOR_RGB2GRAY);gb=cv2.cvtColor(over(b),cv2.COLOR_RGB2GRAY)
        _fc[key_]=(dis.calc(ga,gb,None),dis.calc(gb,ga,None))
    return _fc[key_]
def morph(ka,a,kb,b,t):
    fab,fba=flows(ka,a,kb,b)
    At=cv2.remap(a,_gx-t*fab[...,0],_gy-t*fab[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    Bt=cv2.remap(b,_gx-(1-t)*fba[...,0],_gy-(1-t)*fba[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    out=(1-t)*At+t*Bt;out[:255]=b[:255];return out
def body(pn,tl,ls='base'):
    a=KP[pn].copy()
    if ls!='base' and pn!='P12': a=patch4(a,KN[ls],FLD[ls])
    if tl!='base' and pn!='P12': a=patch4(a,KTL[tl],FT[tl])
    return a
TT=[0.3,0.65,1.0]
def comp(fi):
    pn,k=pose[fi];a=body(pn,tail[fi],lg[fi]);st=fi-k
    if mouth[fi]!='M0': a=patch4(a,KMO[mouth[fi]],FM*PRM[pn])
    if eye[fi]!='open': a=patch4(a,KEY[eye[fi]],FE*PRE[pn])
    d=int(round(offy[fi]))
    if d!=0:
        Y0=566;BW=90;yo=np.arange(S[1],dtype=np.float32)
        # y_out: y<Y0 -> y+d ; Y0..Y0+BW compress to end at Y0+BW ; below identity
        ys=np.where(yo<=Y0+d,yo-d,np.where(yo<=Y0+BW,Y0+(yo-Y0-d)*BW/(BW-d),yo)).astype(np.float32)
        a=cv2.remap(a,np.tile(np.arange(S[0],dtype=np.float32),(S[1],1)),np.tile(ys[:,None],(1,S[0])),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    al=a[...,3];rgb=(a[...,:3]/np.maximum(al,1e-3)[...,None]).clip(0,255)
    sy=1.0
    cat=Image.fromarray(np.dstack([rgb,al*255]).clip(0,255).astype(np.uint8),'RGBA').resize((W,H),Image.LANCZOS)
    fy=int(FY*SC);cat=cat.resize((W,int(H*sy)),Image.LANCZOS)
    cv=Image.new('RGBA',(W,H),(0,0,0,0));dx=0;dy=0;cv.paste(cat,(OX,fy-cat.size[1]*fy//H))
    bg=Image.new('RGBA',(W,H),GREEN+(255,))
    yy,xx=np.mgrid[0:H,0:W];e=((xx-(CX*SC+OX+dx))/(150*SC))**2+((yy-fy)/(14*SC))**2
    sa=(np.clip(1-e,0,1)*95).astype(np.uint8)
    sh=Image.fromarray(np.dstack([np.zeros((H,W,3),np.uint8),sa]),'RGBA')
    bg=Image.alpha_composite(bg,cv)
    return np.array(bg.convert('RGB')).tobytes()

import multiprocessing as mp, os, shutil
CH=720
def render(rng):
    ci,(a,b)=rng;fn=f'/tmp/rig/chunk_{ci:03d}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-an',fn],stdin=subprocess.PIPE)
    for fi in range(a,b): p.stdin.write(comp(fi))
    p.stdin.close();p.wait();return fn
if __name__=='__main__':
    rngs=list(enumerate([(a,min(a+CH,N)) for a in range(0,N,CH)]))
    with mp.get_context('fork').Pool(2) as pool: files=pool.map(render,rngs,chunksize=1)
    open('/tmp/rig/concat.txt','w').write(''.join(f"file '{f}'\n" for f in files))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','/tmp/rig/concat.txt','-ss',str(A0),'-t',str(T),'-i',MP3,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',OUT],check=True)
    for f in files: os.remove(f)
    from collections import Counter
    print('poses',Counter(b[1] for b in beats));print('mouth chg/s',sum(1 for i in range(1,N) if mouth[i]!=mouth[i-1])/T)
