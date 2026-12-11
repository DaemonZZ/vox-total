// ===== shared builders =====
function trapRow(p,y,labels){ // 4 face-down trap cards
 let h='';for(let i=0;i<4;i++){const x=210+i*390;
  h+=`<div class="abs" id="${p}t${i}" style="left:${x}px;top:${y}px;width:330px;height:430px;perspective:1400px">
   <div class="abs" id="${p}f${i}" style="inset:0;transform-style:preserve-3d">
    <div class="card" style="inset:0;backface-visibility:hidden;background:#2B2724;display:flex;align-items:center;justify-content:center">
      <div class="abs" style="inset:16px;border:3px dashed rgba(244,239,228,.35)"></div>
      <div class="anton" style="font-size:190px;color:#F4EFE4">${i+1}</div>
      <div class="abs" id="${p}q${i}" style="right:26px;top:20px;font-family:Anton;font-size:96px;color:#E0473E;opacity:0">?</div></div>
    <div class="card" style="inset:0;backface-visibility:hidden;transform:rotateY(180deg);background:#FBF8F1;padding:34px 28px;text-align:center">
      <div class="lbl" style="font-size:34px;color:#C9302A">BẪY ${i+1}</div>
      <div style="height:5px;background:#161412;margin:16px 40px 26px"></div>
      <div class="anton" style="font-size:${labels&&labels[i]&&labels[i].length>12?58:78}px;line-height:1.08;color:#151515">${labels?labels[i]||'':''}</div></div>
   </div></div>`}
 return h}
function flip(el,t,a){const p=eIO(P(t,a,.6));if(t>=a)sfx('paper_tear',a,.4);el.style.transform=`rotateY(${p*180}deg)`}
function vnMap(id,scale,fill){const M=MAPS;return `<svg class="abs" id="${id}" width="${940*scale}" height="${980*scale}" viewBox="-20 -10 940 980" style="overflow:visible">
  <g fill="#E6DCC8" stroke="#B9AD96" stroke-width="1.5">${M.vnNeighbors.map(d=>`<path d="${d}"/>`).join('')}</g>
  <path d="${M.vn}" fill="${fill||'#C9B48A'}" stroke="#2A2622" stroke-width="3"/>
  <g fill="#2A2622" font-family="Fira" font-weight="700" font-size="22" letter-spacing="1">
   <circle cx="${M.vpts.HS[0]}" cy="${M.vpts.HS[1]}" r="5"/><circle cx="${M.vpts.HS[0]+14}" cy="${M.vpts.HS[1]+10}" r="3.5"/><circle cx="${M.vpts.HS[0]-10}" cy="${M.vpts.HS[1]+14}" r="3"/>
   <text x="${M.vpts.HS[0]-70}" y="${M.vpts.HS[1]-18}">QĐ. HOÀNG SA</text>
   <circle cx="${M.vpts.TS[0]}" cy="${M.vpts.TS[1]}" r="4"/><circle cx="${M.vpts.TS[0]-22}" cy="${M.vpts.TS[1]+16}" r="3.5"/><circle cx="${M.vpts.TS[0]+16}" cy="${M.vpts.TS[1]+22}" r="3"/><circle cx="${M.vpts.TS[0]-6}" cy="${M.vpts.TS[1]-20}" r="3"/>
   <text x="${M.vpts.TS[0]-80}" y="${M.vpts.TS[1]-34}">QĐ. TRƯỜNG SA</text></g></svg>`}
function vp(k,scale,ox,oy){const p=MAPS.vpts[k];return [ox+(p[0]+20)*scale,oy+(p[1]+10)*scale]}
function worldMap(id,land,stroke){return `<svg class="abs" id="${id}" width="1920" height="1080" viewBox="0 0 1920 1080" style="left:0;top:0;overflow:visible">
  <g fill="${land||'#D9CDB5'}" stroke="${stroke||'#A89B82'}" stroke-width="1">${MAPS.world.map(c=>`<path d="${c.d}"/>`).join('')}</g>
  <path d="${MAPS.worldVN}" fill="#C9302A"/></svg>`}
const PIN=c=>`<svg viewBox="0 0 30 40" width="30" height="40"><path d="M15 39 C15 39 2 22 2 14 A13 13 0 0 1 28 14 C28 22 15 39 15 39Z" fill="${c||'#C9302A'}" stroke="#161412" stroke-width="2"/><circle cx="15" cy="14" r="5" fill="#FBF8F1"/></svg>`;

// ===== 1: 2026 – bốn nghệ sĩ =====
scene({n:1,s:0,e:5.8,html:`
  <div class="abs lbl" id="aLbl" style="left:170px;top:236px;font-size:40px">CHỈ RIÊNG NĂM</div>
  <div class="card torn" id="aYear" style="left:150px;top:300px;width:640px;height:360px;display:flex;align-items:center;justify-content:center">
    <div class="anton" style="font-size:300px;margin-top:-10px">2026</div></div>
  <div id="aSil">${['short','long','cap','bun'].map((k,i)=>`<div class="card" id="as${i}" style="left:${870+i*205}px;top:300px;width:190px;height:250px;padding:10px">${sil(k,TONES[i])}
   <div class="abs" style="left:-14px;top:-14px;width:46px;height:46px;border-radius:50%;background:#161412;color:#F4EFE4;font-family:Anton;font-size:28px;display:flex;align-items:center;justify-content:center">${i+1}</div></div>`).join('')}</div>
  <div class="abs lbl" id="aCap" style="left:870px;top:236px;font-size:34px">4 NGHỆ SĨ VIỆT</div>
  <div class="stamp" id="aStamp" style="left:960px;top:560px;font-size:110px;background:rgba(251,248,241,.55)">BỊ ĐIỀU TRA</div>
  <div class="card torn" id="aStrip" style="left:330px;top:770px;width:1260px;height:150px;display:flex;align-items:center;justify-content:center">
    <div class="ital" style="font-size:70px">vì liên quan tới <span class="hl"><span class="mark" id="aMark"></span>ma túy</span></div></div>`,
 upd(t,o){const la=P(t,0,6);o.cam.style.transform=`scale(${1+0.07*eIO(la)}) translate(${-18*la}px,${-8*la}px)`;
  fade($('aLbl'),t,0.2,.4);
  {const w=$('aYearW');slap(w,t,1.0,0,1.3);w.style.transformOrigin='470px 480px';$('aYear').style.transform='rotate(-3deg)'}
  [0,1,2,3].forEach(i=>pop($('as'+i),t,1.95+i*.17,.45,[-4,3,-2,4][i],-80));
  fade($('aCap'),t,2.65,.35);slap($('aStamp'),t,3.3,-5);
  slide($('aStripW'),t,3.9,0,300,0,.45);sweep($('aMark'),t,at('ma',4.5),.38)}});

// ===== 2: ca sĩ, diễn viên =====
scene({n:2,s:5.8,e:10.3,html:`
  <div class="card torn" id="bMic" style="left:250px;top:150px;width:580px;height:470px">
    <div class="abs" style="inset:22px;background:#E7C77E"></div>
    <svg class="abs" style="left:140px;top:40px" width="300" height="390" viewBox="0 0 300 390">
      <rect x="95" y="20" width="110" height="180" rx="55" fill="#222"/><rect x="95" y="20" width="110" height="180" rx="55" fill="url(#dots)"/>
      <g stroke="#555" stroke-width="5"><line x1="100" y1="70" x2="200" y2="70"/><line x1="96" y1="105" x2="204" y2="105"/><line x1="98" y1="140" x2="202" y2="140"/></g>
      <path d="M60 150 Q60 260 150 260 Q240 260 240 150" fill="none" stroke="#222" stroke-width="16" stroke-linecap="round"/>
      <rect x="141" y="258" width="18" height="80" fill="#222"/><rect x="90" y="334" width="120" height="22" rx="8" fill="#222"/></svg>
    <div class="tape" style="left:40px;bottom:44px;font-size:52px;transform:rotate(-4deg)">CA SĨ</div></div>
  <div class="card torn" id="bClap" style="left:1090px;top:170px;width:580px;height:470px">
    <div class="abs" style="inset:22px;background:#B9CED6"></div>
    <svg class="abs" style="left:110px;top:70px" width="360" height="330" viewBox="0 0 360 330">
      <rect x="20" y="120" width="320" height="200" rx="8" fill="#222"/><rect x="20" y="120" width="320" height="200" rx="8" fill="url(#dots)"/>
      <g fill="#F4EFE4"><rect x="40" y="170" width="280" height="10"/><rect x="40" y="215" width="200" height="10"/><rect x="40" y="260" width="240" height="10"/></g>
      <g id="clapArm" transform="rotate(-28 24 112)"><rect x="20" y="70" width="320" height="44" rx="4" fill="#222"/>
        <g fill="#F4EFE4"><path d="M50 70h40l-30 44h-40z"/><path d="M130 70h40l-30 44h-40z"/><path d="M210 70h40l-30 44h-40z"/><path d="M290 70h40l-30 44h-40z"/></g></g>
      <circle cx="24" cy="112" r="9" fill="#888"/></svg>
    <div class="tape" style="right:40px;bottom:40px;font-size:52px;transform:rotate(3deg)">DIỄN VIÊN</div></div>
  <div class="card torn" id="bWave" style="left:250px;top:700px;width:580px;height:150px">
    <svg class="abs" style="left:30px;top:45px" width="60" height="60"><circle cx="30" cy="30" r="29" fill="#C9302A"/><path d="M23 17 L44 30 L23 43Z" fill="#fff"/></svg>
    <div id="bBars" class="abs" style="left:110px;top:25px;width:440px;height:100px;display:flex;align-items:center;gap:7px">${'<i style="display:block;width:6px;background:#161412;border-radius:3px"></i>'.repeat(34)}</div></div>
  <div class="abs" id="bFilmWrap" style="left:1090px;top:700px;width:580px;height:150px;overflow:hidden;box-shadow:0 14px 28px rgba(40,25,10,.28)">
    <div id="bFilm" class="abs" style="left:0;top:0;height:150px;width:2400px;background:#1b1b1b">${Array.from({length:60},(_,i)=>`<div class="abs" style="left:${i*40+12}px;top:10px;width:18px;height:14px;background:#EDE6D6;border-radius:3px"></div><div class="abs" style="left:${i*40+12}px;bottom:10px;width:18px;height:14px;background:#EDE6D6;border-radius:3px"></div>`).join('')}${Array.from({length:14},(_,i)=>`<div class="abs" style="left:${i*170+10}px;top:36px;width:150px;height:78px;background:${TONES[i%5]};opacity:.9"></div>`).join('')}</div></div>
  <div class="abs lbl" id="bL1" style="left:262px;top:870px;font-size:30px">NGHE NHẠC</div>
  <div class="abs lbl" id="bL2" style="left:1102px;top:870px;font-size:30px">XEM PHIM</div>`,
 upd(t,o){const lb=P(t,5.6,4.8);o.cam.style.transform=`scale(${1.02+0.05*eIO(lb)}) translate(${20-40*lb}px,0)`;
  const a1=at('ca',5.8),a2=at('diễn',6.3);
  {const w=$('bMicW');pop(w,t,a1,.5,-2,60);w.style.transformOrigin='540px 385px'}
  {const w=$('bClapW');pop(w,t,a2,.5,2.5,60);w.style.transformOrigin='1380px 405px'}
  {const p=P(t,a2+.33,.14);if(t>a2)sfx('stamp',a2+.33,.4);$('clapArm').setAttribute('transform',`rotate(${-28+28*eOut(p)} 24 112)`)}
  const a3=at('nghe',7.5),a4=at('xem',8.5);
  {const w=$('bWaveW');const p=eOut(P(t,a3-.2,.4));sfx('paper_slide',a3-.2,.5);w.style.opacity=p>0?1:0;w.style.transform=`translateY(${(1-p)*260}px)`;
   [...$('bBars').children].forEach((b,i)=>{b.style.height=(12+(p>0?(Math.abs(Math.sin(t*7+i*.7))*.6+rnd(i+Math.floor(t*10))*.4)*80*p:0))+'px'})}
  {const p=eOut(P(t,a4-.2,.4));$('bFilmWrap').style.opacity=p>0?1:0;$('bFilmWrap').style.transform=`translateY(${(1-p)*260}px) rotate(1deg)`;$('bFilm').style.transform=`translateX(${-((t*120)%170)-170}px)`}
  fade($('bL1'),t,a3,.3);fade($('bL2'),t,a4,.3)}});

