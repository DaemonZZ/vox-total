// ===== WAVE 2: scenes 30–47 (5:02–10:16) =====
const ICON={
 people:(n,c)=>`<svg viewBox="0 0 ${n*70} 110" width="${n*70}" height="110">${Array.from({length:n},(_,i)=>`<g fill="${c||'#161412'}" transform="translate(${i*70},0)"><circle cx="35" cy="28" r="22"/><path d="M5 110 C5 70 20 56 35 56 C50 56 65 70 65 110Z"/></g>`).join('')}</svg>`,
 person:(c,s)=>`<svg viewBox="0 0 70 110" width="${(s||1)*70}" height="${(s||1)*110}"><g fill="${c||'#161412'}"><circle cx="35" cy="28" r="22"/><path d="M5 110 C5 70 20 56 35 56 C50 56 65 70 65 110Z"/></g></svg>`,
};
function srcTag(txt,x,y){return `<div class="src" style="left:${x||150}px;top:${y||1010}px">${txt}</div>`}

// ===== 30: tội danh tổ chức sử dụng =====
scene({n:30,s:302.7,e:311.7,html:`
  <div class="abs anton" id="a30T" style="left:150px;top:110px;font-size:92px">LĨNH ÁN TÙ VÌ TỘI GÌ?</div>
  <div class="card torn" id="a30A" style="left:150px;top:300px;width:620px;height:250px;display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div class="lbl" style="font-size:24px;color:#8a8275">TỘI DANH</div><div class="anton" style="font-size:72px;color:#6d655a;margin-top:8px">SỬ DỤNG MA TÚY</div>
   <svg class="abs" style="left:0;top:0;overflow:visible" width="620" height="250"><path id="a30X" d="M50 200 L570 50" stroke="#C9302A" stroke-width="14" stroke-linecap="round"/></svg></div>
  <div class="card torn" id="a30B" style="left:830px;top:300px;width:960px;height:520px;padding:60px;display:flex;flex-direction:column;justify-content:center">
   <div class="lbl" style="font-size:26px;color:#C9302A">MÀ LÀ TỘI</div>
   <div class="anton" style="font-size:150px;line-height:1;margin-top:16px"><span class="hl"><span class="mark" id="a30M"></span>TỔ CHỨC</span></div>
   <div class="anton" style="font-size:76px;line-height:1.05;margin-top:12px">SỬ DỤNG TRÁI PHÉP<br>CHẤT MA TÚY</div></div>`,
 upd(t,o){cam(o.cam,t,302.7,311.7,1,1.04);fade($('a30T'),t,302.98,.4);
  const k=at('không',306.5);slide($('a30AW'),t,at('phần',304.6),-400,0,-2,.45);draw($('a30X'),t,k+.3,.35);
  const tc=at('tổ',309.5);slide($('a30BW'),t,at('khác',308.6)-.2,500,0,1.5,.45);sweep($('a30M'),t,tc,.45)}});

// ===== 31: homestay =====
scene({n:31,s:311.7,e:322.8,html:`
  <div class="abs anton" id="a31T" style="left:150px;top:100px;font-size:86px">THỬ ĐẶT MÌNH VÀO TÌNH HUỐNG</div>
  <div class="abs" id="a31G" style="left:170px;top:330px">${ICON.people(4,'#2A2622')}<div class="lbl" style="font-size:30px;margin-top:14px">BẠN VÀ NHÓM BẠN</div></div>
  <div class="card" id="a31C" style="left:640px;top:260px;width:620px;height:600px;padding:0;overflow:hidden;border-radius:18px">
   <div style="height:230px;background:linear-gradient(#9DBF9E,#5F8A6A);position:relative">
    <svg class="abs" style="left:190px;top:40px" width="240" height="180" viewBox="0 0 240 180"><path d="M20 90 L120 20 L220 90 V170 H20Z" fill="#F4EFE4" stroke="#161412" stroke-width="6"/><rect x="95" y="110" width="50" height="60" fill="#B4875A" stroke="#161412" stroke-width="5"/></svg></div>
   <div style="padding:30px 36px"><div class="serif" style="font-size:44px">Homestay Đồi Thông</div>
    <div style="font-family:Fira;font-weight:500;font-size:28px;color:#6d655a;margin-top:8px">4 khách · 2 đêm · tên minh họa</div>
    <div id="a31B" style="margin-top:36px;height:96px;border-radius:14px;background:#C9302A;display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:52px;color:#FBF8F1">ĐẶT PHÒNG</div></div></div>
  <div class="abs" id="a31Bag" style="left:1340px;top:330px;width:420px;text-align:center">
   <svg width="240" height="230" viewBox="0 0 240 230"><path d="M70 70 V45 C70 20 170 20 170 45 V70" fill="none" stroke="#161412" stroke-width="10"/><rect x="20" y="70" width="200" height="150" rx="20" fill="#B9CED6" stroke="#161412" stroke-width="7"/></svg>
   <div class="anton" id="a31Q" style="position:absolute;left:250px;top:30px;font-size:120px;color:#C9302A">?</div>
   <div class="lbl" style="font-size:28px;margin-top:10px;white-space:normal;letter-spacing:2px">“ÍT ĐỒ” ĐỂ CẢ BỌN CÙNG DÙNG</div></div>
  <div class="card torn" id="a31N" style="left:560px;top:880px;width:800px;height:120px;display:flex;align-items:center;justify-content:center"><div class="ital" style="font-size:52px" id="a31NT"></div></div>`,
 upd(t,o){cam(o.cam,t,311.7,322.8,1,1.04);fade($('a31T'),t,311.98,.4);
  pop($('a31G'),t,at('bạn',313.6),.45,0,40);const th=at('thuê',315.6);slide($('a31C'),t,at('đứng',315.3)-.3,0,700,-1.5,.5);
  const pb=P(t,th+.5,.2);$('a31B').style.transform=`scale(${1-.08*Math.sin(Math.PI*pb)})`;$('a31B').style.background=pb>0?'#6d655a':'#C9302A';$('a31B').textContent=pb>0?'ĐÃ ĐẶT ✓':'ĐẶT PHÒNG';if(t>th)sfx('pop',th+.5,.7);
  const m=at('mang',318);pop($('a31Bag'),t,m-.2,.45,3,-60);pop($('a31Q'),t,m+.6,.35,10,0);
  const n=at('bạn',320.6);slide($('a31NW'),t,n-.2,0,200,0,.4);typeT($('a31NT'),t,n,'“Mình chỉ là người đặt phòng thôi…”',24,false)}});

