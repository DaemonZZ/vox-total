// Bản đồ Màu nước Vẽ tay (watercolor-hand-map): bộ vẽ dùng lại.
// Trang nạp data/coast.js (window.HD), file này, rồi một file cảnh đặt window.SCENE. render(t) vẽ khung ở giây t.
// Kích thước khung lấy từ ?w=&h= trên URL (mặc định 1920x1080); khổ dọc: ?w=1080&h=1920.
(function(){
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1920),H=+(Q.get('h')||1080),U=(H>W?1.3:1)*Math.min(W,H)/1080;   // U: hệ số cỡ chữ, nét (khổ dọc to hơn để đọc trên điện thoại)
const cv=document.getElementById('c');cv.width=W;cv.height=H;let g=cv.getContext('2d');
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>{x=clamp(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2},
  back=x=>{x=clamp(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},pr=(t,a,d)=>clamp((t-a)/Math.max(d,1e-6));
function hash(x,y){let h=Math.sin(x*127.1+y*311.7)*43758.5453;return h-Math.floor(h)}
function vnoise(x,y){const i=Math.floor(x),j=Math.floor(y),f=x-i,k=y-j,u=f*f*(3-2*f),v=k*k*(3-2*k);
  return (hash(i,j)*(1-u)+hash(i+1,j)*u)*(1-v)+(hash(i,j+1)*(1-u)+hash(i+1,j+1)*u)*v}
function fbm(x,y,o=4){let s=0,a=.5,f=1;for(let i=0;i<o;i++){s+=a*vnoise(x*f,y*f);a*=.5;f*=2.03}return s/(1-Math.pow(.5,o))}
// Phép chiếu Natural Earth, đơn vị "px thế giới" (thế giới rộng khoảng 1920)
function P(lo,la){const p=la*Math.PI/180,l=.8707-.131979*p*p-.013791*p**4+.003971*p**10-.001529*p**12,
  d=p*(1.007226+.015085*p*p-.044475*p**6+.028874*p**8-.005916*p**10);return [961.53+335.67*lo*Math.PI/180*l,549.98-336.27*d]}
// ---- dữ liệu bờ biển (Natural Earth 1:10m, đã bỏ đảo của mọi nước trong vùng Hoàng Sa, Trường Sa)
const polys={};for(const n in HD){polys[n]=HD[n].map(f=>{const pl=[];for(let i=0;i<f.length;i+=2)pl.push([f[i],f[i+1]]);
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const [x,y] of pl){x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y)}
  pl.bb=[x0,y0,x1,y1];pl.cache={};let L=0;for(let i=1;i<pl.length;i++)L+=Math.hypot(pl[i][0]-pl[i-1][0],pl[i][1]-pl[i-1][1]);pl.len=L;return pl})}
const ALL=Object.keys(polys);
let cam={x:0,y:0,z:1},T=0;
const S=([x,y])=>[(x-cam.x)*cam.z+W/2,(y-cam.y)*cam.z+H/2],SL=(lo,la)=>S(P(lo,la));
function wob(x,y,s){return [x+(fbm(x*2.2+s,y*2.2,3)-.5)*.5,y+(fbm(x*2.2,y*2.2+s+40,3)-.5)*.5]}
function PP(pl,seed=0){if(pl.cache[seed])return pl.cache[seed];const q=pl.map(p=>wob(p[0],p[1],seed)),h=new Path2D();h.moveTo(q[0][0],q[0][1]);
  for(let i=1;i<q.length;i++)h.quadraticCurveTo(q[i-1][0],q[i-1][1],(q[i-1][0]+q[i][0])/2,(q[i-1][1]+q[i][1])/2);h.closePath();return pl.cache[seed]=h}
function worldT(c=g){c.setTransform(cam.z,0,0,cam.z,W/2-cam.x*cam.z,H/2-cam.y*cam.z)}
function vis(pl,m=20){const b=pl.bb,hw=W/2/cam.z+m,hh=H/2/cam.z+m;return b[2]>cam.x-hw&&b[0]<cam.x+hw&&b[3]>cam.y-hh&&b[1]<cam.y+hh}
// ---- giấy: kem, vệt loang xanh ngọc và vàng đất, hạt giấy, tối góc
const paper=document.createElement('canvas');paper.width=W;paper.height=H;
(function(){const lw=Math.round(W/8),lh=Math.round(H/8),lo=document.createElement('canvas');lo.width=lw;lo.height=lh;const lx=lo.getContext('2d'),im=lx.createImageData(lw,lh);
  for(let y=0;y<lh;y++)for(let x=0;x<lw;x++){const a=fbm(x/38,y/38,5),b=fbm(x/30+50,y/30+9,5),i=4*(y*lw+x);
    let r=238,gg=229,bb=208;const ta=clamp((a-.5)*2.6)*.55,oa=clamp((b-.55)*2.6)*.5;
    r=r*(1-ta)+170*ta;gg=gg*(1-ta)+196*ta;bb=bb*(1-ta)+186*ta;r=r*(1-oa)+229*oa;gg=gg*(1-oa)+196*oa;bb=bb*(1-oa)+140*oa;
    const sh=(fbm(x/9,y/9,3)-.5)*14;im.data[i]=r+sh;im.data[i+1]=gg+sh;im.data[i+2]=bb+sh;im.data[i+3]=255}
  lx.putImageData(im,0,0);const p=paper.getContext('2d');p.imageSmoothingQuality='high';p.drawImage(lo,0,0,W,H);
  const gr=p.getImageData(0,0,W,H),d=gr.data;let s=12345;for(let i=0;i<d.length;i+=4){s=(s*1103515245+12345)&0x7fffffff;const n=(s/0x7fffffff-.5)*16;d[i]+=n;d[i+1]+=n;d[i+2]+=n}p.putImageData(gr,0,0);
  const v=p.createRadialGradient(W/2,H/2,Math.min(W,H)*.35,W/2,H/2,Math.max(W,H)*.6);v.addColorStop(0,'rgba(80,60,30,0)');v.addColorStop(1,'rgba(80,60,30,.28)');p.fillStyle=v;p.fillRect(0,0,W,H)})();
// ---- màu nước loang: tô các nước rồi che bằng mặt nạ lan từ một điểm, mép nhiễu, đậm nhạt theo hạt màu
const LW=Math.round(W/4),LH=Math.round(H/4),mask=document.createElement('canvas');mask.width=LW;mask.height=LH;const mx=mask.getContext('2d'),mim=mx.createImageData(LW,LH);
const NF=new Float32Array(LW*LH),NG=new Float32Array(LW*LH);for(let y=0;y<LH;y++)for(let x=0;x<LW;x++){NF[y*LW+x]=fbm(x/22,y/22,5);NG[y*LW+x]=fbm(x/7+30,y/7,3)}
const lay=document.createElement('canvas');lay.width=W;lay.height=H;const lg=lay.getContext('2d');
function wash(r){const p=pr(T,r.t,r.dur||2);if(p<=0)return;const [cx,cy]=SL(r.from[0],r.from[1]),R=ease(p)*Math.hypot(W,H)*.85;
  for(let y=0;y<LH;y++)for(let x=0;x<LW;x++){const k=y*LW+x,d=Math.hypot(x*4-cx,y*4-cy),e0=R-d+(NF[k]-.5)*520,e=clamp(e0/160);
    mim.data[4*k+3]=255*e*(.42+.58*NG[k])*(.7+.3*NF[k])*(1+.35*clamp(1-Math.abs(e0-80)/80))}
  mx.putImageData(mim,0,0);lg.setTransform(1,0,0,1,0,0);lg.globalCompositeOperation='source-over';lg.clearRect(0,0,W,H);
  worldT(lg);lg.fillStyle=lg.strokeStyle=r.color;lg.lineWidth=(r.bleed??9)/cam.z;lg.lineJoin='round';
  for(const n of r.names)for(const pl of polys[n]||[]){if(!vis(pl))continue;const h=PP(pl,7);lg.fill(h);lg.stroke(h)}
  lg.setTransform(1,0,0,1,0,0);lg.globalCompositeOperation='destination-in';lg.imageSmoothingQuality='high';lg.drawImage(mask,0,0,W,H);
  g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='multiply';g.globalAlpha=r.alpha??.72;g.drawImage(lay,0,0);g.restore();
  if(r.outline){g.save();worldT();g.globalAlpha=clamp((T-r.t)*2);ink(2.6*U/cam.z);for(const n of r.names)for(const pl of polys[n]||[])if(vis(pl))g.stroke(PP(pl,1));g.restore()}}
// ---- nét mực và nhãn
function ink(w,c='#2a2420'){g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round'}
function mountain([lo,la,s=1,t]){const p=pr(T,t,.45);if(p<=0)return;const [x,y]=SL(lo,la);g.save();g.translate(x,y);const k=back(p)*s*1.45*U;g.scale(k,k);ink(2.6);
  g.beginPath();g.moveTo(-14,6);g.lineTo(-3,-9);g.lineTo(3,-2);g.lineTo(8,-7);g.lineTo(16,6);g.stroke();g.restore()}
function wave([lo,la,t]){const p=pr(T,t,.6);if(p<=0)return;const [x,y]=SL(lo,la);g.save();g.translate(x,y);g.scale(U,U);g.globalAlpha=p*.75;ink(2.4,'#4f8f88');g.beginPath();
  g.moveTo(-14,0);g.quadraticCurveTo(-7,-6,0,0);g.quadraticCurveTo(7,6,14,0);g.stroke();g.restore()}
function pos(o){return o.at?[o.at[0]*W,o.at[1]*H]:(()=>{const q=SL(o.lon,o.lat);return [q[0]+(o.dx||0)*U,q[1]+(o.dy||0)*U]})()}
const PORT=H>W,O=o=>PORT&&o&&o.portrait?Object.assign({},o,o.portrait):o;   // khổ dọc: mỗi mục có thể ghi đè bằng portrait:{...}
function label(o){o=O(o);const p=pr(T,o.t,.45);if(p<=0)return;let [x,y]=pos(o),size=(o.size||20)*U;const align=o.align||'center',m=24*U;
  g.font=`700 ${size}px BVP`;let tw=g.measureText(o.text).width;if(tw>W-2*m){size*=(W-2*m)/tw;tw=W-2*m}   // quá rộng thì thu chữ
  const l0=align=='center'?x-tw/2:align=='right'?x-tw:x;   // giữ chữ trong khung
  if(l0<m)x+=m-l0;else if(l0+tw>W-m)x-=l0+tw-(W-m);
  g.save();g.translate(x,y);const k=back(p);g.scale(k,k);g.globalAlpha=clamp(p*3);
  g.font=`700 ${size}px BVP`;g.textAlign=align;g.textBaseline='middle';g.lineJoin='round';
  g.strokeStyle='rgba(247,241,227,.9)';g.lineWidth=size*(o.title?.2:.3);g.strokeText(o.text,0,0);
  g.strokeStyle=o.color||'#4a3c2c';g.lineWidth=size*.07;g.strokeText(o.text,0,0);g.fillStyle=o.color||'#4a3c2c';g.fillText(o.text,0,0);
  const w=g.measureText(o.text).width,x0=align=='center'?-w/2:align=='right'?-w:0;
  if(o.underline){const q=pr(T,o.t+.3,.5);g.globalAlpha=.85;g.strokeStyle=o.underline;g.lineCap='round';g.lineWidth=size*.22;g.beginPath();
    for(let i=0;i<=20*q;i++){const u=i/20;g.lineTo(x0+u*w*1.02,size*.62+Math.sin(u*7)*2+(u-.5)*3)}g.stroke();g.globalAlpha=clamp(p*3)}
  if(o.sub){g.font=`700 ${size*.42}px BVP`;g.fillStyle=o.subColor||'#5a4a38';g.fillText(o.sub,0,size*1.05)}g.restore()}
function stamp(o){o=O(o);const p=pr(T,o.t,.4);if(p<=0)return;const [x,y]=pos(o);g.save();g.translate(x,y);g.rotate(-.08+hash(x,y)*.16);const k=back(p)*U;g.scale(k,k);
  g.fillStyle=o.color||'#c8412e';g.strokeStyle='#f6efe0';g.lineWidth=3;g.beginPath();g.roundRect(-26,-26,52,52,8);g.fill();g.beginPath();g.roundRect(-20,-20,40,40,5);g.stroke();
  g.fillStyle='#f6efe0';g.font='700 30px BVP,"PingFang SC","Hiragino Sans GB",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(o.ch,0,2);g.restore()}
function arrow(o){o=O(o);const p=pr(T,o.t,o.dur||1.3);if(p<=0)return;const q=o.pts.map(a=>SL(a[0],a[1]));const N=60,cur=[];
  for(let i=0;i<=N*ease(p);i++){const u=i/N,a=1-u;cur.push([a*a*q[0][0]+2*a*u*q[1][0]+u*u*q[2][0],a*a*q[0][1]+2*a*u*q[1][1]+u*u*q[2][1]])}
  if(cur.length<2)return;const col=o.color||'#2f4f78';g.save();ink(4.2*U,col);g.setLineDash([14*U,9*U]);g.beginPath();cur.forEach((c,i)=>i?g.lineTo(c[0],c[1]):g.moveTo(c[0],c[1]));g.stroke();g.setLineDash([]);
  const e=cur[cur.length-1],f=cur[cur.length-2];g.translate(e[0],e[1]);g.rotate(Math.atan2(e[1]-f[1],e[0]-f[0]));g.scale(U,U);g.fillStyle=col;g.beginPath();g.moveTo(10,0);g.lineTo(-12,-10);g.lineTo(-7,0);g.lineTo(-12,10);g.closePath();g.fill();g.restore()}
// ---- Hoàng Sa, Trường Sa: luôn vẽ khi khung hình có vùng này, không tắt được
const ISL=[{n:'QĐ. Hoàng Sa (Việt Nam)',lo:111.9,la:16.4,r:24,dy:-46},{n:'QĐ. Trường Sa (Việt Nam)',lo:114.2,la:9.9,r:30,dy:52}];
function islands(sc){const t0=sc.islandsAt??((sc.coast?.t??0)+(sc.coast?.dur??1.9)*.9);
  ISL.forEach((s,i)=>{const [x,y]=SL(s.lo,s.la);if(x<-200||x>W+200||y<-200||y>H+200)return;const o=(sc.islands||{})[i]||{};
    const p=pr(T,t0+i*.3,.6),r=s.r*U*clamp(cam.z/3.6,.6,2.2);if(p<=0)return;g.save();ink(2.6*U,'#c8412e');g.setLineDash([9*U,7*U]);g.beginPath();g.arc(x,y,r,-Math.PI/2,-Math.PI/2+Math.PI*2*ease(p));g.stroke();g.setLineDash([]);
    g.fillStyle='#c8412e';g.globalAlpha=clamp(p*2-1);for(let k=0;k<6;k++){const a=hash(i+1,k)*6.28,d=hash(k,i+1)*r*.6;g.beginPath();g.arc(x+Math.cos(a)*d,y+Math.sin(a)*d,3.2*U,0,7);g.fill()}g.restore();
    label({text:s.n,lon:s.lo,lat:s.la,dx:o.dx??10,dy:o.dy??s.dy,size:21,color:'#c8412e',t:t0+i*.3+.4})})}
// ---- camera: nội suy các mốc {t, lon, lat, zoom}
function camAt(sc,t){const k=(PORT&&sc.portrait&&sc.portrait.camera)||sc.camera;let a=k[0],b=k[k.length-1];for(let i=0;i<k.length-1;i++)if(t>=k[i].t&&t<=k[i+1].t){a=k[i];b=k[i+1];break}
  const u=b.t>a.t?ease((t-a.t)/(b.t-a.t)):0,lo=a.lon+(b.lon-a.lon)*u,la=a.lat+(b.lat-a.lat)*u,z=a.zoom*Math.pow(b.zoom/a.zoom,u),c=P(lo,la);
  return {x:c[0],y:c[1],z:z*Math.max(W,H)/1920}}
window.render=function(t){const sc=window.SCENE;T=t;cam=camAt(sc,t);const z=cam.z;
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.drawImage(paper,0,0);
  const V=[];for(const n of ALL)for(const pl of polys[n])if(vis(pl))V.push(pl);
  const draw=ease(pr(t,sc.coast?.t??.15,sc.coast?.dur??1.9));
  g.save();worldT();ink(6.4*U/z);for(const pl of V){g.setLineDash([pl.len*draw,pl.len+10]);g.stroke(PP(pl,0))}
  g.globalAlpha=.35;ink(3.6*U/z);g.translate(2*U/z,1.5*U/z);for(const pl of V){g.setLineDash([pl.len*draw,pl.len+10]);g.stroke(PP(pl,0))}g.setLineDash([]);g.restore();
  g.save();worldT();g.fillStyle=g.strokeStyle='#f7f1e2';g.lineWidth=1.4/z;g.globalAlpha=ease(pr(t,0,.5));for(const pl of V){const h=PP(pl,0);g.fill(h);g.stroke(h)}g.restore();
  (sc.regions||[]).forEach(wash);
  (sc.waves||[]).forEach(wave);(sc.mountains||[]).forEach(mountain);
  islands(sc);
  (sc.stamps||[]).forEach(stamp);(sc.arrows||[]).forEach(arrow);(sc.labels||[]).forEach(label)};
window.P=P;window.W=W;window.H=H;
window.ready=document.fonts.load('700 40px BVP').then(()=>document.fonts.load('700 30px "PingFang SC"')).then(()=>window.SCENE.duration);
})();