// ===== 3: VN10 – Chi Dân, An Tây =====
scene({n:3,s:10.3,e:14.4,html:`
  <div class="card" id="cDoc" style="left:130px;top:90px;width:960px;height:1040px;padding:80px 90px">
    <div style="font-family:Fira;font-weight:500;font-size:26px;letter-spacing:9px;color:#8a8275">HỒ SƠ VỤ ÁN</div>
    <div class="serif" style="font-size:84px;margin-top:6px">CHUYÊN ÁN <span style="position:relative;display:inline-block">VN10
      <svg class="abs" style="left:-26px;top:-8px;overflow:visible" width="250" height="116" viewBox="0 0 280 130">
        <path id="cCircP" d="M150 8 C 60 2, 6 30, 12 70 C 18 112, 120 128, 200 118 C 268 108, 286 60, 250 28 C 222 6, 170 4, 120 12" fill="none" stroke="#C9302A" stroke-width="7" stroke-linecap="round"/></svg></span></div>
    <div style="height:4px;background:#161412;margin:24px 0 10px"></div>
    <div class="bars"><i style="width:92%"></i><i style="width:78%"></i></div>
    <div style="margin:34px 0 10px;display:flex;align-items:baseline;gap:28px"><span style="font-family:Fira;font-weight:500;font-size:34px;color:#8a8275">Bị cáo:</span>
      <span class="hl serif" style="font-size:66px"><span class="mark" id="cM1"></span>Chi Dân</span></div>
    <div class="bars"><i style="width:85%"></i><i style="width:60%"></i></div>
    <div style="margin:34px 0 10px;display:flex;align-items:baseline;gap:28px"><span style="font-family:Fira;font-weight:500;font-size:34px;color:#8a8275">Bị cáo:</span>
      <span class="hl serif" style="font-size:66px"><span class="mark" id="cM2"></span>An Tây</span></div>
    <div class="bars"><i style="width:90%"></i><i style="width:70%"></i><i style="width:82%"></i></div>
    <div class="stamp" id="cStamp" style="right:60px;top:600px;font-size:92px;padding:12px 28px 16px"><div style="font-size:44px;letter-spacing:6px;margin-bottom:6px">LĨNH ÁN</div>SƠ THẨM</div></div>
  <div class="card" id="cP1" style="left:1170px;top:140px;width:290px;height:370px">${photo('A01.jpg','50% 20%')}<div class="tape" style="left:-10px;bottom:-18px;font-size:38px;transform:rotate(-3deg)">CHI DÂN</div></div>
  <div class="card" id="cP2" style="left:1490px;top:300px;width:290px;height:370px">${photo('A02.jpg','50% 18%')}<div class="tape" style="left:-10px;bottom:-18px;font-size:38px;transform:rotate(2deg)">AN TÂY</div></div>`,
 upd(t,o){const lc=P(t,10.1,4.4);o.cam.style.transform=`scale(${0.98+0.08*eIO(lc)})`;o.cam.style.transformOrigin='40% 30%';
  $('cDoc').style.transform='rotate(-1.2deg)';
  const a1=at('chi',10.3),a2=at('an',11);
  sweep($('cM1'),t,a1,.4);sweep($('cM2'),t,a2,.4);pop($('cP1'),t,a1-.1,.45,-3,-60);pop($('cP2'),t,a2-.1,.45,3,-60);
  slap($('cStamp'),t,at('lĩnh',11.8),8);draw($('cCircP'),t,at('vn10',12.5),.5)}});

// ===== 4: đang bị điều tra =====
scene({n:4,s:14.4,e:21.2,html:`
  <div class="abs" style="inset:0;background:#B48A55;mix-blend-mode:multiply;opacity:.45"></div>
  <div class="abs" id="dHead" style="left:0;right:0;top:92px;text-align:center"><span class="hl anton" style="font-size:84px;letter-spacing:3px"><span class="mark" id="dMark"></span>ĐANG BỊ ĐIỀU TRA</span></div>
  <svg class="abs" style="left:0;top:0;z-index:5;overflow:visible" width="1920" height="1080"><path id="dString" d="M400 268 Q 680 330 960 262 Q 1240 330 1520 268" fill="none" stroke="#B3221C" stroke-width="5" stroke-linecap="round"/></svg>
  ${[['MIU LÊ','A03.jpg','50% 18%'],['LONG NHẬT','A04.jpg','50% 22%'],['KIỀU THANH','A05.jpg','50% 25%']].map(([n,f,pos],i)=>`
   <div class="card" id="dc${i}" style="left:${250+i*560}px;top:250px;width:300px;height:400px;padding:14px 14px 0">
    <div style="position:relative;height:300px"><div class="phwrap" style="inset:0"><img class="ph" src="img/${f}" style="object-position:${pos}"></div></div>
    <div class="tape" style="left:20px;right:20px;bottom:24px;text-align:center;font-size:${n.length>9?38:44}px;transform:rotate(${[-2,1.5,-1][i]}deg)">${n}</div>
    <div class="abs" style="left:136px;top:4px;width:28px;height:28px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#F06A5E,#A3170F 70%);box-shadow:0 4px 6px rgba(0,0,0,.4)"></div></div>`).join('')}
  <div class="card torn" id="dStrip" style="left:330px;top:860px;width:1260px;height:130px;display:flex;align-items:center;padding-left:50px">
    <svg width="54" height="74" viewBox="0 0 54 74" style="flex:none"><path d="M4 4h46M4 70h46M8 4c0 22 38 22 38 33S8 48 8 70M46 4c0 22-38 22-38 33s38 11 38 33" fill="none" stroke="#161412" stroke-width="5" stroke-linecap="round"/><path id="dSand" d="M14 62 L40 62 L27 50Z" fill="#C9302A"/></svg>
    <div id="dType" class="ital" style="font-size:56px;margin-left:34px;white-space:pre"></div></div>`,
 upd(t,o){const ld=P(t,14.2,7);o.cam.style.transform=`scale(${1+0.06*eIO(ld)})`;o.cam.style.transformOrigin='50% 40%';
  [at('miu',14.4),at('long',15.5),at('kiều',16.3)].forEach((a,i)=>pop($('dc'+i),t,a-.05,.5,[-3,2,-2][i],-120));
  draw($('dString'),t,at('kiều',16.3)+.5,.6);
  const a=at('điều',17);fade($('dHead'),t,14.68,.35,-30);sweep($('dMark'),t,a,.45);
  const b=at('vẫn',18);slide($('dStripW'),t,b-.25,0,260,0,.4);typeT($('dType'),t,b,'Vẫn chờ kết luận của cơ quan chức năng',21);
  $('dSand').setAttribute('transform',`rotate(${(Math.floor(t)%2)*180} 27 37)`)}});

// ===== 5: bình luận =====
const CMTS=[['Thu Hà','Lại nữa à…',38],['minhkhoa_99','Buồn thật sự',21],['Tuấn Nguyễn','Có tiền, có danh, có tất cả rồi sao còn dại thế?',0],['Lan Phương','Tiếc cho tài năng',12]];
scene({n:5,s:21.2,e:27.6,html:`
  <div class="card torn" id="eNews" style="left:120px;top:110px;width:820px;height:560px;padding:56px 60px">
    <div class="lbl" style="font-size:24px;color:#C9302A">GIẢI TRÍ · PHÁP LUẬT</div>
    <div class="serif" style="font-size:64px;line-height:1.12;margin-top:22px">Thêm một nghệ sĩ bị điều tra vì liên quan tới ma túy</div>
    <div class="bars" style="margin-top:30px"><i style="width:92%"></i><i style="width:84%"></i><i style="width:66%"></i></div>
    <div class="src" style="left:60px;bottom:30px">Dựng lại minh họa</div></div>
  <div class="card" id="eBox" style="left:1000px;top:90px;width:800px;height:900px;padding:40px 44px;background:#FFFDF8">
    <div class="lbl" style="font-size:26px;letter-spacing:3px">BÌNH LUẬN</div><div style="height:3px;background:#E2DACB;margin:16px 0 8px"></div>
    ${CMTS.map(([n,c,l],i)=>`<div class="abs" id="ec${i}" style="left:44px;right:44px;top:${110+i*190}px;height:170px;display:flex;gap:22px">
      <div style="flex:none;width:70px;height:70px;border-radius:50%;background:${TONES[i]};display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:34px;color:#2A2622">${n[0].toUpperCase()}</div>
      <div style="flex:1"><div style="font-family:Fira;font-weight:700;font-size:28px;color:#2A2622">${n}</div>
       <div style="font-family:Fira;font-weight:500;font-size:${l?32:40}px;color:#2A2622;margin-top:6px;line-height:1.25">${l?c:`<span class="hl" style="white-space:normal;display:inline-block"><span class="mark" id="eMark" style="top:4%;bottom:2%"></span><span id="eTxt"></span></span>`}</div>
       <div style="font-family:Fira;font-weight:500;font-size:24px;color:#8a8275;margin-top:10px">♥ <span id="el${i}">${l}</span> · Trả lời</div></div></div>`).join('')}
    <div class="src" style="left:44px;bottom:22px">Bình luận minh họa, tên hư cấu</div></div>`,
 upd(t,o){cam(o.cam,t,21,28,1,1.05,0,-20,0,-10);
  slide($('eNewsW'),t,21.2,-200,0,-1.5,.5);slide($('eBox'),t,at('bên',21.5)+.2,0,300,1,.5);
  [0,1,3].forEach((i,k)=>fade($('ec'+i),t,22.3+k*.35,.3));
  const a=at('có',24.1);fade($('ec2'),t,a-.3,.3);
  const s='Có tiền, có danh, có tất cả rồi sao còn dại thế?';const n=Math.floor(C((t-a)/(at('thế',26)+.3-a))*s.length);$('eTxt').textContent=s.slice(0,n);
  sweep($('eMark'),t,at('dại',26),.5);
  num($('el2'),t,a+.5,3,0,12400,v=>v<1000?Math.round(v):(v/1000).toFixed(1)+'K');
  $('ec2').style.transform=`scale(${1+.04*eOut(P(t,at('dại',26),.3))})`}});

// ===== 6: thế giới, nửa thế kỷ =====
scene({n:6,s:27.7,e:31.5,tr:'U',html:`
  <div class="abs" id="fMap" style="inset:0;transform-origin:${MAPS.wpts.VN[0]}px ${MAPS.wpts.VN[1]}px">${worldMap('fW')}</div>
  ${['US','UK'].map((k,i)=>`<div class="pin" id="fp${i}" style="left:${MAPS.wpts[k][0]}px;top:${MAPS.wpts[k][1]}px">${PIN('#161412')}</div>`).join('')}
  <div class="card torn" id="fYear" style="left:560px;top:830px;width:800px;height:170px;display:flex;align-items:center;justify-content:center;gap:30px">
   <div class="anton" style="font-size:110px" id="fY">1970</div><div class="anton" style="font-size:80px;color:#C9302A">→</div><div class="anton" style="font-size:110px">2026</div></div>
  <div class="tape" id="fTag" style="left:690px;top:760px;font-size:50px;transform:rotate(-2deg)">HƠN NỬA THẾ KỶ</div>`,
 upd(t,o){const z=eIO(P(t,27.6,2.6));$('fMap').style.transform=`scale(${lerp(5,1,z)}) translate(${lerp(-(MAPS.wpts.VN[0]-960)/5*0,0,z)}px,0)`;
  const pin=at('thế',27.8);[0,1].forEach(i=>pop($('fp'+i),t,pin+.4+i*.2,.4,0,-40));
  slide($('fYearW'),t,29.2,0,260,0,.45);num($('fY'),t,29.4,1.8,1970,2026);
  pop($('fTag'),t,at('nửa',30),.4,-2,-20)}});