// ===== 32: theo luật – lằn ranh =====
scene({n:32,s:322.8,e:337.4,html:`
  <div class="card" id="a32D" style="left:150px;top:90px;width:1000px;height:900px;padding:66px 76px">
   <div style="font-family:Fira;font-weight:500;font-size:26px;letter-spacing:8px;color:#8a8275">THEO LUẬT</div>
   <div class="serif" style="font-size:56px;line-height:1.15;margin-top:10px">Có thể bị xác định là <span style="color:#C9302A">tổ chức sử dụng trái phép chất ma túy</span> nếu:</div>
   <div style="height:4px;background:#161412;margin:30px 0 20px"></div>
   ${['Chuẩn bị chỗ','Chuẩn bị dụng cụ','Mua ma túy về cho người khác cùng dùng'].map((n,i)=>`<div class="abs" id="a32r${i}" style="left:76px;top:${440+i*130}px;display:flex;align-items:center;gap:28px">
     <div style="width:72px;height:72px;border:6px solid #161412;display:flex;align-items:center;justify-content:center;flex:none"><svg width="52" height="52" viewBox="0 0 48 48"><path id="a32k${i}" d="M6 26 L18 38 L42 10" stroke="#C9302A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
     <div class="anton" style="font-size:${i==2?54:68}px">${n.toUpperCase()}</div></div>`).join('')}
   <div class="src" style="left:76px;bottom:34px">Điều 255 Bộ luật Hình sự</div></div>
  <div class="abs" id="a32L" style="left:1220px;top:120px;width:600px;height:880px">
   <div class="abs" style="left:280px;top:0;bottom:60px;width:16px;background:repeating-linear-gradient(#C9302A 0 40px,transparent 40px 64px)"></div>
   <div class="abs lbl" style="left:200px;bottom:0;font-size:34px;color:#C9302A">LẰN RANH</div>
   <div class="abs" id="a32P" style="left:120px;top:330px">${ICON.person('#161412',1.8)}</div>
   <div class="abs lbl" id="a32H" style="left:20px;top:560px;font-size:28px;letter-spacing:2px">MỘT CÁI PHÒNG<br>MỘT CÂU RỦ RÊ</div></div>`,
 upd(t,o){cam(o.cam,t,322.8,337.4,1,1.03);pop($('a32D'),t,323.08,.45,-1,80,'paper_rustle');
  [at('chỗ',324.1),at('dụng',325.6),at('mua',325.8)].forEach((a,i)=>{fade($('a32r'+i),t,a-.2,.3,0);draw($('a32k'+i),t,a+.1,.3)});
  const r=at('phòng',332.9);fade($('a32L'),t,r-.4,.4,0);fade($('a32H'),t,r,.4);
  const b=at('bên',335.6);const x=eIO(P(t,b-.4,.9));$('a32P').style.transform=`translateX(${300*x}px)`;$('a32P').style.filter=x>.5?'drop-shadow(0 0 0 #C9302A)':'';
  $('a32P').querySelector('g').setAttribute('fill',x>.5?'#C9302A':'#161412')}});

// ===== 33: 3–7 năm; Hữu Tín, Chi Dân =====
scene({n:33,s:337.4,e:354.0,html:`
  <div class="abs" id="a33K" style="left:150px;top:100px">
   <div class="lbl" style="font-size:28px;color:#8a8275">KHUNG HÌNH PHẠT CƠ BẢN · TỪ 1/7/2025</div>
   <div class="anton" style="font-size:210px;line-height:1;margin-top:6px"><span id="a33A">3</span> – <span id="a33B">7</span> <span style="font-size:120px">NĂM TÙ</span></div></div>
  ${[['A06.jpg','HỮU TÍN','7 năm 6 tháng','50% 70%'],['A01.jpg','CHI DÂN','7 năm','50% 20%']].map(([f,n,y,pos],i)=>`
   <div class="card" id="a33p${i}" style="left:${1030+i*420}px;top:110px;width:360px;height:460px">${photo(f,pos)}
    <div class="tape" style="left:-12px;bottom:-20px;font-size:44px;transform:rotate(${i?2:-2}deg)">${n}</div></div>
   <div class="stamp" id="a33s${i}" style="left:${1050+i*420}px;top:600px;font-size:60px;padding:8px 18px;background:rgba(251,248,241,.85);transform:rotate(-4deg)">${y.toUpperCase()}</div>`).join('')}
  <div class="card torn" id="a33L" style="left:150px;top:560px;width:800px;height:420px;padding:44px 50px">
   <div class="lbl" style="font-size:26px;color:#8a8275">TÒA XÁC ĐỊNH HỌ ĐÃ</div>
   ${['chuẩn bị chỗ','chuẩn bị dụng cụ','góp tiền mua cho cả nhóm'].map((n,i)=>`<div class="abs" id="a33i${i}" style="left:50px;top:${110+i*95}px;display:flex;align-items:center;gap:20px"><div style="width:22px;height:22px;background:#C9302A;border-radius:50%"></div><div class="ital" style="font-size:52px">${n}</div></div>`).join('')}</div>`,
 upd(t,o){cam(o.cam,t,337.4,354,1,1.03);fade($('a33K'),t,337.68,.4);
  const k=at('ba',341.3);num($('a33A'),t,k-.4,.6,1,3);num($('a33B'),t,k+.3,.6,3,7);
  [at('hữu',345.2),at('chi',346.4)].forEach((a,i)=>{pop($('a33p'+i),t,a-.1,.45,[-3,2][i],-80);slap($('a33s'+i),t,a+1.2+i*.4,-4)});
  const x=at('xác',348.6);slide($('a33LW'),t,x-.3,0,400,-1,.45);
  [at('chỗ',349.6),at('dụng',350.7),at('góp',351.3)].forEach((a,i)=>fade($('a33i'+i),t,a-.1,.3,0))}});

// ===== 34: Miu Lê – ranh giới mỏng =====
const M34=['PHẠT HÀNH CHÍNH','MỞ RỘNG ĐIỀU TRA','KHỞI TỐ, TẠM GIAM'];
scene({n:34,s:354.0,e:375.8,html:`
  <div class="card" id="a34P" style="left:130px;top:110px;width:330px;height:430px">${photo('A03.jpg','50% 18%')}<div class="tape" style="left:-10px;bottom:-18px;font-size:42px;transform:rotate(-3deg)">MIU LÊ</div></div>
  <div class="abs anton" id="a34T" style="left:540px;top:120px;font-size:80px">RANH GIỚI MỎNG TỚI MỨC NÀO</div>
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="a34Ln" d="M620 460 H1760" stroke="#161412" stroke-width="7" stroke-linecap="round"/></svg>
  ${M34.map((n,i)=>`<div class="abs" id="a34s${i}" style="left:${560+i*420}px;top:300px;width:360px;text-align:center">
    <div class="dot" style="position:relative;margin:0 auto;width:70px;height:70px;background:${i==2?'#C9302A':'#161412'};color:#FBF8F1;font-family:Anton;font-size:40px;display:flex;align-items:center;justify-content:center;top:125px">${i+1}</div>
    <div class="anton" style="font-size:${i==2?54:50}px;margin-top:150px;color:${i==2?'#C9302A':'#151515'}">${n}</div>
    <div class="ital" style="font-size:32px;margin-top:8px;color:#6d655a">${['là người sử dụng, chưa đủ căn cứ hình sự','công an mở rộng vụ việc','tội tổ chức sử dụng trái phép chất ma túy'][i]}</div></div>`).join('')}
  <div class="card torn" id="a34N" style="left:540px;top:760px;width:1220px;height:220px;display:flex;align-items:center;justify-content:space-around">
   <div class="anton" style="font-size:72px">PHẠT TIỀN</div>
   <div style="text-align:center"><div class="ital" style="font-size:40px" id="a34W">ai rủ ai, ai chuẩn bị cái gì</div><div style="height:6px;background:#C9302A;width:340px;margin:10px auto 0" id="a34Br"></div></div>
   <div class="anton" style="font-size:72px;color:#C9302A">NGỒI TÙ</div></div>
  <div class="abs lbl" id="a34E" style="left:150px;top:580px;font-size:26px;letter-spacing:2px;color:#6d655a;white-space:normal;width:320px">VỤ ÁN VẪN ĐANG ĐƯỢC ĐIỀU TRA</div>`,
 upd(t,o){cam(o.cam,t,354,375.8,1,1.03);pop($('a34P'),t,354.28,.45,-3,-60);fade($('a34T'),t,354.5,.4);
  draw($('a34Ln'),t,at('giai',357.2),1);
  [at('phạt',360.5),at('mở',363.4),at('khởi',364.6)].forEach((a,i)=>fade($('a34s'+i),t,a-.2,.4,20));
  fade($('a34E'),t,at('vụ',368.5),.4);const g=at('khoảng',370.4);slide($('a34NW'),t,g-.2,0,300,0,.45);fade($('a34W'),t,at('ai',372.5),.4)}});