// ===== 7: Prince 2016 =====
scene({n:7,s:31.6,e:43.7,html:`
  <div class="card" id="gP" style="left:200px;top:120px;width:560px;height:780px">${photo('A10.jpg','50% 25%')}
    <div class="abs" id="gDark" style="inset:12px;background:#000;opacity:0"></div>
    <div class="tape" id="gName" style="left:-20px;bottom:40px;font-size:66px;transform:rotate(-3deg)">PRINCE</div></div>
  <div class="stamp" id="gYr" style="left:600px;top:80px;font-size:120px;padding:10px 26px;background:rgba(251,248,241,.6)">2016</div>
  <div class="abs lbl" id="gRich" style="left:880px;top:150px;font-size:34px;letter-spacing:4px">NGHỆ SĨ GIÀU NHẤT NƯỚC MỸ</div>
  <div class="abs" id="gPillW" style="left:960px;top:260px;width:760px;height:480px;perspective:1600px">
   <div class="abs" id="gPill" style="inset:0;transform-style:preserve-3d">
    <div class="card" style="inset:0;backface-visibility:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px">
      <svg width="330" height="140" viewBox="0 0 330 140"><g transform="rotate(-12 165 70)"><rect x="25" y="35" width="280" height="80" rx="40" fill="#F4EFE4" stroke="#161412" stroke-width="7"/><path d="M165 35 V115" stroke="#161412" stroke-width="6"/><path d="M65 35 h100 v80 h-100 a40 40 0 0 1 0 -80z" fill="#E7C77E"/></g></svg>
      <div class="anton" style="font-size:86px">THUỐC GIẢM ĐAU</div></div>
    <div class="card" style="inset:0;backface-visibility:hidden;transform:rotateY(180deg);display:flex;align-items:center;justify-content:center;background:#FBF8F1">
      <div class="stamp" style="position:relative;font-size:150px;transform:rotate(-6deg)">HÀNG GIẢ</div></div></div></div>
  <div class="abs ital" id="gNote" style="left:980px;top:790px;font-size:48px;width:760px">như ông vẫn làm suốt nhiều năm</div>
  <div class="abs lbl" id="gDate" style="left:230px;top:930px;font-size:34px;color:#6d655a">21/4/2016</div>`,
 upd(t,o){cam(o.cam,t,31.6,43.7,1,1.06,0,-10,0,0);
  pop($('gP'),t,31.7,.5,-2,-80);slap($('gYr'),t,at('2016',31.6),-6);fade($('gRich'),t,at('giàu',33),.4);
  const pl=at('thuốc',35.5);slide($('gPillW'),t,pl-.2,400,0,2,.5);fade($('gNote'),t,at('như',37.3),.4);
  flip($('gPill'),t,at('giả',39.5)-.25);
  const pr=at('prince',41);fade($('gName'),t,pr-.1,.3,30);$('gName').style.transform+=' rotate(-3deg)';
  const dk=at('tỉnh',41.5);$('gDark').style.opacity=.55*eIO(P(t,dk-.6,1.4));fade($('gDate'),t,dk,.6,10)}});

// ===== 8: hồ sơ, 4 bẫy =====
scene({n:8,s:43.9,e:52.5,html:`
  ${['TRONG NƯỚC','NGOÀI NƯỚC'].map((n,i)=>`<div class="abs" id="hF${i}" style="left:${300+i*720}px;top:180px;width:600px;height:420px">
    <svg class="abs" style="left:0;top:0" width="600" height="420" viewBox="0 0 600 420"><path d="M10 40 h200 l30 30 h350 v340 h-580z" fill="${i?'#C9B48A':'#D9B28A'}" stroke="#7a6548" stroke-width="3"/>
     <rect x="40" y="10" width="480" height="380" fill="#FBF8F1" transform="rotate(${i?3:-3} 280 200)"/><rect x="10" y="90" width="580" height="320" fill="${i?'#C9B48A':'#D9B28A'}" stroke="#7a6548" stroke-width="3"/></svg>
    <div class="tape" style="left:150px;top:220px;font-size:56px;transform:rotate(${i?2:-2}deg)">${n}</div></div>`).join('')}
  <div class="abs" id="hRow" style="left:0;top:0;width:1920px;height:1080px">${trapRow('h',560)}</div>
  <div class="abs lbl" id="hCap" style="left:0;right:0;top:470px;text-align:center;font-size:40px">BỐN CÁI BẪY</div>`,
 upd(t,o){const fs=at('lật',44);[0,1].forEach(i=>pop($('hF'+i),t,fs+i*.5+(i?at('ngoài',45.3)-fs-.5:0),.5,i?2:-2,80,'paper_rustle'));
  const b=at('bốn',49.5);const sh=eIO(P(t,b-.6,.7));[0,1].forEach(i=>{$('hF'+i).style.transform+=` translateY(${-140*sh}px) scale(${1-.3*sh})`});
  [0,1,2,3].forEach(i=>slide($('ht'+i),t,b-.3+i*.15,0,500,[-3,2,-2,3][i],.45));fade($('hCap'),t,b,.4);
  pop($('hq3'),t,at('cuối',51.4),.4,8,0);const w=Math.sin(t*14)*3*P(t,at('cuối',51.4),.3);$('ht3').style.transform+=` rotate(${w}deg)`}});

// ===== 9: CTA – mèo (cat composited later) =====
scene({n:9,s:52.6,e:60.4,html:`
  <div class="abs" style="left:250px;top:930px;width:520px;height:60px;border-radius:50%;background:radial-gradient(ellipse,rgba(60,40,20,.35),transparent 70%)" id="iSh"></div>
  <div class="abs lbl" id="iCh" style="left:1080px;top:170px;font-size:36px;color:#8a8275">KÊNH</div>
  <div class="abs anton" id="iName" style="left:1076px;top:220px;font-size:120px">TÊN KÊNH</div>
  <div class="card torn" id="iTopic" style="left:1080px;top:390px;width:700px;height:150px;display:flex;align-items:center;justify-content:center"><div class="ital" style="font-size:48px">chất gây nghiện &amp; bộ não</div></div>
  <div class="card" id="iLike" style="left:1080px;top:640px;width:330px;height:130px;display:flex;align-items:center;justify-content:center;gap:20px;border-radius:65px">
    <svg width="64" height="64" viewBox="0 0 24 24"><path d="M2 21h4V9H2v12zm20-11c0-1.1-.9-2-2-2h-6.3l1-4.6v-.3c0-.4-.2-.8-.4-1.1L13.2 1 6.6 7.6C6.2 8 6 8.5 6 9v10c0 1.1.9 2 2 2h9c.8 0 1.5-.5 1.8-1.2l3-7.1c.1-.2.2-.5.2-.7v-2z" fill="#161412" id="iLikeI"/></svg>
    <div class="anton" style="font-size:58px" id="iLikeT">THÍCH</div></div>
  <div class="card" id="iSub" style="left:1450px;top:640px;width:400px;height:130px;display:flex;align-items:center;justify-content:center;border-radius:65px;background:#C9302A">
    <div class="anton" style="font-size:62px;color:#FBF8F1" id="iSubT">ĐĂNG KÝ</div></div>
  <div class="abs" id="iCur" style="left:1700px;top:820px;width:80px;height:80px"><svg viewBox="0 0 40 40" width="80" height="80"><path d="M8 4 L8 32 L15 25 L20 36 L25 34 L20 23 L30 23Z" fill="#FBF8F1" stroke="#161412" stroke-width="2.5" stroke-linejoin="round"/></svg></div>`,
 upd(t,o){const a=at('nếu',54.8);fade($('iCh'),t,a-.3,.4);fade($('iName'),t,a-.15,.4);slide($('iTopicW'),t,at('chất',56.4)-.1,400,0,-1,.45);
  pop($('iLike'),t,at('nhấn',57.5)-.4,.45,0,60);pop($('iSub'),t,at('nhấn',57.5)-.25,.45,0,60);
  const l=at('thích',58),s=at('đăng',58.5);
  const cx=lerp(lerp(1700,1240,eIO(P(t,l-.5,.45))),1650,eIO(P(t,s-.5,.45))),cy=lerp(lerp(840,700,eIO(P(t,l-.5,.45))),700,1);
  $('iCur').style.opacity=t>l-.8?1:0;$('iCur').style.transform=`translate(${cx-1700}px,${cy-820}px)`;
  const pl=P(t,l,.15),ps=P(t,s,.15);if(t>l)sfx('pop',l,.8);if(t>s)sfx('pop',s,.8);
  $('iLike').style.transform+=` scale(${1-.08*Math.sin(Math.PI*pl)})`;if(pl>0){$('iLike').style.background='#161412';$('iLikeI').setAttribute('fill','#FBF8F1');$('iLikeT').style.color='#FBF8F1'}else{$('iLike').style.background='#FBF8F1';$('iLikeI').setAttribute('fill','#161412');$('iLikeT').style.color='#151515'}
  $('iSub').style.transform+=` scale(${1-.08*Math.sin(Math.PI*ps)})`;if(ps>0){$('iSub').style.background='#6d655a';$('iSubT').textContent='ĐÃ ĐĂNG KÝ ✓';$('iSubT').style.fontSize='48px'}else{$('iSub').style.background='#C9302A';$('iSubT').textContent='ĐĂNG KÝ';$('iSubT').style.fontSize='62px'}}});

// ===== 10: cá biệt hay vết dầu loang =====
scene({n:10,s:60.4,e:66.4,html:`
  <div class="abs anton" id="jQ" style="left:0;right:0;top:90px;text-align:center;font-size:120px">MỘT CÂU HỎI</div>
  <div class="card torn" id="jA" style="left:190px;top:280px;width:680px;height:500px;display:flex;align-items:center;justify-content:center;flex-direction:column">
    <div class="anton" style="font-size:130px">CÁ BIỆT</div><div class="ital" style="font-size:44px;color:#6d655a;margin-top:10px">một hai trường hợp</div></div>
  <div class="abs anton" id="jOr" style="left:910px;top:470px;font-size:90px;color:#C9302A">?</div>
  <div class="card torn" id="jB" style="left:1050px;top:280px;width:680px;height:500px;overflow:hidden">
    <svg class="abs" style="left:0;top:0" width="680" height="500"><g filter="url(#rough)"><circle id="jInk" cx="340" cy="300" r="0" fill="#1d1a17" opacity=".88"/></g>
      <circle id="jDrop" cx="340" cy="-40" r="16" fill="#1d1a17"/></svg>
    <div class="abs anton" id="jBT" style="left:0;right:0;top:150px;text-align:center;font-size:110px;line-height:1">VẾT DẦU<br>LOANG</div></div>`,
 upd(t,o){cam(o.cam,t,60.4,66.4,1,1.05);fade($('jQ'),t,60.68,.4);
  const a=at('cá',63),b=at('vết',64.3);slide($('jAW'),t,a-.2,-300,0,-2,.45);slide($('jBW'),t,b-.35,300,0,2,.45);pop($('jOr'),t,b-.1,.35,0,0);
  const dp=P(t,b+.3,.35);$('jDrop').setAttribute('cy',lerp(-40,300,dp*dp));$('jDrop').style.opacity=dp<1?1:0;if(t>b+.65)sfx('impact_low',b+.65,.4);
  const r=eOut(P(t,b+.65,1.4));$('jInk').setAttribute('r',r*420);$('jBT').style.color=r>.45?'#FBF8F1':'#151515'}});

// ===== 11–12: timeline 2018–2026 =====
const TL=[[2018,1],[2019,0],[2020,0],[2021,0],[2022,1],[2023,1],[2024,3],[2025,2],[2026,4]];
scene({n:11,s:66.6,e:88.0,html:`
  <div class="abs anton" id="kHead" style="left:150px;top:120px;font-size:96px">CÁ BIỆT HAY VẾT DẦU LOANG?</div>
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="kLine" d="M150 640 H1770" stroke="#161412" stroke-width="7" stroke-linecap="round"/></svg>
  ${TL.map(([y,n],i)=>{const x=200+i*190;return `<div class="abs" id="ky${i}" style="left:${x-70}px;top:665px;width:140px;text-align:center;font-family:Anton;font-size:48px;color:${n?'#151515':'#B8AE9C'}">${y}</div>
    <div class="abs" style="left:${x-3}px;top:622px;width:6px;height:36px;background:#161412"></div>
    ${Array.from({length:n},(_,k)=>`<div class="dot" id="kd${i}_${k}" style="left:${x-30}px;top:${545-k*78}px;width:60px;height:60px;background:${y===2026?'#C9302A':'#161412'};box-shadow:0 6px 10px rgba(0,0,0,.25)"></div>`).join('')}
    ${n?'':`<div class="abs" id="kg${i}" style="left:${x-20}px;top:560px;width:40px;height:6px;background:#C8BFAE"></div>`}`}).join('')}
  <div class="abs ital" id="kCap" style="left:0;right:0;top:790px;text-align:center;font-size:50px">gần như năm nào cũng có một cái tên mới</div>
  <div class="abs anton" id="k4" style="left:1680px;top:120px;font-size:150px;color:#C9302A">4</div>
  <div class="card" id="kNote" style="left:250px;top:330px;width:420px;height:250px;background:#F7E27A;padding:30px;transform-origin:20% 0">
    <div class="abs" style="left:150px;top:-22px;width:120px;height:40px;background:rgba(220,220,210,.75);transform:rotate(-4deg)"></div>
    <div class="anton" style="font-size:54px;line-height:1.05">KỂ KỸ Ở<br>PHẦN SAU</div><div class="ital" style="font-size:34px;margin-top:12px" id="kNote2">cuộc vui → bi kịch</div></div>`,
 upd(t,o){const z=eIO(P(t,81.2,1.4));o.cam.style.transformOrigin='200px 600px';o.cam.style.transform=`scale(${lerp(1,1.45,z)}) translate(${lerp(0,90,z)}px,${lerp(0,-40,z)}px)`;
  fade($('kHead'),t,66.88,.4);draw($('kLine'),t,67.0,1.6);
  TL.forEach(([y,n],i)=>{fade($('ky'+i),t,69.6+i*.12,.3,10)});fade($('kCap'),t,at('gần',75),.4);$('kCap').style.opacity*=1-P(t,81,.5);
  const y0=at('2018',73),y1=at('mới',76.5);
  TL.forEach(([y,n],i)=>{if(y===2026)return;const a=lerp(y0,y1,i/7);for(let k=0;k<n;k++)pop($(`kd${i}_${k}`),t,a+k*.12,.35,0,-40);if(!n)fade($('kg'+i),t,a,.3,0)});
  const f=at('bốn',80);for(let k=0;k<4;k++)pop($(`kd8_${k}`),t,f-.35+k*.13,.35,0,-60);pop($('k4'),t,f,.4,-4,0,0);
  const nt=at('vụ',81.2);slap($('kNote'),t,nt+.4,-4,1.4);fade($('kNote2'),t,at('cuộc',84.5),.4)}});

// ===== 13: livestream nghịch lý =====
scene({n:13,s:88.0,e:107.0,html:`
  <div class="stamp" id="lNg" style="left:150px;top:90px;font-size:90px;padding:10px 26px">NGHỊCH LÝ</div>
  <div class="abs" id="lPh" style="left:640px;top:120px;width:470px;height:900px;background:#161412;border-radius:60px;padding:22px;box-shadow:0 30px 50px rgba(0,0,0,.35)">
   <div class="abs" style="inset:22px;border-radius:42px;overflow:hidden;background:#DCE6E7">
    <div class="abs" style="left:0;right:0;top:0;height:420px;background:linear-gradient(#BFD3D6,#E8EFEF)"></div>
    <svg class="abs" style="left:150px;top:120px" width="130" height="130"><rect x="45" y="5" width="40" height="120" fill="#C9302A"/><rect x="5" y="45" width="120" height="40" fill="#C9302A"/></svg>
    <div class="abs" style="left:24px;top:24px;background:#E0302A;color:#fff;font-family:Fira;font-weight:800;font-size:26px;padding:4px 14px;border-radius:6px">LIVE</div>
    <div class="abs" style="left:120px;top:24px;background:rgba(0,0,0,.45);color:#fff;font-family:Fira;font-weight:700;font-size:26px;padding:4px 14px;border-radius:6px">👁 <span id="lV">0</span></div>
    <div class="abs" style="left:24px;right:24px;top:300px;font-family:Fira;font-weight:800;font-size:34px;color:#161412;text-align:center">XÉT NGHIỆM MA TÚY<br>CÔNG KHAI</div>
    <div class="abs" id="lChat" style="left:20px;right:20px;top:430px;height:300px;overflow:hidden"><div id="lChatIn" class="abs" style="left:0;right:0;top:0">
     ${['Chờ kết quả 👀','Ủng hộ anh','Minh bạch vậy là tốt','Sao phải làm vậy?','Mong là âm tính','Chờ kết quả 👀','Ủng hộ anh','Kết quả sao rồi?'].map(c=>`<div style="background:rgba(255,255,255,.85);border-radius:18px;padding:10px 16px;margin:10px 0;font-family:Fira;font-weight:500;font-size:26px;color:#2A2622">${c}</div>`).join('')}</div></div>
    <div class="card" id="lRes" style="left:40px;right:40px;top:560px;height:220px;display:flex;align-items:center;justify-content:center;flex-direction:column">
      <div class="lbl" style="font-size:24px">KẾT QUẢ</div><div class="anton" style="font-size:96px;color:#2F7D4F">ÂM TÍNH</div></div></div></div>
  <div class="card torn" id="lQ" style="left:1180px;top:300px;width:620px;height:300px;padding:40px">
    <div class="lbl" style="font-size:24px;color:#8a8275">BÁO CHÍ GỌI ĐÓ LÀ</div><div class="serif" style="font-size:58px;line-height:1.15;margin-top:14px">“nghịch lý của showbiz”</div></div>
  <div class="abs" id="lBal" style="left:1000px;top:120px;width:820px;height:840px">
   ${[['CÀNG NHIỀU NGHỆ SĨ','bị phát hiện liên quan ma túy','#161412'],['NGƯỜI KHÔNG LIÊN QUAN','càng phải chứng minh trong sạch','#C9302A']].map(([a,b,c],i)=>`
    <div class="abs" style="left:${i*420}px;bottom:0;width:380px;height:800px">
     <div class="abs" id="lb${i}" style="left:90px;width:200px;bottom:250px;height:0;background:${c}"></div>
     <svg class="abs" id="la${i}" style="left:140px;bottom:270px" width="100" height="100" viewBox="0 0 100 100"><path d="M50 8 L90 60 H64 V96 H36 V60 H10Z" fill="${c}"/></svg>
     <div class="abs" style="left:0;right:0;bottom:120px;text-align:center" ><div class="lbl" style="font-size:30px;letter-spacing:2px">${a}</div><div class="ital" style="font-size:32px;margin-top:8px;white-space:normal">${b}</div></div></div>`).join('')}
   <div class="abs" style="left:0;right:0;bottom:240px;height:6px;background:#161412"></div></div>`,
 upd(t,o){cam(o.cam,t,88,107,1,1.04);slap($('lNg'),t,88.3,-4);
  const ph=at('livestream',90.6);const B=at('khi',100.6);
  {const p=eOut(P(t,ph-.4,.5));const q=eIO(P(t,B-.4,.8));$('lPh').style.opacity=p;$('lPh').style.transform=`translateY(${(1-p)*900}px) translateX(${-420*q}px) rotate(${-2*q}deg) scale(${1-.12*q})`;if(t>ph)sfx('paper_slide',ph-.4,.6)}
  num($('lV'),t,ph,8,0,48300,v=>v<1000?Math.round(v):(v/1000).toFixed(1)+'K');
  $('lChatIn').style.transform=`translateY(${-((Math.max(0,t-ph))*38)%360}px)`;
  pop($('lRes'),t,at('trong',95.4),.45,-3,40);
  {const a=at('báo',98.1);slide($('lQW'),t,a-.2,500,0,2,.45);const q=P(t,B-.4,.4);$('lQW').style.opacity=t<a-.2?0:1-q}
  fade($('lBal'),t,B-.1,.4);
  const g0=eIO(P(t,at('càng',101.6),2)),g1=eIO(P(t,at('lại',104.5)-.2,2));
  [g0,g1].forEach((g,i)=>{$('lb'+i).style.height=(40+340*g)+'px';$('la'+i).style.bottom=(270+340*g)+'px';$('la'+i).style.opacity=g>0?1:0})}});

// ===== 14: 90% =====
scene({n:14,s:107.0,e:123.1,tr:'U',html:`
  <div class="abs anton" id="mT" style="left:150px;top:110px;font-size:80px">TRÊN MẠNG LAN TRUYỀN MỘT CON SỐ</div>
  <div class="abs" id="mBig" style="left:120px;top:170px;width:1000px;height:600px;transform-origin:0 50%">
   <div class="anton" style="font-size:460px;letter-spacing:-6px"><span id="mN">0</span>%</div>
   <div class="ital" style="font-size:48px;margin-top:-20px;white-space:nowrap">nghệ sĩ dùng chất cấm để “thăng hoa”</div>
   <div class="stamp" id="mSt" style="left:360px;top:200px;font-size:110px;padding:10px 26px;background:rgba(251,248,241,.9)">KHÔNG RÕ NGUỒN</div></div>
  <div class="card torn" id="mN2" style="left:1150px;top:250px;width:640px;height:330px;display:flex;flex-direction:column;align-items:center;justify-content:center">
   <svg width="120" height="108" viewBox="0 0 120 108"><path d="M60 6 L114 102 H6Z" fill="#F5CF2E" stroke="#161412" stroke-width="6" stroke-linejoin="round"/><rect x="55" y="38" width="10" height="36" fill="#161412"/><circle cx="60" cy="86" r="6" fill="#161412"/></svg>
   <div class="ital" style="font-size:50px;margin-top:12px">ma túy = “bình thường”</div></div>
  <div class="abs" id="mFear" style="left:1200px;top:660px;width:560px">
   <div class="lbl" style="font-size:34px">NỖI SỢ</div>
   <div style="height:60px;border:5px solid #161412;margin-top:14px;position:relative;background:#FBF8F1"><div id="mFb" class="abs" style="left:0;top:0;bottom:0;width:100%;background:#C9302A"></div></div></div>`,
 upd(t,o){cam(o.cam,t,107,123,1,1.04);fade($('mT'),t,107.28,.4);$('mT').style.opacity*=1-P(t,at('chín',109.2)-.4,.3);
  const a=at('chín',109.2);fade($('mBig'),t,a-.3,.3,0);num($('mN'),t,a-.2,1.1,0,90);if(t>a)sfx('impact_low',a+.9,.5);
  slap($('mSt'),t,at('chưa',113),-7);
  const b=at('tôi',116);const q=eIO(P(t,b,.8));$('mBig').style.transform=`scale(${1-.32*q}) translateY(${-80*q}px)`;
  slide($('mN2W'),t,at('bình',118.3)-.3,400,0,1.5,.45);fade($('mFear'),t,at('cái',120),.4);
  $('mFb').style.width=(100-82*eIO(P(t,at('sợ',122.4)-.6,1.2)))+'%'}});