// ===== 35: Đà Nẵng – chủ quán chứa chấp =====
scene({n:35,s:375.8,e:392.7,html:`
  <div class="abs anton" id="a35T" style="left:150px;top:100px;font-size:84px">NGƯỜI CHO MƯỢN CHỖ</div>
  <div class="abs lbl" id="a35S" style="left:154px;top:200px;font-size:30px;color:#8a8275">MỘT VỤ ÁN NĂM 2025 Ở ĐÀ NẴNG</div>
  <div class="card" id="a35R" style="left:150px;top:290px;width:1060px;height:700px;background:#F1E9D8">
   <div class="abs" style="inset:40px;border:10px solid #161412"></div>
   <div class="abs" style="left:420px;top:30px;width:180px;height:20px;background:#F1E9D8"></div>
   <div class="abs lbl" style="left:70px;top:70px;font-size:30px">PHÒNG VIP · TRONG QUÁN</div>
   <div class="abs" id="a35G" style="left:300px;top:260px;text-align:center">${ICON.people(4)}<div class="lbl" style="font-size:28px;margin-top:10px">NHÓM ĐẶT PHÒNG</div></div>
   <div class="abs" id="a35D" style="left:700px;top:-150px;text-align:center">${ICON.person('#C9302A',1.2)}<div class="lbl" style="font-size:26px;margin-top:6px;color:#C9302A;white-space:normal;width:260px;margin-left:-70px">NGƯỜI MANG MA TÚY TỚI</div></div></div>
  <div class="abs" id="a35O" style="left:1300px;top:380px;text-align:center;width:480px">${ICON.person('#161412',1.6)}<div class="anton" style="font-size:62px;margin-top:10px">CHỦ QUÁN</div><div class="ital" style="font-size:34px;color:#6d655a">biết nhưng vẫn để khách dùng</div></div>
  <div class="stamp" id="a35St" style="left:1290px;top:740px;font-size:84px;padding:10px 24px;background:rgba(251,248,241,.85)">CHỨA CHẤP</div>
  <div class="abs lbl" id="a35V" style="left:1300px;top:900px;font-size:28px;letter-spacing:2px">CHỦ QUÁN LĨNH 7 NĂM TÙ (SƠ THẨM)</div>
  ${srcTag('Nguồn: Công an Nhân dân, 30/7/2026',150,1010)}`,
 upd(t,o){cam(o.cam,t,375.8,392.7,1,1.03);fade($('a35T'),t,376.08,.4);fade($('a35S'),t,at('đà',379),.4);
  const r=at('đặt',380.4);pop($('a35R'),t,r-.6,.45,-.5,60,'paper_slide');pop($('a35G'),t,r,.4,0,20);
  const d=at('rủ',382.6);const p=eIO(P(t,d,1));$('a35D').style.opacity=t>d?1:0;$('a35D').style.transform=`translateY(${360*p}px)`;if(t>d)sfx('paper_slide',d,.5);
  const c=at('chủ',387.2);pop($('a35O'),t,c-.1,.45,0,40);slap($('a35St'),t,at('chứa',390),-5);fade($('a35V'),t,at('chứa',390)+.8,.4)}});

// ===== 36: Argentina truy tố =====
scene({n:36,s:392.7,e:405.6,tr:'U',html:`
  <div class="abs" style="inset:0;opacity:.6">${worldMap('a36W','#E3D8C2','#C6B9A0')}</div>
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="a36Ln" d="M${MAPS.wpts.HCM[0]} ${MAPS.wpts.HCM[1]} Q 1100 1000 ${MAPS.wpts.AR[0]} ${MAPS.wpts.AR[1]}" stroke="#C9302A" stroke-width="6" fill="none" stroke-dasharray="16 12"/></svg>
  <div class="pin" id="a36Pin" style="left:${MAPS.wpts.AR[0]}px;top:${MAPS.wpts.AR[1]}px">${PIN()}</div>
  <div class="abs anton" id="a36T" style="left:150px;top:100px;font-size:84px">KHÔNG RIÊNG GÌ VIỆT NAM</div>
  ${['NHÂN VIÊN KHÁCH SẠN','NGƯỜI PHỤC VỤ QUÁN'].map((n,i)=>`<div class="card" id="a36c${i}" style="left:${820+i*470}px;top:250px;width:400px;height:460px;padding:20px;text-align:center">
    <div style="height:290px;background:${TONES[i+1]};display:flex;align-items:flex-end;justify-content:center;overflow:hidden">${ICON.person('#262321',2.6)}</div>
    <div class="anton" style="font-size:44px;margin-top:22px">${n}</div></div>`).join('')}
  <div class="stamp" id="a36St" style="left:1250px;top:120px;font-size:96px;padding:10px 26px;background:rgba(251,248,241,.85)">BỊ TRUY TỐ</div>
  <div class="card torn" id="a36N" style="left:600px;top:840px;width:1180px;height:140px;display:flex;align-items:center;justify-content:center"><div class="ital" style="font-size:46px">người đưa ma túy tới cũng có thể bị truy cứu</div></div>`,
 upd(t,o){cam(o.cam,t,392.7,405.6,1,1.03);fade($('a36T'),t,392.98,.4);
  const l=at('liam',395);draw($('a36Ln'),t,l-.6,1.2);$('a36Ln').style.strokeDasharray='16 12';$('a36Ln').style.opacity=t>l-.6?1:0;pop($('a36Pin'),t,at('argentina',396),.4,0,-80);
  [at('nhân',397.2),at('người',398.6)].forEach((a,i)=>pop($('a36c'+i),t,a-.1,.45,[-2,2][i],-60));
  slap($('a36St'),t,at('cáo',399.8),-6);slide($('a36NW'),t,at('tức',401.9),0,300,0,.45)}});

// ===== 37: Đà Nẵng 45 ngày =====
scene({n:37,s:405.6,e:418.6,html:`
  <div class="abs anton" id="a37T" style="left:150px;top:100px;font-size:84px">CHỈ RIÊNG ĐÀ NẴNG</div>
  <div class="abs lbl" id="a37S" style="left:154px;top:200px;font-size:32px;color:#8a8275">ĐỢT CAO ĐIỂM 45 NGÀY · QUÝ 3/2026</div>
  <div class="abs" style="left:300px;top:300px;width:1300px;height:640px">
   <div class="abs" style="left:0;right:0;bottom:100px;height:6px;background:#161412"></div>
   ${[['TỔ CHỨC SỬ DỤNG',128,'#C9302A'],['MUA BÁN',65,'#B8AE9C']].map(([n,v,c],i)=>`<div class="abs" style="left:${150+i*560}px;bottom:106px;width:340px;height:520px">
     <div class="abs" id="a37b${i}" style="left:0;right:0;bottom:0;height:0;background:${c}"></div>
     <div class="abs anton" id="a37v${i}" style="left:0;right:0;text-align:center;font-size:110px;color:${i?'#6d655a':'#C9302A'}">0</div></div>
    <div class="abs lbl" style="left:${150+i*560}px;width:340px;bottom:40px;text-align:center;font-size:32px;letter-spacing:2px">${n}</div>`).join('')}
   <div class="stamp" id="a37St" style="left:920px;top:20px;font-size:100px;padding:10px 26px;background:rgba(251,248,241,.85)">GẤP ĐÔI</div></div>
  ${srcTag('Nguồn: Tạp chí Luật sư Việt Nam (lsvn.vn)',150,1010)}`,
 upd(t,o){cam(o.cam,t,405.6,418.6,1,1.03);fade($('a37T'),t,405.88,.4);fade($('a37S'),t,at('bốn',409.1),.4);
  const a=at('một',412.9),b=at('gấp',416.2);
  [[a,128],[b,65]].forEach(([s,v],i)=>{const p=eOut(P(t,s,1.3));const h=v/128*480*p;$('a37b'+i).style.height=h+'px';$('a37v'+i).style.bottom=(h+10)+'px';$('a37v'+i).textContent=Math.round(v*p);$('a37v'+i).style.opacity=t>s?1:0});
  slap($('a37St'),t,b+.4,-6)}});

// ===== 38: bậc thang pháp lý =====
const ST=[['PHẠT HÀNH CHÍNH','+ quản lý tại địa phương 1 năm'],['XÁC ĐỊNH NGHIỆN','đi cai, lần đầu 24 tháng'],['DÙNG LẠI KHI ĐANG HOẶC VỪA CAI','tội hình sự: tù 2–3 năm'],['SONG SẮT','']];
scene({n:38,s:418.6,e:455.0,html:`
  <div class="abs anton" id="a38T" style="left:150px;top:90px;font-size:80px">LUẬT ĐẶT RA MỘT CÁI THANG</div>
  ${ST.map(([a,b],i)=>`<div class="abs" id="a38s${i}" style="left:${110+i*440}px;top:${830-i*170}px;width:440px;height:${250+i*170}px;background:${i==3?'#161412':['#E9DFCB','#DCCFB5','#CDBB98'][i]};border-top:8px solid #161412;border-right:3px solid rgba(0,0,0,.15)">
    <div class="abs" style="left:26px;top:20px;width:390px">
     <div class="lbl" style="font-size:24px;color:${i==3?'#F5CF2E':'#C9302A'}">BẬC ${i+1}</div>
     <div class="anton" style="font-size:${i==2?40:50}px;line-height:1.05;margin-top:6px;color:${i==3?'#F4EFE4':'#151515'}">${a}</div>
     <div class="ital" style="font-size:30px;margin-top:8px;color:#3b342c">${b}</div></div></div>`).join('')}
  <div class="abs" id="a38Bars" style="left:1460px;top:120px;width:360px;height:220px">${Array.from({length:6},(_,k)=>`<div class="abs" style="left:${k*66}px;top:0;width:20px;height:220px;background:#161412"></div>`).join('')}<div class="abs" style="left:0;right:0;top:0;height:20px;background:#161412"></div><div class="abs" style="left:0;right:0;top:110px;height:14px;background:#161412"></div></div>
  <div class="abs" id="a38P" style="left:285px;top:715px">${ICON.person('#C9302A',1)}</div>
  <div class="card" id="a38DN" style="left:700px;top:250px;width:600px;height:180px;padding:24px 30px;display:flex;align-items:center;gap:24px">
   <div class="anton" style="font-size:120px;color:#C9302A" id="a38N">99</div><div><div class="lbl" style="font-size:24px">VỤ Ở ĐÀ NẴNG</div><div class="ital" style="font-size:32px">theo tội danh mới, trong đợt cao điểm</div></div></div>
  ${srcTag('Luật Phòng, chống ma túy 2025 (Điều 24, 29) · Điều 256a Bộ luật Hình sự (từ 1/7/2025)',154,190)}`,
 upd(t,o){const q=[at('lần',423.8),at('xác',431.4),at('còn',437.3),at('song',453.3)];
  cam(o.cam,t,418.6,455,1,1.03,0,-20,0,10);
  fade($('a38T'),t,418.88,.4);
  ST.forEach((s,i)=>slide($('a38s'+i),t,q[i]-.3,0,700,0,.5));
  let px=0,py=0;for(let i=1;i<4;i++){const h=eIO(P(t,q[i]-.1,.5));px+=440*h;py-=170*h}
  const hop=Math.max(...[1,2,3].map(i=>Math.sin(Math.PI*P(t,q[i]-.1,.5))));$('a38P').style.opacity=t>q[0]+.2?1:0;$('a38P').style.transform=`translate(${px}px,${py-60*hop}px)`;
  const n=at('chín',447.4);pop($('a38DN'),t,n-.2,.45,0,-40);num($('a38N'),t,n,1,0,99);
  const bb=$('a38Bars');const pb=eOut(P(t,q[3]+.2,.4));bb.style.transform=`translateY(${-300*(1-pb)}px)`;bb.style.opacity=pb>0?1:0;if(t>q[3])sfx('impact_low',q[3]+.4,.6)}});