// ===== 15: xướng ca vô loài =====
scene({n:15,s:123.1,e:133.4,html:`
  <div class="card torn" id="nOld" style="left:260px;top:120px;width:1400px;height:340px;background:#E9D9B4;display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div class="lbl" style="font-size:26px;color:#7a6548">ÔNG BÀ TA CÓ CÂU</div><div class="ital" style="font-size:120px;color:#3b2f20;margin-top:10px">“Xướng ca vô loài”</div></div>
  <div class="abs" id="nEq" style="left:0;right:0;top:560px;text-align:center"><span class="anton" style="font-size:170px">NGHỆ SĨ <span style="color:#C9302A">=</span> MA TÚY</span>
   <svg class="abs" style="left:0;top:0;overflow:visible" width="1920" height="200"><path id="nStrike" d="M370 110 C 760 60, 1160 140, 1560 80" stroke="#C9302A" stroke-width="22" fill="none" stroke-linecap="round"/></svg></div>
  <div class="stamp" id="nOan" style="left:1420px;top:780px;font-size:150px;padding:10px 30px">OAN</div>`,
 upd(t,o){cam(o.cam,t,123,133.4,1,1.05,0,0,0,-10);slide($('nOldW'),t,123.3,0,-400,-1,.5);
  const a=at('giờ',125.4);fade($('nEq'),t,a,.4,30);const b=at('oan',131.8);draw($('nStrike'),t,b-.1,.45);if(t>b)sfx('marker_stroke',b-.1,.8);slap($('nOan'),t,b+.5,-8)}});

// ===== 16: khoa học nói gì =====
scene({n:16,s:133.4,e:142.4,html:`
  <div class="abs anton" id="oQ" style="left:120px;top:110px;font-size:120px">KHOA HỌC NÓI GÌ?</div>
  <div class="card" id="oMap" style="left:110px;top:250px;width:720px;height:780px;overflow:hidden;background:#F1E9D8"><div class="abs" style="left:-110px;top:10px">${vnMap('oVN',.78)}</div></div>
  <div class="card torn" id="oFold" style="left:870px;top:420px;width:520px;height:320px;padding:34px;background:#FBF8F1">
   <div class="lbl" style="font-size:24px;color:#8a8275;white-space:normal;letter-spacing:2px">NGHIÊN CỨU RIÊNG VỀ GIỚI NGHỆ SĨ VIỆT NAM</div>
   <div class="abs" style="left:34px;right:34px;top:110px;height:150px;border:5px dashed #B8AE9C;display:flex;align-items:center;justify-content:center"><div class="anton" style="font-size:80px;color:#C9302A">CHƯA CÓ</div></div></div>
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="oArr" d="M1395 520 C 1420 490, 1440 460, 1470 420" stroke="#161412" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="1"/><path id="oHead" d="M1450 395 L1495 405 L1475 445" stroke="#161412" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <div class="card" id="oW" style="left:1420px;top:170px;width:400px;height:240px;padding:30px;text-align:center">
   <div class="lbl" style="font-size:28px">NƯỚC NGOÀI</div><div class="anton" style="font-size:70px;margin-top:10px">HÀNG CHỤC</div><div class="anton" style="font-size:44px">NĂM THEO DÕI</div></div>`,
 upd(t,o){cam(o.cam,t,133.4,142.4,1,1.04);fade($('oQ'),t,133.5,.4);fade($('oMap'),t,at('việt',134.8)-.2,.5,30);
  slide($('oFoldW'),t,at('chưa',135.6),300,0,-1.5,.45);const m=at('mượn',137.9);draw($('oArr'),t,m,.5);$('oHead').style.opacity=t>m+.45?1:0;pop($('oW'),t,at('hàng',140.4)-.2,.45,2,40)}});

// ===== 17: 1.000+ nhạc sĩ ở Anh =====
scene({n:17,s:142.4,e:153.1,html:`
  <div class="abs lbl" id="pT" style="left:150px;top:110px;font-size:36px">HƠN <span style="color:#C9302A">1.000</span> NHẠC SĨ CÓ ALBUM SỐ 1 Ở ANH</div>
  <div class="abs" id="pDots" style="left:150px;top:180px;width:1600px;height:120px">${Array.from({length:100},(_,i)=>`<div class="dot" style="left:${(i%50)*32}px;top:${Math.floor(i/50)*40}px;width:22px;height:22px;background:#161412" id="pd${i}"></div>`).join('')}</div>
  <div class="abs" id="pChart" style="left:300px;top:330px;width:1320px;height:600px">
   <div class="abs" style="left:0;right:0;bottom:90px;height:6px;background:#161412"></div>
   ${[0,1].map(g=>`<div class="abs" style="left:${120+g*600}px;bottom:96px;width:440px;height:480px">
     <div class="abs" id="pb${g}0" style="left:30px;bottom:0;width:170px;height:0;background:#B8AE9C"></div>
     <div class="abs" id="pb${g}1" style="left:240px;bottom:0;width:170px;height:0;background:#C9302A"></div>
     <div class="abs" id="pr${g}" style="left:240px;width:170px;height:0;background:repeating-linear-gradient(45deg,#C9302A 0 10px,#E8A29B 10px 20px)"></div>
     <div class="abs anton" id="pv${g}0" style="left:30px;width:170px;text-align:center;font-size:56px;color:#6d655a">1×</div>
     <div class="abs anton" id="pv${g}1" style="left:220px;width:210px;text-align:center;font-size:60px;color:#C9302A">2–3×</div></div>
    <div class="abs lbl" style="left:${120+g*600}px;width:440px;bottom:30px;text-align:center;font-size:34px">TUỔI ${g?'30':'20'}</div>`).join('')}
   <div class="abs" style="right:-60px;top:0;display:flex;flex-direction:column;gap:14px;font-family:Fira;font-weight:700;font-size:28px;color:#2A2622">
    <div><span style="display:inline-block;width:28px;height:28px;background:#B8AE9C;vertical-align:-5px"></span> Người bình thường</div>
    <div><span style="display:inline-block;width:28px;height:28px;background:#C9302A;vertical-align:-5px"></span> Nhạc sĩ</div></div></div>
  <div class="abs lbl" id="pY" style="left:150px;top:300px;font-size:28px;letter-spacing:2px;color:#6d655a">NGUY CƠ TỬ VONG (so với người bình thường)</div>
  <div class="src" style="left:150px;top:1000px">Nguồn: Wolkewitz và cs., BMJ 2011</div>`,
 upd(t,o){cam(o.cam,t,142.4,153.1,1,1.03);fade($('pT'),t,at('một',142.4),.4);
  for(let i=0;i<100;i++){const a=142.7+i*.022;$('pd'+i).style.opacity=t>a?1:0;$('pd'+i).style.transform=`scale(${eBack(P(t,a,.25))})`}
  const ch=at('suốt',146.9);fade($('pChart'),t,ch-.3,.4);fade($('pY'),t,ch-.2,.4);
  const g0=eOut(P(t,ch,.8)),g1=eOut(P(t,at('nguy',149.9),1.1));
  [0,1].forEach(g=>{const h0=130*g0,h1=260*g1,hr=130*g1;$(`pb${g}0`).style.height=h0+'px';$(`pv${g}0`).style.bottom=(h0+12)+'px';$(`pv${g}0`).style.opacity=g0;
   $(`pb${g}1`).style.height=Math.max(h0,h1)+'px';$(`pr${g}`).style.bottom=h1+'px';$(`pr${g}`).style.height=hr+'px';$(`pv${g}1`).style.bottom=(h1+hr+12)+'px';$(`pv${g}1`).style.opacity=g1});
  if(t>ch)sfx('pop',at('nguy',149.9),.6)}});

// ===== 18: 23 nghiên cứu =====
scene({n:18,s:153.1,e:167.7,html:`
  <div class="abs" id="qT" style="left:140px;top:110px"><span class="anton" style="font-size:150px;color:#C9302A">23</span><span class="anton" style="font-size:90px"> NGHIÊN CỨU</span>
   <div class="lbl" style="font-size:30px;margin-top:4px;letter-spacing:3px;color:#6d655a">công bố tới năm 2024</div></div>
  <div class="abs" id="qGrid" style="left:150px;top:400px;width:900px;height:560px">${Array.from({length:23},(_,i)=>`<div class="card" id="qg${i}" style="left:${(i%8)*112}px;top:${Math.floor(i/8)*180}px;width:92px;height:122px;padding:14px 10px">
    <div style="height:8px;background:#161412;margin-bottom:10px"></div>${'<div style="height:6px;background:#D8D0C0;margin:8px 0;border-radius:3px"></div>'.repeat(5)}</div>`).join('')}</div>
  <div class="stamp" id="qSt" style="left:240px;top:560px;font-size:76px;padding:12px 24px;background:rgba(251,248,241,.92)"><div style="font-size:36px;letter-spacing:4px">LẠM DỤNG CHẤT</div>NHIỀU HƠN</div>
  <div class="abs" id="qNo" style="left:1150px;top:360px;width:640px">
   ${['CÁI NGHỀ','CÁI SỐ'].map((n,i)=>`<div class="abs" id="qn${i}" style="left:${i*330}px;top:0"><span class="anton" style="font-size:70px;color:#8a8275">${n}</span>
     <svg class="abs" style="left:-10px;top:10px;overflow:visible" width="260" height="70"><path id="qx${i}" d="M0 50 L240 10" stroke="#C9302A" stroke-width="10" stroke-linecap="round"/></svg></div>`).join('')}</div>
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="qArr" d="M1060 690 H1150" stroke="#161412" stroke-width="10" stroke-linecap="round"/><path id="qAh" d="M1130 665 L1160 690 L1130 715" stroke="#161412" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <div class="card torn" id="qP" style="left:1190px;top:560px;width:600px;height:260px;display:flex;align-items:center;justify-content:center">
   <span class="hl anton" style="font-size:96px"><span class="mark" id="qM"></span>ÁP LỰC CỤ THỂ</span></div>
  <div class="src" style="left:150px;top:1000px">Nguồn: Zeng, Cainamisir, Himmerich – Medical Problems of Performing Artists, 2026</div>`,
 upd(t,o){cam(o.cam,t,153.1,167.7,1,1.03);fade($('qT'),t,153.3,.4);
  for(let i=0;i<23;i++)pop($('qg'+i),t,154+i*.07,.3,(rnd(i)-.5)*8,-30,i%4?0:'pop');
  slap($('qSt'),t,at('lạm',157.7),-5);
  const n=at('không',161.4);fade($('qNo'),t,n,.4);draw($('qx0'),t,at('nghề',162.3),.3);draw($('qx1'),t,at('số',163),.3);
  const p=at('áp',164.4);draw($('qArr'),t,p-.3,.3);$('qAh').style.opacity=t>p?1:0;slide($('qPW'),t,p-.2,300,0,-1,.4);sweep($('qM'),t,p+.3,.45)}});