// ===== 39: lúc cô đơn nhất =====
scene({n:39,s:455.0,e:470.4,dark:true,html:`
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><defs><radialGradient id="spot" cx="50%" cy="100%" r="80%"><stop offset="0" stop-color="#FFF2C4" stop-opacity=".95"/><stop offset="1" stop-color="#FFF2C4" stop-opacity="0"/></radialGradient></defs>
   <path id="a39Sp" d="M900 0 L1020 0 L1300 900 L620 900Z" fill="url(#spot)"/><ellipse cx="960" cy="900" rx="340" ry="40" fill="#FFF2C4" opacity=".5" id="a39El"/>
   <rect x="0" y="900" width="1920" height="180" fill="#0e0d10"/></svg>
  <div class="abs" id="a39Pf" style="left:900px;top:650px">${ICON.person('#0e0d10',2.3)}</div>
  <div class="abs anton" id="a39Q" style="left:0;right:0;top:110px;text-align:center;font-size:84px;color:#F4EFE4">LÚC NÀO NGHỆ SĨ CÔ ĐƠN NHẤT?</div>
  <div class="card" id="a39A" style="left:150px;top:300px;width:420px;height:170px;display:flex;align-items:center;justify-content:center"><div class="anton" style="font-size:66px;color:#8a8275">VẮNG SHOW</div>
   <svg class="abs" style="left:0;top:0;overflow:visible" width="420" height="170"><path id="a39X" d="M30 140 L390 30" stroke="#C9302A" stroke-width="14" stroke-linecap="round"/></svg></div>
  <div class="abs" id="a39Ap" style="left:150px;top:560px;width:420px"><div class="lbl" style="font-size:30px;color:#F4EFE4;letter-spacing:2px">TIẾNG VỖ TAY</div>
   <div style="height:50px;border:5px solid #F4EFE4;margin-top:12px;position:relative"><div id="a39Ab" class="abs" style="left:0;top:0;bottom:0;width:100%;background:#F5CF2E"></div></div></div>
  <div class="abs" id="a39Rm" style="left:1400px;top:300px;width:380px;height:520px;background:#26242b;border:8px solid #4a4650">
   <div class="abs" style="left:40px;top:60px;width:300px;height:180px;background:#14131a;border:6px solid #4a4650"></div>
   <div class="abs" style="left:30px;bottom:40px;width:320px;height:110px;background:#3a3742;border-radius:10px"></div>
   <div class="abs" style="left:150px;bottom:150px">${ICON.person('#0e0d10',.9)}</div>
   <div class="abs lbl" style="left:0;right:0;bottom:-50px;text-align:center;font-size:28px;color:#C8BFAE;letter-spacing:2px">PHÒNG KHÁCH SẠN</div></div>`,
 upd(t,o){cam(o.cam,t,455,470.4,1,1.04);
  const sp=455.28;const off=at('vừa',465.1);const lit=P(t,sp,.4)*(1-P(t,off+.3,1.2));
  $('a39Sp').style.opacity=lit;$('a39El').style.opacity=.5*lit;$('a39Pf').style.opacity=.4+.6*lit;
  fade($('a39Q'),t,at('bạn',461.2),.4);pop($('a39A'),t,at('không',463.9),.4,-2,30);draw($('a39X'),t,at('vắng',464.4)+.2,.3);
  const ap=at('tiếng',467);fade($('a39Ap'),t,ap-.5,.4);$('a39Ab').style.width=(100-100*eIO(P(t,ap,1.2)))+'%';
  slide($('a39Rm'),t,at('căn',468)-.3,500,0,0,.5)}});

// ===== 40: hào quang & áp lực =====
scene({n:40,s:470.4,e:492.2,html:`
  <div class="card torn" id="a40Q" style="left:150px;top:110px;width:1620px;height:380px;padding:50px 70px">
   <div class="lbl" style="font-size:26px;color:#8a8275">MỘT NAM NGHỆ SĨ HÀI HÀNG ĐẦU</div>
   <div class="ital" style="font-size:60px;line-height:1.25;margin-top:18px" id="a40QT"></div>
   <div class="src" style="right:70px;bottom:24px">Nguồn: SGGP</div></div>
  <div class="card torn" id="a40P" style="left:150px;top:560px;width:1620px;height:420px;padding:50px 70px">
   <div class="lbl" style="font-size:26px;color:#C9302A">TIỀN PHONG · NGƯỜI TRONG NGHỀ TÂM SỰ</div>
   ${['luôn phải giữ hình ảnh hoàn hảo','căng thẳng kéo dài','sợ bị tụt lại phía sau'].map((n,i)=>`<div class="abs" id="a40r${i}" style="left:70px;top:${120+i*95}px;display:flex;align-items:center;gap:22px"><div style="width:22px;height:22px;background:#161412;border-radius:50%"></div><span class="hl anton" style="font-size:64px"><span class="mark" id="a40m${i}"></span>${n.toUpperCase()}</span></div>`).join('')}
   <div class="src" style="right:70px;bottom:24px">Tiền Phong, 15/5/2026</div></div>`,
 upd(t,o){cam(o.cam,t,470.4,492.2,1,1.03);slide($('a40QW'),t,470.68,0,-500,-.8,.5);
  const a=at('ai',473.6);typeT($('a40QT'),t,a,'“…ai thích tiền, thích hào quang thì cứ lên đây nếm thử bốn chữ hào quang rực rỡ đi rồi sẽ biết nó là cái gì.”',C(1)*(118/(at('gì',480.8)-a+.3)),false);
  slide($('a40PW'),t,at('tiền',481.2)-.2,0,500,.8,.5);
  [at('giữ',484.6),at('căng',487.3),at('sợ',489.3)].forEach((x,i)=>{fade($('a40r'+i),t,x-.25,.3,0);sweep($('a40m'+i),t,x,.5)})}});

// ===== 41: chuyên gia VOV =====
scene({n:41,s:492.2,e:513.1,html:`
  <div class="abs lbl" id="a41T" style="left:150px;top:100px;font-size:34px">CHUYÊN GIA TÂM LÝ · BÁO VOV DẪN LỜI</div>
  ${[['LẦM TƯỞNG','sống trong hào quang thì hạnh phúc hơn','#8a8275'],['THỰC TẾ LÂM SÀNG','cô đơn, cảm xúc kéo dài','#C9302A']].map(([a,b,c],i)=>`<div class="card torn" id="a41c${i}" style="left:${150+i*830}px;top:170px;width:790px;height:260px;padding:40px 50px">
    <div class="anton" style="font-size:66px;color:${c}">${a}</div><div class="ital" style="font-size:46px;margin-top:12px">${b}</div>
    ${i==0?`<svg class="abs" style="left:0;top:0;overflow:visible" width="790" height="260"><path id="a41X" d="M40 220 L750 40" stroke="#C9302A" stroke-width="10" stroke-linecap="round"/></svg>`:''}</div>`).join('')}
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="a41L" d="M150 620 C 400 610, 520 640, 700 720 S 900 900, 1000 900 S 1180 800, 1250 640 S 1350 560, 1450 600" stroke="#161412" stroke-width="8" fill="none" stroke-linecap="round"/>
   <path id="a41Fake" d="M1000 900 C 1080 780, 1150 620, 1250 520" stroke="#F5CF2E" stroke-width="8" fill="none" stroke-dasharray="14 12" stroke-linecap="round"/></svg>
  <div class="abs lbl" id="a41Y" style="left:150px;top:540px;font-size:26px;color:#8a8275;letter-spacing:2px">TÂM LÝ</div>
  <div class="abs" id="a41Ma" style="left:930px;top:920px"><div class="tape" style="position:relative;font-size:52px;background:#C9302A">MA TÚY</div></div>
  <div class="abs" id="a41F" style="left:1430px;top:540px;width:460px">
   <div class="lbl" style="font-size:24px;color:#6d655a;letter-spacing:2px">CẢM GIÁC KHÔNG CÒN:</div>
   ${['mệt mỏi','sợ hãi','tự ti','áp lực phải hoàn hảo'].map((n,i)=>`<div class="ital" id="a41f${i}" style="position:absolute;left:0;top:${50+i*62}px;font-size:40px;white-space:nowrap">${n}</div>`).join('')}</div>`,
 upd(t,o){cam(o.cam,t,492.2,513.1,1,1.03);fade($('a41T'),t,492.48,.4);
  const a=at('lầm',496.9),b=at('thực',500.2);slide($('a41c0W'),t,a-.3,-400,0,-1,.45);slide($('a41c1W'),t,b-.3,400,0,1,.45);draw($('a41X'),t,b+.4,.35);
  const l=at('cô',502.1);draw($('a41L'),t,l-.4,2.2);fade($('a41Y'),t,l-.4,.4);
  const m=at('ma',505.2);pop($('a41Ma'),t,m,.4,-3,40);draw($('a41Fake'),t,m+.8,1);$('a41Fake').style.strokeDasharray='14 12';$('a41Fake').style.opacity=t>m+.8?1:0;
  const fs=[at('mệt',508.3),at('sợ',509.7),at('tự',510.4),at('áp',511)];fade($('a41F'),t,fs[0]-.4,.3,0);
  fs.forEach((x,i)=>{const e=$('a41f'+i);const p=eOut(P(t,x-.1,.3));e.style.opacity=p*(1-.6*P(t,x+.7,.6));e.style.textDecoration=t>x+.5?'line-through':'none'})}});

// ===== 42: Trúc Phương =====
const TP=[['2021','tò mò dùng thử'],['','dừng lại'],['','buồn chuyện tình cảm'],['','mua ma túy về dùng lại']];
scene({n:42,s:513.1,e:536.3,html:`
  <div class="abs lbl" id="a42T" style="left:150px;top:100px;font-size:34px">LỜI KHAI TẠI TÒA · CHUYÊN ÁN VN10</div>
  <div class="card" id="a42P" style="left:150px;top:170px;width:340px;height:420px">${photo('A07.jpg','50% 30%')}</div>
  <div class="abs" id="a42N" style="left:540px;top:200px"><div class="anton" style="font-size:80px;line-height:1">NGUYỄN ĐỖ<br>TRÚC PHƯƠNG</div>
   <div class="ital" style="font-size:40px;margin-top:14px;color:#6d655a">từng được gọi là “cô tiên từ thiện”</div></div>
  <div class="stamp" id="a42S" style="left:1290px;top:220px;font-size:76px;padding:10px 24px;background:rgba(251,248,241,.85)"><div style="font-size:34px;letter-spacing:4px">SƠ THẨM</div>6 NĂM TÙ</div>
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="a42L" d="M200 790 H1760" stroke="#161412" stroke-width="7" stroke-linecap="round"/></svg>
  ${TP.map(([y,n],i)=>`<div class="abs" id="a42s${i}" style="left:${150+i*420}px;top:690px;width:400px;text-align:center">
    <div class="anton" style="font-size:46px;height:56px;color:#C9302A">${y}</div><div class="dot" style="position:relative;margin:12px auto 0;width:52px;height:52px;background:${i==3?'#C9302A':'#161412'}"></div>
    <div class="ital" style="font-size:42px;margin-top:22px">${n}</div></div>`).join('')}
  <div class="card torn" id="a42E" style="left:300px;top:930px;width:1320px;height:110px;display:flex;align-items:center;justify-content:center;gap:40px">
   <div class="anton" style="font-size:44px;color:#8a8275;text-decoration:line-through">TIỆC TÙNG</div><div class="anton" style="font-size:44px;color:#8a8275;text-decoration:line-through">AI RỦ RÊ</div>
   <span class="hl anton" style="font-size:52px"><span class="mark" id="a42M"></span>MỘT NỖI BUỒN RIÊNG</span></div>`,
 upd(t,o){cam(o.cam,t,513.1,536.3,1,1.02);fade($('a42T'),t,513.38,.4);
  const n=at('nguyễn',516.4);pop($('a42P'),t,n-.2,.45,-2,-60);fade($('a42N'),t,n,.4);slap($('a42S'),t,at('sáu',520.1),-5);
  const y=at('2021',523.5);draw($('a42L'),t,y-.6,1.4);
  [y,at('dừng',525.5),at('buồn',527.8),at('mua',529)].forEach((a,i)=>fade($('a42s'+i),t,a-.15,.35,20));
  const e=at('không',530.5);slide($('a42EW'),t,e-.2,0,300,0,.45);sweep($('a42M'),t,at('nỗi',533.4),.5)}});

// ===== 43: hát đơn vs ban nhạc =====
scene({n:43,s:536.3,e:555.1,html:`
  <div class="abs" id="a43A" style="left:0;top:0;width:1920px;height:1080px">
   <div class="abs lbl" id="a43T" style="left:150px;top:100px;font-size:34px">GẦN <span style="color:#C9302A">1.500</span> NGÔI SAO NHẠC POP &amp; ROCK</div>
   ${[['HÁT ĐƠN',1,'#C9302A'],['BAN NHẠC',4,'#161412']].map(([n,k,c],i)=>`<div class="abs" id="a43g${i}" style="left:${260+i*760}px;top:200px;width:560px;text-align:center">
     <div style="height:130px;display:flex;justify-content:center;align-items:flex-end">${ICON.people(k,c)}</div><div class="anton" style="font-size:54px;margin-top:10px">${n}</div></div>`).join('')}
   <div class="abs" style="left:260px;top:430px;width:1320px;height:520px"><div class="abs" style="left:0;right:0;bottom:70px;height:6px;background:#161412"></div>
    ${[0,1].map(i=>`<div class="abs" id="a43b${i}" style="left:${170+i*760}px;bottom:76px;width:220px;height:0;background:${i?'#B8AE9C':'#C9302A'}"></div><div class="abs anton" id="a43v${i}" style="left:${150+i*760}px;width:260px;text-align:center;font-size:90px;color:${i?'#6d655a':'#C9302A'}">${i?'1×':'2×'}</div>`).join('')}
    <div class="abs lbl" style="left:0;bottom:10px;font-size:26px;color:#6d655a;letter-spacing:2px">NGUY CƠ CHẾT SỚM</div></div>
   <div class="card torn" id="a43N" style="left:1040px;top:250px;width:0;height:0"></div>
   ${srcTag('Nguồn: Bellis và cs., BMJ Open 2012',150,1010)}</div>
  <div class="abs" id="a43B" style="left:0;top:0;width:1920px;height:1080px">
   <svg class="abs" style="left:560px;top:190px" width="800" height="520" viewBox="0 0 800 520"><path id="a43Mt" d="M40 500 L330 120 L420 220 L520 80 L760 500Z" fill="#C7D2BC" stroke="#161412" stroke-width="7" stroke-linejoin="round"/>
    ${[[260,'a43t0'],[400,'a43t1'],[540,'a43t2']].map(([x,id])=>`<g id="${id}"><rect x="${x-12}" y="420" width="24" height="80" fill="#7a5a3a"/><path d="M${x} 270 L${x+70} 430 H${x-70}Z" fill="#4F7D52" stroke="#161412" stroke-width="5"/></g>`).join('')}</svg>
   <div class="abs ital" id="a43P1" style="left:0;right:0;top:760px;text-align:center;font-size:58px">Một cây làm chẳng nên non,</div>
   <div class="abs ital" id="a43P2" style="left:0;right:0;top:850px;text-align:center;font-size:58px">ba cây chụm lại nên hòn núi cao</div></div>`,
 upd(t,o){cam(o.cam,t,536.3,555.1,1,1.03);
  const B=at('chuyện',549.4);const sw=eIO(P(t,B-.4,.6));$('a43A').style.transform=`translateY(${-1100*sw}px)`;$('a43B').style.transform=`translateY(${1100*(1-sw)}px)`;if(t>B)sfx('whoosh',B-.4,.5);
  fade($('a43T'),t,536.58,.4);const s=at('hát',540);pop($('a43g0'),t,s-.2,.45,0,40);pop($('a43g1'),t,at('ban',541.6)-.2,.45,0,40);
  const g=at('gấp',543.6);[[g,2],[at('ban',544)+.2,1]].forEach(([a,v],i)=>{const p=eOut(P(t,i?g:g-.2,1));const h=170*v*p;$('a43b'+i).style.height=h+'px';$('a43v'+i).style.bottom=(76+h+10)+'px';$('a43v'+i).style.opacity=p});
  [0,1,2].forEach(i=>pop($('a43t'+i),t,at('một',549.9)+.3+i*.35,.4,0,60,i?0:'pop'));fade($('a43P1'),t,at('một',549.9),.4);fade($('a43P2'),t,at('ba',551.8),.4)}});