// ===== 19: bẫy 1 =====
scene({n:19,s:167.7,e:175.5,html:`
  <div class="abs lbl" id="rT" style="left:0;right:0;top:180px;text-align:center;font-size:40px">Ở VIỆT NAM: BỐN CÁI BẪY</div>
  ${trapRow('r',330,['CUỘC VUI'])}`,
 upd(t,o){cam(o.cam,t,167.7,175.5,1,1.04);fade($('rT'),t,at('bốn',169.6)-.3,.4);
  [0,1,2,3].forEach(i=>slide($('rt'+i),t,167.9+i*.15,0,600,[-3,2,-2,3][i],.45));
  const f=at('đầu',172.6);flip($('rf0'),t,f);const z=eIO(P(t,f,1));
  [1,2,3].forEach(i=>{$('rt'+i).style.opacity=1-.6*z});$('rt0').style.transform+=` scale(${1+.12*z}) translateY(${-20*z}px)`;$('rt0').style.zIndex=5}});

// ===== 20: chạy show =====
scene({n:20,s:175.5,e:185.4,dark:true,html:`
  <div class="abs lbl" id="sT" style="left:120px;top:90px;font-size:44px;color:#F4EFE4">CHẠY SHOW</div>
  <div class="card" id="sClk" style="left:120px;top:200px;width:420px;height:420px;border-radius:50%;background:#FBF8F1">
   <svg class="abs" style="left:0;top:0" width="420" height="420" viewBox="0 0 420 420">${Array.from({length:12},(_,i)=>`<rect x="205" y="22" width="10" height="${i%3?22:40}" fill="#161412" transform="rotate(${i*30} 210 210)"/>`).join('')}
    <rect id="sHr" x="203" y="105" width="14" height="115" rx="7" fill="#161412"/><rect id="sMn" x="206" y="55" width="8" height="165" rx="4" fill="#C9302A"/><circle cx="210" cy="210" r="14" fill="#161412"/></svg></div>
  <div class="abs anton" id="sTime" style="left:200px;top:650px;font-size:110px;color:#F4EFE4">22:00</div>
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="sRoute" d="M680 760 C 820 520, 920 820, 1060 560 S 1300 300, 1420 620" stroke="#F4EFE4" stroke-width="6" fill="none" stroke-dasharray="18 14"/></svg>
  ${[[680,760],[905,700],[1060,560],[1420,620]].map(([x,y],i)=>`<div class="abs" id="sp${i}" style="left:${x-55}px;top:${y-130}px;width:110px;height:120px">
    <svg width="110" height="120" viewBox="0 0 110 120"><path d="M10 110 L20 40 H90 L100 110Z" fill="#E7C77E" stroke="#161412" stroke-width="4"/><path d="M20 40 Q55 0 90 40" fill="#C9302A" stroke="#161412" stroke-width="4"/><circle cx="55" cy="75" r="12" fill="#161412"/></svg>
    <div class="abs anton" style="left:0;right:0;top:-46px;text-align:center;font-size:40px;color:#F5CF2E">${i+1}</div></div>`).join('')}
  <div class="abs" id="sBat" style="left:1580px;top:250px;width:200px;height:360px"><div class="abs" style="left:65px;top:0;width:70px;height:26px;background:#F4EFE4;border-radius:6px"></div>
   <div class="abs" style="left:0;top:22px;width:200px;height:338px;border:10px solid #F4EFE4;border-radius:22px"><div id="sBl" class="abs" style="left:12px;right:12px;bottom:12px;height:90%;background:#6BBF59;border-radius:6px"></div></div></div>
  <div class="abs lbl" id="sBt" style="left:1530px;top:640px;font-size:32px;color:#F4EFE4;letter-spacing:2px">CƠ THỂ RÃ RỜI</div>
  <div class="abs" id="sBr" style="left:1520px;top:720px;width:300px;height:250px">
   <svg width="300" height="230" viewBox="0 0 300 230"><path d="M150 30 C 90 0, 30 30, 40 90 C 0 120, 20 190, 90 190 C 110 220, 190 220, 210 190 C 280 190, 300 120, 260 90 C 270 30, 210 0, 150 30Z" fill="#E8A29B" stroke="#161412" stroke-width="6"/>
    <path d="M150 30 V190 M90 80 Q120 110 90 140 M210 80 Q180 110 210 140" stroke="#161412" stroke-width="5" fill="none"/>
    <g id="sSpark" stroke="#F5CF2E" stroke-width="8" stroke-linecap="round"><path d="M150 -10 V-40"/><path d="M60 10 L40 -15"/><path d="M240 10 L260 -15"/><path d="M10 100 H-20"/><path d="M290 100 H320"/></g></svg>
   <div class="abs lbl" style="left:0;right:0;top:225px;text-align:center;font-size:30px;color:#F5CF2E;letter-spacing:2px">ĐẦU ÓC HƯNG PHẤN</div></div>`,
 upd(t,o){cam(o.cam,t,175.5,185.4,1,1.04);fade($('sT'),t,175.7,.4);pop($('sClk'),t,175.78,.45,0,0);fade($('sTime'),t,175.9,.4);
  const c0=at('một',179),c1=at('gần',181.8)+.4;const p=eIO(P(t,c0-.6,c1-c0+.6));const mins=22*60+p*360;
  $('sMn').setAttribute('transform',`rotate(${(mins%60)*6} 210 210)`);$('sHr').setAttribute('transform',`rotate(${(mins/60%12)*30} 210 210)`);
  $('sTime').textContent=`${String(Math.floor(mins/60)%24).padStart(2,'0')}:${String(Math.floor(mins%60/10)*10).padStart(2,'0')}`;
  draw($('sRoute'),t,c0,1.6);$('sRoute').style.strokeDasharray='18 14';$('sRoute').style.strokeDashoffset=0;$('sRoute').style.clipPath=`inset(0 ${100-100*eIO(P(t,c0,1.6))}% 0 0)`;
  [0,1,2,3].forEach(i=>pop($('sp'+i),t,c0+i*.4,.35,0,-30));
  const r=at('mệt',183);fade($('sBat'),t,r-.6,.4);fade($('sBt'),t,r,.4);const b=1-eIO(P(t,r,1.2));$('sBl').style.height=(5+85*b)+'%';$('sBl').style.background=b<.3?'#C9302A':'#6BBF59';
  const h=at('hưng',184.6);pop($('sBr'),t,h-.5,.4,0,30);$('sSpark').style.opacity=t>h?(Math.floor(t*8)%2?1:.5):0}});

// ===== 21: Tiền Phong 3 nguyên nhân =====
scene({n:21,s:185.4,e:196.7,html:`
  <div class="card torn" id="uN" style="left:180px;top:90px;width:1560px;height:900px;padding:70px 90px">
   <div class="lbl" style="font-size:28px;color:#C9302A">TIỀN PHONG · 15/5/2026</div>
   <div class="serif" style="font-size:72px;line-height:1.12;margin-top:20px">Vì sao nhiều nghệ sĩ Việt lạm dụng chất kích thích?</div>
   <div style="height:4px;background:#161412;margin:34px 0 40px"></div>
   ${[['ÁP LỰC NGHỀ NGHIỆP','M50 20 L50 80 M20 50 L80 50'],['LỊCH DIỄN DÀY ĐẶC','M20 20 H80 V80 H20Z M20 38 H80 M38 20 V10 M62 20 V10'],['MÔI TRƯỜNG GIẢI TRÍ VỀ ĐÊM','M65 15 A38 38 0 1 0 85 70 A30 30 0 1 1 65 15Z']].map(([n,d],i)=>`
    <div class="abs" id="ur${i}" style="left:90px;top:${430+i*140}px;display:flex;align-items:center;gap:34px">
     <div style="width:96px;height:96px;border-radius:50%;background:#161412;display:flex;align-items:center;justify-content:center"><svg width="60" height="60" viewBox="0 0 100 100"><path d="${d}" stroke="#F4EFE4" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
     <span class="hl anton" style="font-size:78px"><span class="mark" id="um${i}"></span>${n}</span></div>`).join('')}
   <div class="src" style="right:90px;bottom:40px">Dựng lại từ bài báo</div></div>`,
 upd(t,o){cam(o.cam,t,185.4,196.7,1,1.04);slide($('uNW'),t,185.5,0,600,-.8,.55);
  const ks=[at('áp',189),at('lịch',190.8),at('môi',192.1)];ks.forEach((a,i)=>{fade($('ur'+i),t,a-.3,.3,0);sweep($('um'+i),t,a,.45)})}});

// ===== 22: môi trường về đêm (không trích dẫn nguồn) =====
scene({n:22,s:196.7,e:213.1,dark:true,html:`
  <div class="abs lbl" id="vT" style="left:120px;top:90px;font-size:44px;color:#F4EFE4">MÔI TRƯỜNG VỀ ĐÊM</div>
  <svg class="abs" style="left:0;top:0" width="1920" height="1080" id="vBar">
   <g id="vNeon"><text x="1340" y="250" font-family="Anton" font-size="150" fill="none" stroke="#FF5C8A" stroke-width="6">BAR</text></g>
   <rect x="80" y="660" width="1760" height="40" fill="#0e0d10"/><rect x="120" y="700" width="1680" height="280" fill="#141317"/>
   ${Array.from({length:9},(_,i)=>`<rect x="${180+i*90}" y="${520+(i%3)*14}" width="${30+(i%2)*8}" height="${140-(i%3)*14}" rx="6" fill="#26242b"/><rect x="${188+i*90}" y="${490+(i%3)*14}" width="14" height="40" fill="#26242b"/>`).join('')}
   ${[400,800,1200,1600].map(x=>`<rect x="${x-50}" y="860" width="100" height="20" rx="10" fill="#26242b"/><rect x="${x-8}" y="880" width="16" height="140" fill="#26242b"/>`).join('')}</svg>
  <div class="card" id="vBub" style="left:820px;top:330px;width:900px;height:290px;padding:44px 50px;border-radius:40px;background:#FBF8F1">
   <svg class="abs" style="left:120px;bottom:-58px" width="90" height="70"><path d="M0 0 L90 0 L10 70Z" fill="#FBF8F1"/></svg>
   <div class="ital" style="font-size:52px;line-height:1.25" id="vTxt"></div></div>
  <div class="abs lbl" id="vWho" style="left:820px;top:270px;font-size:28px;color:#C8BFAE;letter-spacing:3px">MỘT QUẢN LÝ QUÁN BAR · TP.HCM</div>
  <div class="abs" id="vSearch" style="left:240px;top:250px;width:420px;height:300px">
   <svg width="260" height="260" viewBox="0 0 260 260"><circle cx="105" cy="105" r="70" stroke="#F4EFE4" stroke-width="18" fill="none"/><path d="M155 155 L230 230" stroke="#F4EFE4" stroke-width="24" stroke-linecap="round"/><path id="vX" d="M20 20 L240 240 M240 20 L20 240" stroke="#E0473E" stroke-width="18" stroke-linecap="round"/></svg>
   <div class="lbl" style="font-size:30px;color:#F4EFE4;letter-spacing:2px;margin-top:14px">LẶN LỘI ĐI TÌM</div></div>
  <div class="abs" id="vHand" style="left:1100px;top:640px;width:700px;height:300px">
   <svg width="700" height="300" viewBox="0 0 700 300"><path d="M700 210 H330 C300 210 290 180 310 165 L420 150" fill="#E2B48C" stroke="#161412" stroke-width="5"/>
    <path d="M330 160 L300 40 H420 L390 160Z" fill="rgba(150,200,230,.5)" stroke="#F4EFE4" stroke-width="5"/><path d="M308 75 H412 L396 150 H324Z" fill="#FF8FB0" opacity=".8"/></svg>
   <div class="abs lbl" style="left:0;top:230px;font-size:34px;color:#F5CF2E;letter-spacing:2px">ĐƯA TỚI TẬN TAY</div></div>`,
 upd(t,o){cam(o.cam,t,196.7,213.1,1,1.05);fade($('vT'),t,196.9,.4);
  $('vNeon').style.opacity=t>197.3?(rnd(Math.floor(t*10))>.08?1:.3):0;$('vNeon').style.filter='drop-shadow(0 0 12px #FF5C8A)';
  const w=at('quản',197.9);fade($('vWho'),t,w,.4);
  const a=at('chuyện',200.3);pop($('vBub'),t,a-.3,.45,0,30);const s='Chuyện bị mời mọc dùng chất kích thích gần như là câu chuyện quá quen…';
  const n=Math.floor(C((t-a)/(at('đêm',205)-a))*s.length);$('vTxt').textContent=s.slice(0,n);
  const b=at('lặn',207.1);const q=eIO(P(t,b-1.2,.6));$('vBub').style.opacity=t<a-.3?0:1-q;$('vWho').style.opacity=t<w?0:1-q;
  fade($('vSearch'),t,b-.4,.4);draw($('vX'),t,b+.4,.4);$('vX').style.opacity=t>b+.4?1:0;
  slide($('vHand'),t,at('đưa',209.1)-.2,700,0,0,.6)}});

// ===== 23: VN10 + Cát Bà =====
scene({n:23,s:213.1,e:236.7,html:`
  <div class="abs" id="wA" style="left:0;top:0;width:1920px;height:1080px">
   <div class="card" id="wDoc" style="left:140px;top:90px;width:980px;height:960px;padding:70px 80px">
    <div style="font-family:Fira;font-weight:500;font-size:26px;letter-spacing:9px;color:#8a8275">CÁO TRẠNG</div>
    <div class="serif" style="font-size:78px;margin-top:6px"><span class="hl"><span class="mark" id="wM"></span>CHUYÊN ÁN VN10</span></div>
    <div style="height:4px;background:#161412;margin:24px 0 30px"></div>
    <div class="ital" style="font-size:46px">Nhóm của Chi Dân góp tiền mua:</div>
    <div class="abs" id="wK" style="left:80px;top:420px;width:380px;height:150px;border:6px solid #161412;display:flex;align-items:center;justify-content:center"><div class="anton" style="font-size:64px">KETAMINE</div></div>
    <div class="abs" id="wL" style="left:500px;top:420px;width:380px;height:150px;border:6px solid #161412;display:flex;align-items:center;justify-content:center"><div class="anton" style="font-size:64px">THUỐC LẮC</div></div>
    <div class="ital" id="wThen" style="position:absolute;left:80px;top:640px;font-size:46px">…rồi dùng tiếp:</div>
    <div class="bars" style="position:absolute;left:80px;right:80px;top:760px"><i style="width:90%"></i><i style="width:74%"></i><i style="width:82%"></i></div></div>
   ${[['NƯỚC VUI','#E86B8E'],['NƯỚC NGỌT','#E8A23B']].map(([n,c],i)=>`<div class="abs" id="wb${i}" style="left:${1240+i*330}px;top:250px;width:260px;height:620px">
     <svg width="260" height="560" viewBox="0 0 260 560"><path d="M100 10 H160 V90 C160 130 230 150 230 220 V530 C230 548 216 556 200 556 H60 C44 556 30 548 30 530 V220 C30 150 100 130 100 90Z" fill="${c}" opacity=".85" stroke="#161412" stroke-width="7"/>
      <rect x="92" y="0" width="76" height="34" rx="6" fill="#161412"/><rect x="30" y="300" width="200" height="140" fill="#FBF8F1" stroke="#161412" stroke-width="5"/>
      <text x="130" y="385" text-anchor="middle" font-family="Anton" font-size="40" fill="#161412">${n}</text></svg>
     ${i?'':`<div class="stamp" id="wWarn" style="left:-40px;top:120px;font-size:44px;padding:8px 14px;background:rgba(251,248,241,.8);transform:rotate(-10deg)">MA TÚY PHA SẴN</div>`}</div>`).join('')}
   <div class="abs anton" id="wEq" style="left:1485px;top:480px;font-size:110px;color:#C9302A">=</div>
   <div class="abs lbl" id="wCap" style="left:1240px;top:900px;font-size:30px;letter-spacing:2px">NHÌN CHẲNG KHÁC GÌ NHAU</div></div>
  <div class="abs" id="wB" style="left:0;top:0;width:1920px;height:1080px">
   <div class="abs" id="wMap" style="left:60px;top:40px">${vnMap('wVN',.98)}</div>
   <div class="pin" id="wPin" style="left:${vp('CB',.98,60,40)[0]}px;top:${vp('CB',.98,60,40)[1]}px">${PIN()}</div>
   <div class="tape" id="wCB" style="left:${vp('CB',.98,60,40)[0]+30}px;top:${vp('CB',.98,60,40)[1]-70}px;font-size:48px">CÁT BÀ</div>
   <div class="card torn" id="wNote" style="left:1000px;top:200px;width:780px;height:330px;padding:44px">
    <div class="lbl" style="font-size:24px;color:#8a8275">THEO BÁO CHÍ</div><div class="ital" style="font-size:46px;margin-top:12px;line-height:1.2">Người bạn rủ đi chơi đã chuẩn bị sẵn</div>
    <div style="display:flex;gap:22px;margin-top:24px"><div class="tape" style="position:relative;font-size:44px">NƯỚC VUI</div><div class="tape" style="position:relative;font-size:44px">KETAMINE</div></div></div>
   ${[0,1,2].map(i=>`<div class="card" id="wS${i}" style="left:${1040+i*250}px;top:620px;width:220px;height:280px;padding:10px">${sil(['short','long','cap'][i],TONES[i+2])}</div>`).join('')}
   <div class="stamp" id="wTG" style="left:1140px;top:700px;font-size:120px;padding:10px 30px;background:rgba(251,248,241,.5)">TẠM GIAM</div></div>`,
 upd(t,o){const B=at('còn',226.7);const sw=eIO(P(t,B-.4,.7));
  $('wA').style.transform=`translateX(${-1990*sw}px)`;$('wB').style.transform=`translateX(${1990*(1-sw)}px)`;if(t>B)sfx('whoosh',B-.4,.5);
  o.cam.style.transform=`scale(${1+.03*eIO(P(t,213,13))})`;
  pop($('wDoc'),t,213.2,.45,-1,80,'paper_rustle');sweep($('wM'),t,at('vn10',214.9),.45);
  pop($('wK'),t,at('ketamine',217.8),.35,-2,0);pop($('wL'),t,at('lắc',218.8),.35,2,0);fade($('wThen'),t,at('dùng',220.4),.35);
  const nv=at('nước',221.9);slide($('wb0'),t,nv,0,-700,-3,.5);slap($('wWarn'),t,at('pha',223.5),-10);
  const ng=at('ngọt',225.8);slide($('wb1'),t,ng-.5,0,-700,3,.5);pop($('wEq'),t,ng,.35,0,0);fade($('wCap'),t,ng+.2,.4);
  fade($('wMap'),t,B,.5,0);const cb=at('cát',227);pop($('wPin'),t,cb,.4,0,-80);pop($('wCB'),t,cb+.15,.35,-3,0);
  slide($('wNoteW'),t,at('người',228.3),500,0,1.5,.45);
  const g=at('ba',233.6);[0,1,2].forEach(i=>pop($('wS'+i),t,g+i*.15,.4,[-3,2,-2][i],60));slap($('wTG'),t,at('giam',236),-6)}});

// ===== 24: Quảng Ngãi, Đà Nẵng =====
scene({n:24,s:236.7,e:251.4,html:`
  <div class="abs lbl" id="xT" style="left:1000px;top:120px;font-size:34px;letter-spacing:3px">KHÔNG CÒN LÀ CHUYỆN RIÊNG CỦA GIỚI GIẢI TRÍ</div>
  <div class="abs" id="xMap" style="left:40px;top:40px">${vnMap('xVN',.98)}</div>
  ${[['QNg','#161412'],['DN','#C9302A']].map(([k,c],i)=>`<div class="pin" id="xp${i}" style="left:${vp(k,.98,40,40)[0]}px;top:${vp(k,.98,40,40)[1]}px">${PIN(c)}</div>`).join('')}
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="xl0" d="M${vp('QNg',.98,40,40)[0]+18} ${vp('QNg',.98,40,40)[1]-15} L1000 ${640}" stroke="#161412" stroke-width="4" stroke-dasharray="10 8"/>
   <path id="xl1" d="M${vp('DN',.98,40,40)[0]+18} ${vp('DN',.98,40,40)[1]-15} L1000 ${300}" stroke="#C9302A" stroke-width="4" stroke-dasharray="10 8"/></svg>
  <div class="card torn" id="xc1" style="left:1000px;top:210px;width:820px;height:300px;padding:40px">
   <div style="display:flex;gap:20px;align-items:baseline"><div class="anton" style="font-size:66px;color:#C9302A">ĐÀ NẴNG</div><div class="lbl" style="font-size:30px">6/2026</div></div>
   <div class="ital" style="font-size:44px;margin-top:14px;line-height:1.2">Phá đường dây bán nước vui, thuốc lắc cho khách du lịch</div></div>
  <div class="card torn" id="xc0" style="left:1000px;top:570px;width:820px;height:300px;padding:40px">
   <div class="anton" style="font-size:66px">QUẢNG NGÃI</div>
   <div class="ital" style="font-size:44px;margin-top:14px;line-height:1.2">Thu giữ gần <b>1 kg</b> nước vui, đóng thành gói bột nhỏ</div></div>`,
 upd(t,o){cam(o.cam,t,236.7,251.4,1,1.03);fade($('xMap'),t,236.8,.5,0);fade($('xT'),t,237.2,.4);
  const q=at('quảng',240.1),d=at('đà',245.5);pop($('xp0'),t,q,.4,0,-80);draw($('xl0'),t,q+.3,.4);$('xl0').style.strokeDasharray='10 8';$('xl0').style.opacity=t>q+.3?1:0;
  slide($('xc0W'),t,q+.3,500,0,1,.45);pop($('xp1'),t,d,.4,0,-80);$('xl1').style.opacity=t>d+.3?1:0;slide($('xc1W'),t,d+.3,500,0,-1,.45)}});

// ===== 25: không có góc phố tối =====
scene({n:25,s:251.4,e:257.8,html:`
  <div class="card" id="yDark" style="left:160px;top:120px;width:620px;height:360px;background:#1b1a1d;display:flex;align-items:center;justify-content:center">
   <div class="anton" style="font-size:80px;color:#8a8275">GÓC PHỐ TỐI</div>
   <svg class="abs" style="left:0;top:0;overflow:visible" width="620" height="360"><path id="yX" d="M30 330 L590 30" stroke="#C9302A" stroke-width="18" stroke-linecap="round"/></svg></div>
  ${[['B01b.jpg','một buổi tiệc',-4],['B02s.jpg','một nhóm bạn thân',3],['B03s.jpg','một kỳ nghỉ biển',-2]].map(([f,c,r],i)=>`<div class="card" id="yp${i}" style="left:${770+i*330}px;top:${[230,440,180][i]}px;width:400px;height:470px;padding:22px 22px 90px">
    <div style="width:100%;height:100%;overflow:hidden"><img src="img/${f}" style="width:100%;height:100%;object-fit:cover;filter:saturate(.75) contrast(1.05)"></div>
    <div class="abs ital" style="left:0;right:0;bottom:22px;text-align:center;font-size:38px">${c}</div></div>`).join('')}`,
 upd(t,o){cam(o.cam,t,251.4,257.8,1,1.05);pop($('yDark'),t,251.68,.4,-2,40);draw($('yX'),t,at('tăm',253.6),.35);
  [at('buổi',254.4),at('nhóm',255.6),at('kỳ',256.6)].forEach((a,i)=>slide($('yp'+i),t,a-.3,0,700,[-4,3,-2][i],.45))}});