// ===== 44: hát đơn – không ai dám nói thật =====
scene({n:44,s:555.1,e:564.2,dark:true,html:`
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><ellipse cx="960" cy="860" rx="420" ry="60" fill="#FFF2C4" opacity=".35"/><rect x="0" y="880" width="1920" height="200" fill="#0e0d10"/></svg>
  <div class="abs" id="a44S" style="left:880px;top:560px">${ICON.person('#F4EFE4',3)}</div>
  ${[0,1,2,3,4].map(i=>{const x=[300,560,1260,1480,620][i],y=[700,560,560,700,330][i];return `<div class="abs" id="a44c${i}" style="left:${x}px;top:${y}px">${ICON.person('#6d655a',1.3)}
    <div class="abs" id="a44b${i}" style="left:30px;top:-90px;width:110px;height:76px;background:#FBF8F1;border-radius:30px;display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:40px;color:#8a8275">…</div></div>`}).join('')}
  <div class="abs anton" id="a44T" style="left:150px;top:100px;font-size:72px;color:#F4EFE4">XUNG QUANH LÀ EKIP ĂN LƯƠNG CỦA MÌNH</div>
  <div class="abs lbl" id="a44D" style="left:1120px;top:320px;font-size:34px;color:#F5CF2E;letter-spacing:2px">AI DÁM NÓI THẬT?</div>`,
 upd(t,o){cam(o.cam,t,555.1,564.2,1,1.05);pop($('a44S'),t,555.38,.45,0,40);
  const e=at('xung',558.8);fade($('a44T'),t,e,.4);[0,1,2,3,4].forEach(i=>pop($('a44c'+i),t,e+.2+i*.12,.4,0,30,i?0:'pop'));
  const d=at('dám',561.2);[0,1,2,3,4].forEach(i=>pop($('a44b'+i),t,d+i*.08,.3,0,10,0));fade($('a44D'),t,d+.3,.4);
  const tr=at('trượt',563);const p=eIO(P(t,tr-.2,1));$('a44S').style.transform=`translate(${90*p}px,${40*p}px) rotate(${14*p}deg)`}});

// ===== 45: Amy & CLB 27 =====
scene({n:45,s:564.2,e:578.9,html:`
  <div class="card" id="a45A" style="left:150px;top:110px;width:520px;height:720px">${photo('A12.jpg','50% 25%')}
   <div class="tape" style="left:-16px;bottom:50px;font-size:52px;transform:rotate(-3deg)">AMY WINEHOUSE</div></div>
  <div class="card torn" id="a45R" style="left:150px;top:870px;width:620px;height:150px;display:flex;align-items:center;justify-content:center;gap:24px">
   <div class="anton" style="font-size:66px">“REHAB”</div><div class="ital" style="font-size:38px;color:#6d655a">(Trại cai nghiện)</div></div>
  <div class="abs anton" id="a45N" style="left:860px;top:200px;font-size:520px;line-height:1;color:#C9302A">27</div>
  <div class="abs lbl" id="a45Y" style="left:880px;top:740px;font-size:36px">TUỔI RA ĐI</div>
  ${[['A13.jpg','JIMI HENDRIX','50% 30%'],['A14.jpg','JANIS JOPLIN','50% 20%'],['A15.jpg','KURT COBAIN','50% 20%']].map(([f,n,pos],i)=>`<div class="card" id="a45p${i}" style="left:1620px;top:${110+i*300}px;width:240px;height:260px">${photo(f,pos)}
    <div class="tape" style="left:-10px;bottom:-14px;font-size:28px">${n}</div></div>`).join('')}
  <div class="stamp" id="a45C" style="left:860px;top:840px;font-size:84px;padding:10px 26px;background:rgba(251,248,241,.85)">“CÂU LẠC BỘ 27”</div>`,
 upd(t,o){cam(o.cam,t,564.2,578.9,1,1.03);pop($('a45A'),t,564.48,.5,-2,-80);
  slide($('a45RW'),t,at('trại',567.5)-.3,0,300,0,.45);const n=at('hai',570.4);pop($('a45N'),t,n-.1,.5,-4,0);fade($('a45Y'),t,n+.3,.4);if(t>n)sfx('impact_low',n,.5);
  [at('jimi',572.6),at('janis',574.2),at('kurt',575.3)].forEach((a,i)=>pop($('a45p'+i),t,a-.1,.4,[3,-2,2][i],-50));
  slap($('a45C'),t,at('câu',577.2),-4)}});