// ===== 26: những cái tên vô hại =====
scene({n:26,s:257.8,e:270.1,html:`
  <div class="abs anton" id="zT" style="left:140px;top:110px;font-size:100px">NHỮNG CÁI TÊN “VÔ HẠI”</div>
  ${['thuốc vui','thuốc chill','thuốc sáng tạo','thuốc giảm stress'].map((n,i)=>`<div class="abs" style="left:${150+(i%2)*840}px;top:${300+Math.floor(i/2)*330}px;width:780px;height:270px">
    <div class="abs" id="zU${i}" style="inset:0;background:#161412;display:flex;align-items:center;justify-content:center"><div class="anton" style="font-size:140px;color:#E0473E">MA TÚY</div></div>
    <div class="abs" id="zS${i}" style="inset:0;background:${['#F5CF2E','#8ED1C6','#E8A29B','#C7D2BC'][i]};border-radius:22px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 20px rgba(0,0,0,.25);transform-origin:100% 0">
     <div class="ital" style="font-size:86px">${n}</div></div></div>`).join('')}
  <div class="abs lbl" id="zE" style="left:0;right:0;top:960px;text-align:center;font-size:36px">… “chỉ là một trải nghiệm”</div>`,
 upd(t,o){cam(o.cam,t,257.8,270.1,1,1.03);fade($('zT'),t,258.08,.4);
  const ks=[at('vui',261.9),at('chill',262.9),at('sáng',263.8),at('giảm',265.2)];
  const pe=at('khiến',266.2);
  ks.forEach((a,i)=>{const U=$('zU'+i),Sx=$('zS'+i);pop(Sx,t,a-.2,.4,[-2,2,-1.5,1.5][i],-60);U.style.opacity=t>a?1:0;
   const p=eIO(P(t,pe+i*.3,.6));if(t>pe)sfx('paper_tear',pe+i*.3,.5);if(p>0){Sx.style.transform=`rotate(${-75*p}deg) translate(${-200*p}px,${-120*p}px)`;Sx.style.opacity=1-p}});
  fade($('zE'),t,at('trải',268.8)-.2,.4)}});

// ===== 27: Liam Payne =====
scene({n:27,s:270.1,e:284.5,tr:'U',html:`
  <div class="abs" id="AMap" style="inset:0;opacity:.55;transform:translate(260px,-60px)">${worldMap('AW','#E3D8C2','#C6B9A0')}</div>
  <div class="pin" id="APin" style="left:${MAPS.wpts.AR[0]+260}px;top:${MAPS.wpts.AR[1]-60}px">${PIN()}</div>
  <div class="tape" id="AAR" style="left:${MAPS.wpts.AR[0]+120}px;top:${MAPS.wpts.AR[1]+10}px;font-size:44px">ARGENTINA · 2024</div>
  <div class="abs ital" id="AT" style="left:150px;top:90px;font-size:50px">Thế giới cũng từng chứng kiến kịch bản này</div>
  <div class="card" id="AP" style="left:180px;top:200px;width:500px;height:700px">${photo('A11.jpg','50% 25%')}
   <div class="tape" style="left:-20px;bottom:70px;font-size:58px;transform:rotate(-3deg)">LIAM PAYNE</div>
   <div class="abs lbl" style="left:20px;bottom:20px;font-size:24px;letter-spacing:2px;color:#FBF8F1;text-shadow:0 2px 4px #000">CỰU THÀNH VIÊN ONE DIRECTION</div></div>
  <div class="abs" id="ALW" style="inset:0">
  <div class="card torn" id="AL" style="left:1040px;top:200px;width:800px;height:560px;padding:50px 56px">
   <div class="lbl" style="font-size:28px;color:#8a8275;white-space:nowrap">THEO CÔNG TỐ VIÊN, TRONG NGƯỜI CÓ:</div>
   ${['RƯỢU','COCAINE','THUỐC CHỐNG TRẦM CẢM'].map((n,i)=>`<div class="abs" id="Ai${i}" style="left:56px;top:${130+i*118}px;display:flex;align-items:center;gap:26px;white-space:nowrap">
     <div style="width:66px;height:66px;border:6px solid #161412;display:flex;align-items:center;justify-content:center"><svg width="48" height="48" viewBox="0 0 48 48"><path d="M6 26 L18 38 L42 10" stroke="#C9302A" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
     <div class="anton" style="font-size:${i==2?56:76}px">${n}</div></div>`).join('')}
   <div class="abs ital" id="Atog" style="left:56px;bottom:40px;font-size:42px;color:#C9302A">— cùng một lúc</div></div></div>`,
 upd(t,o){cam(o.cam,t,270.1,284.5,1,1.03);fade($('AT'),t,270.3,.4);
  const l=at('liam',272.3);pop($('AP'),t,270.38,.5,-2,-80);
  const ar=at('argentina',276);pop($('APin'),t,ar-.4,.4,0,-80);pop($('AAR'),t,ar,.35,-2,0);
  const ct=at('công',279.3);slide($('ALW'),t,ct-.3,500,0,1,.45);
  [at('rượu',281.5),at('cocaine',282),at('thuốc',282.8)].forEach((a,i)=>pop($('Ai'+i),t,a-.1,.35,0,0));fade($('Atog'),t,at('trầm',283.5)+.4,.4)}});

// ===== 28: đạp ga & phanh =====
scene({n:28,s:284.5,e:293.5,html:`
  <div class="abs anton" id="BT" style="left:140px;top:100px;font-size:100px">TRỘN NHIỀU CHẤT</div>
  <div class="abs" id="BCar" style="left:120px;top:330px;width:1000px;height:520px">
   <svg width="1000" height="520" viewBox="0 0 1000 520"><path d="M60 330 L120 200 Q160 130 260 120 L620 110 Q720 110 790 190 L900 250 Q960 270 960 330 V400 H60Z" fill="#4E7FA8" stroke="#161412" stroke-width="8" stroke-linejoin="round"/>
    <path d="M200 210 L260 150 H470 V220Z M500 150 H640 Q700 150 750 220 H500Z" fill="#CFE3EC" stroke="#161412" stroke-width="6"/>
    <circle cx="250" cy="410" r="80" fill="#161412"/><circle cx="250" cy="410" r="34" fill="#B8AE9C"/><circle cx="780" cy="410" r="80" fill="#161412"/><circle cx="780" cy="410" r="34" fill="#B8AE9C"/></svg></div>
  ${[['GA','#4F9D5B'],['PHANH','#C9302A']].map(([n,c],i)=>`<div class="abs" id="Bp${i}" style="left:${1200+i*300}px;top:560px;width:240px;height:330px">
    <div class="abs" id="Bpad${i}" style="left:40px;top:40px;width:160px;height:200px;border-radius:18px;background:${c};border:8px solid #161412;transform-origin:50% 100%"></div>
    <div class="abs anton" style="left:0;right:0;top:260px;text-align:center;font-size:62px">${n}</div></div>`).join('')}
  <div class="abs" id="BG" style="left:1300px;top:150px;width:360px;height:220px">
   <svg width="360" height="220" viewBox="0 0 360 220"><path d="M30 190 A150 150 0 0 1 330 190" fill="none" stroke="#161412" stroke-width="14"/><path d="M30 190 A150 150 0 0 1 80 80" fill="none" stroke="#4F9D5B" stroke-width="14"/><path d="M280 80 A150 150 0 0 1 330 190" fill="none" stroke="#C9302A" stroke-width="14"/>
    <rect id="BN" x="176" y="60" width="8" height="135" fill="#161412" transform="rotate(0 180 190)"/><circle cx="180" cy="190" r="16" fill="#161412"/></svg></div>
  <div class="abs anton" id="BQ" style="left:1180px;top:930px;font-size:70px;color:#C9302A">CƠ THỂ: NGHE AI???</div>`,
 upd(t,o){cam(o.cam,t,284.5,293.5,1,1.04);fade($('BT'),t,at('trộn',286.1)-.2,.4);
  const g=at('ga',287.8),f=at('phanh',289);slide($('BCar'),t,284.7,-600,0,0,.5);fade($('BG'),t,285,.4);
  pop($('Bp0'),t,g-.2,.4,0,40);pop($('Bp1'),t,f-.2,.4,0,40);
  const on=t>f+.2;const ph=Math.floor(t*3)%2;
  $('Bpad0').style.transform=`scaleY(${t>g?(on?(ph?.7:1):.7):1})`;$('Bpad1').style.transform=`scaleY(${on?(ph?1:.7):1})`;
  const ang=on?Math.sin(t*9)*60+Math.sin(t*23)*25:(t>g?-60+60*P(t,g,.5):0);$('BN').setAttribute('transform',`rotate(${ang} 180 190)`);
  $('BCar').style.transform+=on?` translate(${Math.sin(t*19)*6}px,${Math.sin(t*27)*4}px) rotate(${Math.sin(t*13)*1}deg)`:'';
  pop($('BQ'),t,at('nghe',292)-.2,.4,-2,0)}});

// ===== 29: cánh cửa – bẫy 2 =====
scene({n:29,s:293.5,e:302.8,html:`
  <div class="abs" id="CDoor" style="left:660px;top:120px;width:600px;height:840px;perspective:1800px">
   <div class="abs" style="inset:0;background:#161412"></div>
   <div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 60%,#F5CF2E,#E07A3B 60%,#161412);opacity:.9" id="CLight"></div>
   <div class="abs" id="CLeaf" style="inset:0;background:#B4875A;border:10px solid #5a3f25;transform-origin:0 50%;display:flex;align-items:center;justify-content:center;box-shadow:0 20px 40px rgba(0,0,0,.35)">
    <div class="abs" style="left:60px;top:60px;right:60px;height:300px;border:8px solid #8a6440"></div><div class="abs" style="left:60px;bottom:60px;right:60px;height:300px;border:8px solid #8a6440"></div>
    <div class="abs" style="right:50px;top:420px;width:36px;height:36px;border-radius:50%;background:#E7C77E;border:4px solid #161412"></div>
    <div class="tape" style="left:150px;top:390px;font-size:60px">CUỘC VUI</div></div></div>
  <div class="abs" id="CRow" style="left:0;top:0;width:1920px;height:1080px">${trapRow('C',330,['CUỘC VUI','CHỈ RỦ BẠN BÈ THÔI MÀ'])}</div>`,
 upd(t,o){o.cam.style.transform=`scale(${1+.04*eIO(P(t,293.5,9))})`;
  const d=at('cánh',294.6);$('CLeaf').style.transform=`rotateY(${-100*eIO(P(t,d-.3,1.6))}deg)`;if(t>d)sfx('paper_slide',d-.3,.5);
  const b=at('thứ',296);const sw=eIO(P(t,b-.4,.6));$('CDoor').style.transform=`scale(${1+2.5*sw})`;$('CDoor').style.opacity=1-sw;
  [0,1,2,3].forEach(i=>slide($('Ct'+i),t,b-.1+i*.12,0,600,[-3,2,-2,3][i],.45));$('Cf0').style.transform='rotateY(180deg)';$('Ct0').style.opacity=t>b-.1?.45:0;
  const f=at('rủ',301);flip($('Cf1'),t,f-.5);const z=eIO(P(t,f-.5,1));$('Ct1').style.transform+=` scale(${1+.1*z}) translateY(${-20*z}px)`;$('Ct1').style.zIndex=5;
  [2,3].forEach(i=>{$('Ct'+i).style.opacity=t>b?1-.6*z:0})}});