// ===== 46: không có tuổi 27 đặc biệt =====
scene({n:46,s:578.9,e:594.4,html:`
  <div class="abs lbl" id="a46T" style="left:150px;top:100px;font-size:34px">NHÓM NHÀ THỐNG KÊ KIỂM TRA LỜI ĐỒN</div>
  <div class="abs" id="a46C" style="left:200px;top:200px;width:1500px;height:680px">
   <svg class="abs" style="left:0;top:0" width="1500" height="680" viewBox="0 0 1500 680">
    <rect id="a46Bd" x="160" y="40" width="700" height="560" fill="#F5CF2E" opacity=".35"/>
    <path d="M60 600 H1460" stroke="#161412" stroke-width="6"/><path d="M60 40 V600" stroke="#161412" stroke-width="6"/>
    <path id="a46L" d="M60 520 C 120 500, 150 260, 260 230 S 700 220, 860 300 S 1200 470, 1460 500" stroke="#C9302A" stroke-width="9" fill="none" stroke-linecap="round"/>
    <path d="M60 560 C 400 555, 900 545, 1460 530" stroke="#B8AE9C" stroke-width="7" fill="none" stroke-dasharray="14 10"/>
    <g id="a46M"><path d="M550 40 V600" stroke="#161412" stroke-width="5" stroke-dasharray="10 8"/><rect x="490" y="0" width="120" height="70" fill="#161412"/><text x="550" y="52" text-anchor="middle" font-family="Anton" font-size="52" fill="#F4EFE4">27</text></g>
    <path id="a46X" d="M480 80 L620 -10" stroke="#C9302A" stroke-width="12" stroke-linecap="round"/>
    ${[20,25,30,35,40].map((a,i)=>`<text x="${60+i*350}" y="650" text-anchor="middle" font-family="Fira" font-weight="700" font-size="34" fill="#2A2622">${a}</text>`).join('')}</svg>
   <div class="abs lbl" style="left:900px;top:330px;font-size:26px;letter-spacing:2px;color:#C9302A">NGHỆ SĨ NỔI TIẾNG</div>
   <div class="abs lbl" style="left:1100px;top:600px;font-size:24px;letter-spacing:2px;color:#8a8275">NGƯỜI BÌNH THƯỜNG</div>
   <div class="abs ital" id="a46Q" style="left:180px;top:450px;font-size:36px">quãng tuổi trẻ ngay sau khi nổi tiếng</div></div>
  <div class="abs lbl" style="left:120px;top:880px;font-size:24px;color:#6d655a;letter-spacing:2px">TUỔI → · ĐƯỜNG MINH HỌA XU HƯỚNG</div>
  <div class="card torn" id="a46N" style="left:520px;top:930px;width:1240px;height:110px;display:flex;align-items:center;justify-content:center"><div class="ital" style="font-size:44px" id="a46NT">không phải một con số định mệnh</div></div>
  ${srcTag('Nguồn: Wolkewitz và cs., BMJ 2011',150,1010)}`,
 upd(t,o){cam(o.cam,t,578.9,594.4,1,1.02);fade($('a46T'),t,579.18,.4);fade($('a46C'),t,579.4,.4,0);
  draw($('a46L'),t,579.8,1.8);fade($('a46M'),t,580.6,.3,0);draw($('a46X'),t,at('chẳng',582.6)+.3,.35);
  const q=at('quãng',585.6);$('a46Bd').style.opacity=.35*eOut(P(t,q-.3,.6));fade($('a46Q'),t,q,.4);
  const n=at('định',589.6);slide($('a46NW'),t,at('tức',588.4),0,300,0,.45);$('a46NT').textContent=t>at('mà',590.8)?'mà là những gì xảy ra quanh họ khi bỗng nổi tiếng':'không phải một con số định mệnh'}});

// ===== 47: ACE ≥4 → ~10× =====
scene({n:47,s:594.4,e:616.5,html:`
  <div class="abs anton" id="a47T" style="left:150px;top:100px;font-size:78px">VẾT THƯƠNG TỪ TRƯỚC KHI NỔI TIẾNG</div>
  <div class="abs lbl" id="a47S" style="left:154px;top:195px;font-size:30px;color:#8a8275">TRẢI NGHIỆM BẤT LỢI THỜI THƠ ẤU</div>
  ${[['BỊ BẠO HÀNH','<path d="M100 170 C 20 110, 10 60, 50 40 C 75 28, 95 45, 100 60 C 105 45, 125 28, 150 40 C 190 60, 180 110, 100 170Z" fill="#E8A29B" stroke="#161412" stroke-width="7"/><path d="M100 60 L88 95 L110 110 L95 150" stroke="#161412" stroke-width="7" fill="none"/>'],
     ['BỐ MẸ LY HÔN','<path d="M30 90 L95 35 V170 H30Z" fill="#E7C77E" stroke="#161412" stroke-width="7"/><path d="M110 35 L175 90 V170 H110Z" fill="#E7C77E" stroke="#161412" stroke-width="7" transform="translate(10 6) rotate(6 140 100)"/>'],
     ['NGƯỜI THÂN NGHIỆN RƯỢU','<path d="M85 20 H115 V60 C115 80 140 85 140 110 V175 H60 V110 C60 85 85 80 85 60Z" fill="#B9CED6" stroke="#161412" stroke-width="7"/><rect x="60" y="115" width="80" height="35" fill="#FBF8F1" stroke="#161412" stroke-width="5"/>']].map(([n,svg],i)=>`
   <div class="card" id="a47i${i}" style="left:${150+i*300}px;top:280px;width:260px;height:300px;display:flex;flex-direction:column;align-items:center;padding-top:26px">
    <svg width="200" height="190" viewBox="0 0 200 190">${svg}</svg><div class="lbl" style="font-size:22px;letter-spacing:1px;margin-top:10px;white-space:normal;text-align:center;width:220px">${n}</div></div>`).join('')}
  <div class="abs" style="left:1100px;top:250px;width:700px;height:620px">
   <div class="abs" style="left:0;right:0;bottom:90px;height:6px;background:#161412"></div>
   ${[['0 TRẢI NGHIỆM','#B8AE9C'],['TỪ 4 TRỞ LÊN','#C9302A']].map(([n,c],i)=>`<div class="abs" id="a47b${i}" style="left:${70+i*330}px;bottom:96px;width:220px;height:0;background:${c}"></div>
    <div class="abs anton" id="a47v${i}" style="left:${50+i*330}px;width:260px;text-align:center;font-size:${i?110:70}px;color:${i?'#C9302A':'#6d655a'}">${i?'~10×':'1×'}</div>
    <div class="abs lbl" style="left:${30+i*330}px;width:300px;bottom:40px;text-align:center;font-size:26px;letter-spacing:2px">${n}</div>`).join('')}
   <div class="abs lbl" style="left:0;top:-40px;font-size:24px;color:#6d655a;letter-spacing:2px;white-space:normal;width:700px">NGUY CƠ DÙNG MA TÚY Ở MỨC CÓ VẤN ĐỀ</div></div>
  <div class="abs" id="a47H" style="left:150px;top:640px;width:900px"><span class="hl ital" style="font-size:84px;white-space:normal;display:inline-block;line-height:1.15"><span class="mark" id="a47M"></span>không phải để vui, mà để bớt đau</span></div>
  ${srcTag('Nguồn: Hughes và cs., Lancet Public Health 2017',150,1010)}`,
 upd(t,o){cam(o.cam,t,594.4,616.5,1,1.03);fade($('a47T'),t,594.68,.4);fade($('a47S'),t,at('trải',597.6),.4);
  [at('bạo',600.2),at('bố',601.4),at('người',602.9)].forEach((a,i)=>pop($('a47i'+i),t,a-.15,.45,[-3,2,-2][i],60));
  const b0=at('phân',604.3),b1=at('mười',610.7);
  [[b0+.5,40],[b1-.3,400]].forEach(([a,h],i)=>{const p=eOut(P(t,a,i?1.2:.6));$('a47b'+i).style.height=h*p+'px';$('a47v'+i).style.bottom=(96+h*p+10)+'px';$('a47v'+i).style.opacity=p});
  const v=at('với',612.3);fade($('a47H'),t,v-.2,.4,20);sweep($('a47M'),t,at('bớt',615.2),.5)}});
