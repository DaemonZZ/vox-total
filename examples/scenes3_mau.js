// ===== WAVE 3: scenes 48–68 (10:16–15:20) =====
const TRAPS=['CUỘC VUI','CHỈ RỦ BẠN BÈ THÔI MÀ','CÔ ĐƠN SAU HÀO QUANG','THỬ MỘT LẦN'];
const ICO={
 brain:`<svg width="300" height="230" viewBox="0 0 300 230"><path d="M150 30 C 90 0, 30 30, 40 90 C 0 120, 20 190, 90 190 C 110 220, 190 220, 210 190 C 280 190, 300 120, 260 90 C 270 30, 210 0, 150 30Z" fill="#E8A29B" stroke="#161412" stroke-width="6"/><path d="M150 30 V190 M90 80 Q120 110 90 140 M210 80 Q180 110 210 140" stroke="#161412" stroke-width="5" fill="none"/></svg>`,
 phone:`<svg width="200" height="340" viewBox="0 0 200 340"><rect x="10" y="10" width="180" height="320" rx="28" fill="#161412"/><rect x="24" y="40" width="152" height="250" rx="8" fill="#B9CED6"/>${[0,1,2,3].map(i=>`<rect x="38" y="${60+i*56}" width="124" height="40" rx="6" fill="#FBF8F1" opacity=".8"/>`).join('')}</svg>`,
 house:c=>`<svg width="200" height="180" viewBox="0 0 200 180"><path d="M20 90 L100 20 L180 90 V170 H20Z" fill="${c||'#E7C77E'}" stroke="#161412" stroke-width="7"/><rect x="80" y="110" width="40" height="60" fill="#B4875A" stroke="#161412" stroke-width="5"/></svg>`,
};

// ===== 48: thử một lần – bẫy 4 =====
scene({n:48,s:616.5,e:625.8,html:`
  <div class="abs anton" id="b48T" style="left:150px;top:100px;font-size:80px">KHI MỘT NGƯỜI ĐANG ĐAU, ĐANG CÔ ĐƠN</div>
  <div class="card" id="b48B" style="left:560px;top:280px;width:800px;height:220px;border-radius:40px;padding:40px 50px;display:flex;align-items:center;justify-content:center">
   <svg class="abs" style="left:140px;bottom:-56px" width="90" height="70"><path d="M0 0 L90 0 L10 70Z" fill="#FBF8F1"/></svg>
   <div class="ital" style="font-size:62px" id="b48BT"></div></div>
  <div class="abs" id="b48Row" style="left:0;top:0;width:1920px;height:1080px">${trapRow('b48',560,TRAPS)}</div>`,
 upd(t,o){cam(o.cam,t,616.5,625.8,1,1.03);fade($('b48T'),t,616.78,.4);$('b48T').style.opacity*=1-P(t,at('thì',623.4),.3);
  const q=at('thử',621.9);pop($('b48B'),t,q-.3,.45,0,30);typeT($('b48BT'),t,q,'“Thử một lần thôi, không sao đâu”',26,false);
  [0,1,2,3].forEach(i=>slide($('b48t'+i),t,at('thuốc',619.6)+i*.12,0,600,[-3,2,-2,3][i],.45));
  [0,1,2].forEach(i=>{$('b48f'+i).style.transform='rotateY(180deg)';$('b48t'+i).style.opacity*=.45});
  const f=at('sập',625.2);flip($('b48f3'),t,f-.4);const z=eIO(P(t,f-.4,.8));$('b48t3').style.transform+=` scale(${1+.1*z}) translateY(${-20*z+Math.sin(Math.PI*P(t,f-.1,.25))*40}px)`;if(t>f)sfx('impact_low',f,.6)}});

// ===== 49: BS Trần Thị Hồng Thu =====
scene({n:49,s:625.8,e:641.9,html:`
  <div class="card torn" id="b49Q" style="left:150px;top:100px;width:1620px;height:330px;padding:44px 60px">
   <div class="lbl" style="font-size:22px;color:#8a8275;letter-spacing:3px">TS.BS TRẦN THỊ HỒNG THU · NGUYÊN PHÓ GĐ BỆNH VIỆN TÂM THẦN BAN NGÀY MAI HƯƠNG</div>
   <div class="ital" style="font-size:60px;margin-top:20px;line-height:1.2">Một hiểu lầm nguy hiểm: <span class="hl"><span class="mark" id="b49M"></span>“thử vài lần thì sẽ không nghiện”</span></div>
   <div class="stamp" id="b49St" style="right:60px;top:170px;font-size:74px;padding:8px 22px;background:rgba(251,248,241,.85)">HIỂU LẦM</div></div>
  ${[['HEROIN TRƯỚC ĐÂY','#B8AE9C',.45],['MA TÚY TỔNG HỢP BÂY GIỜ','#C9302A',1]].map(([n,c,v],i)=>`<div class="abs" id="b49c${i}" style="left:${150+i*620}px;top:500px;width:560px;height:480px">
    <div class="anton" style="font-size:44px">${n}</div>
    <div class="abs" style="left:0;top:90px;width:520px;height:46px;border:5px solid #161412;background:#FBF8F1"><div id="b49b${i}" class="abs" style="left:0;top:0;bottom:0;width:0;background:${c}"></div></div>
    <div class="lbl" style="position:absolute;top:150px;font-size:24px;color:#6d655a;letter-spacing:2px">ĐỘ MẠNH (MINH HỌA)</div></div>`).join('')}
  <div class="abs" id="b49Br" style="left:1400px;top:470px;text-align:center">${ICO.brain}<div class="lbl" style="font-size:26px;margin-top:10px;white-space:normal;width:300px;letter-spacing:2px">CƠ CHẾ HỌC TẬP CỦA NÃO</div></div>`,
 upd(t,o){cam(o.cam,t,625.8,641.9,1,1.03);slide($('b49QW'),t,625.65,0,-500,-.8,.5);
  sweep($('b49M'),t,at('thử',631.6),.6);slap($('b49St'),t,at('nghiện',634.2)+.2,-6);
  const h=at('heroin',635.6),m=at('mạnh',637.9);fade($('b49c0'),t,h-.3,.4);$('b49b0').style.width=(520*.45*eOut(P(t,h,.8)))+'px';
  fade($('b49c1'),t,at('tổng',637.2)-.3,.4);$('b49b1').style.width=(520*eOut(P(t,m,1)))+'px';
  pop($('b49Br'),t,at('cơ',639.9)-.2,.45,0,40);$('b49Br').style.filter=t>at('não',640.8)?'drop-shadow(0 0 18px #F5CF2E)':'none'}});

// ===== 50: Hữu Tín, An Tây =====
scene({n:50,s:641.9,e:656.6,html:`
  <div class="abs lbl" id="b50T" style="left:150px;top:100px;font-size:34px">NGƯỜI TRONG CUỘC CŨNG TỪNG NGHĨ VẬY</div>
  ${[['A06.jpg','HỮU TÍN','50% 70%','Phiên tòa 2023','“chỉ mới dùng lần đầu vì tò mò”'],['A02.jpg','AN TÂY','50% 18%','Lời khai','bắt đầu dùng từ khoảng năm 2020']].map(([f,n,pos,k,q],i)=>`
   <div class="card" id="b50p${i}" style="left:${150+i*840}px;top:180px;width:300px;height:380px">${photo(f,pos)}<div class="tape" style="left:-10px;bottom:-18px;font-size:40px">${n}</div></div>
   <div class="abs" id="b50q${i}" style="left:${480+i*840}px;top:200px;width:460px"><div class="lbl" style="font-size:24px;color:#8a8275">${k.toUpperCase()}</div><div class="ital" style="font-size:46px;line-height:1.2;margin-top:10px">${q}</div></div>`).join('')}
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><path id="b50L" d="M990 820 H1780" stroke="#161412" stroke-width="7" stroke-linecap="round"/></svg>
  ${[['2020','bắt đầu dùng'],['2024','bị bắt']].map(([y,n],i)=>`<div class="abs" id="b50y${i}" style="left:${940+i*740}px;top:700px;width:120px;text-align:center"><div class="anton" style="font-size:56px;color:${i?'#C9302A':'#151515'}">${y}</div><div class="dot" style="position:relative;margin:14px auto 0;width:48px;height:48px;background:${i?'#C9302A':'#161412'}"></div><div class="ital" style="font-size:36px;margin-top:14px;white-space:nowrap">${n}</div></div>`).join('')}
  <div class="tape" id="b50G" style="left:1210px;top:860px;font-size:54px;background:#C9302A">4 NĂM</div>`,
 upd(t,o){cam(o.cam,t,641.9,656.6,1,1.03);fade($('b50T'),t,641.75,.4);
  const h=at('hữu',646.8);pop($('b50p0'),t,at('phiên',644.6)-.2,.45,-2,-60);fade($('b50q0'),t,h+.6,.4);
  const a=at('an',651);pop($('b50p1'),t,a-.2,.45,2,-60);fade($('b50q1'),t,a+.5,.4);
  const y=at('2020',653.3);draw($('b50L'),t,y-.2,1.4);fade($('b50y0'),t,y-.3,.3,10);fade($('b50y1'),t,at('bốn',655)-.2,.3,10);pop($('b50G'),t,at('bốn',655)+.2,.4,-3,0)}});

// ===== 51: dopamine =====
scene({n:51,s:656.6,e:675.9,dark:true,html:`
  <div class="abs" id="b51Ph" style="left:220px;top:220px">${ICO.phone}</div>
  <div class="abs lbl" id="b51Pt" style="left:150px;top:600px;font-size:30px;color:#F4EFE4;letter-spacing:2px">LƯỚT THÊM MỘT CHÚT…</div>
  <div class="abs anton" id="b51Clk" style="left:150px;top:120px;font-size:90px;color:#F4EFE4">00:47</div>
  <div class="abs" id="b51Br" style="left:760px;top:250px;text-align:center">${ICO.brain}<div class="lbl" style="font-size:30px;color:#F5CF2E;letter-spacing:2px;margin-top:10px">DOPAMINE</div><div class="ital" style="font-size:34px;color:#F4EFE4">cảm giác “muốn thêm nữa”</div></div>
  <div class="abs" id="b51Cmp" style="left:1200px;top:180px;width:620px;height:700px">
   ${[['ĐIỆN THOẠI',40,'#B9CED6'],['MA TÚY TỔNG HỢP',520,'#C9302A']].map(([n,h,c],i)=>`<div class="abs" style="left:${40+i*300}px;bottom:120px;width:200px">
     <div class="abs" id="b51b${i}" style="left:0;right:0;bottom:0;height:0;background:${c}"></div></div>
     <div class="abs lbl" style="left:${10+i*300}px;width:260px;bottom:50px;text-align:center;font-size:26px;color:#F4EFE4;letter-spacing:2px;white-space:normal">${n}</div>`).join('')}
   <div class="abs" style="left:0;right:0;bottom:114px;height:6px;background:#F4EFE4"></div>
   <div class="abs anton" id="b51H" style="left:300px;top:0;width:280px;text-align:center;font-size:58px;color:#F5CF2E">HÀNG TRĂM LẦN</div></div>
  <div class="card torn" id="b51N" style="left:300px;top:900px;width:1320px;height:120px;display:flex;align-items:center;justify-content:center"><div class="ital" style="font-size:46px">não nhớ rất nhanh: muốn hết mệt, hết buồn → tìm tới nó</div></div>`,
 upd(t,o){cam(o.cam,t,656.6,675.9,1,1.03);pop($('b51Ph'),t,656.45,.45,-3,60);fade($('b51Clk'),t,656.6,.4);
  $('b51Clk').textContent=`00:${String(47+Math.floor(Math.max(0,t-656.6)*2)%13).padStart(2,'0')}`;fade($('b51Pt'),t,at('lướt',659.2),.4);
  const d=at('dopamine',664.5);pop($('b51Br'),t,at('hệ',663.4)-.2,.45,0,40);$('b51Br').style.filter=t>d?`drop-shadow(0 0 ${14+8*Math.sin(t*8)}px #F5CF2E)`:'none';
  const m=at('mạnh',669);fade($('b51Cmp'),t,at('ma',667.8)-.3,.4,0);
  [[at('điện',669.8),40],[at('hàng',670.2),520]].forEach(([a,h],i)=>{$('b51b'+i).style.height=h*eOut(P(t,a,i?1.2:.4))+'px'});pop($('b51H'),t,at('lần',671.2),.4,0,-20);
  slide($('b51NW'),t,at('não',671.6),0,300,0,.45)}});

// ===== 52: não ưu tiên chất kích thích =====
const PRI=['GIẤC NGỦ','GIA ĐÌNH','DANH DỰ','SỰ NGHIỆP'];
scene({n:52,s:675.9,e:685.1,html:`
  <div class="abs anton" id="b52T" style="left:150px;top:100px;font-size:72px">NÃO BẮT ĐẦU XẾP LẠI THỨ TỰ ƯU TIÊN</div>
  <div class="abs" style="left:560px;top:230px;width:800px;height:800px">
   ${PRI.map((n,i)=>`<div class="card" id="b52r${i}" style="left:0;top:${110+i*130}px;width:800px;height:110px;display:flex;align-items:center;padding-left:40px;gap:30px"><div class="anton" style="font-size:54px;color:#8a8275">${i+2}.</div><div class="anton" style="font-size:60px">${n}</div></div>`).join('')}
   <div class="card" id="b52D" style="left:0;top:110px;width:800px;height:110px;display:flex;align-items:center;padding-left:40px;gap:30px;background:#C9302A"><div class="anton" style="font-size:54px;color:#FBF8F1">1.</div><div class="anton" style="font-size:60px;color:#FBF8F1">CHẤT KÍCH THÍCH</div></div></div>
  <div class="src" style="left:150px;top:1010px">Theo BS Trần Thị Hồng Thu (VOV)</div>`,
 upd(t,o){cam(o.cam,t,675.9,685.1,1,1.03);fade($('b52T'),t,675.75,.4);
  PRI.forEach((n,i)=>fade($('b52r'+i),t,675.9+i*.15,.3,10));
  const u=at('ưu',678.2);const p=eIO(P(t,u-.2,.9));
  const ks=[at('giấc',679.8),at('gia',680.6),at('danh',682.6),at('sự',683.3)];
  PRI.forEach((n,i)=>{const r=$('b52r'+i);const d=eIO(P(t,ks[i]-.3,.5));r.style.transform=`translateY(${130*p}px) rotate(${d*(i%2?2:-2)}deg)`;r.style.opacity=(1-.55*d)*(t>675.9+i*.15?1:0);if(t>ks[i])sfx('paper_slide',ks[i]-.3,.3)});
  const D=$('b52D');D.style.opacity=t>u-.6?1:0;D.style.transform=`translateY(${-500*(1-eOut(P(t,u-.6,.6)))}px) scale(${1+.04*Math.sin(Math.PI*P(t,u,.3))})`;if(t>u)sfx('stamp',u,.6)}});

// ===== 53: dung nạp =====
scene({n:53,s:685.1,e:694.7,html:`
  <div class="abs anton" id="b53T" style="left:150px;top:100px;font-size:84px">NÃO CHAI DẦN ĐI</div>
  <div class="abs" id="b53E" style="left:150px;top:260px;width:520px">
   <svg width="300" height="260" viewBox="0 0 300 260"><path d="M180 30 C 90 10, 40 80, 70 150 C 85 190, 60 220, 100 240 C 140 255, 150 200, 170 180 C 230 150, 260 50, 180 30Z" fill="#E2B48C" stroke="#161412" stroke-width="7"/><path d="M150 80 C 120 90, 120 140, 150 150" stroke="#161412" stroke-width="6" fill="none"/>
    <g stroke="#C9302A" stroke-width="7" stroke-linecap="round" id="b53W"><path d="M230 120 q 20 -20 0 -40"/><path d="M255 140 q 40 -40 0 -80"/></g></svg>
   <div class="ital" style="font-size:40px;margin-top:8px">như tai quen dần với tiếng ồn</div></div>
  <div class="abs" style="left:780px;top:220px;width:1000px;height:760px">
   <div class="abs" style="left:0;right:0;top:180px;height:0;border-top:6px dashed #C9302A"></div>
   <div class="abs lbl" style="left:0;top:130px;font-size:26px;color:#C9302A;letter-spacing:2px">CẢM GIÁC NHƯ LẦN TRƯỚC</div>
   <div class="abs" style="left:0;right:0;bottom:80px;height:6px;background:#161412"></div>
   ${[0,1,2,3].map(i=>`<div class="abs" id="b53b${i}" style="left:${40+i*240}px;bottom:86px;width:160px;height:0;background:${['#B8AE9C','#A8957A','#B5604F','#C9302A'][i]}"></div>
    <div class="abs lbl" style="left:${20+i*240}px;width:200px;bottom:30px;text-align:center;font-size:26px">LẦN ${i+1}</div>`).join('')}
   <div class="abs lbl" style="left:0;top:-30px;font-size:24px;color:#6d655a;letter-spacing:2px">LIỀU CẦN DÙNG (MINH HỌA)</div></div>
  <div class="stamp" id="b53St" style="left:1150px;top:90px;font-size:96px;padding:10px 26px;background:rgba(251,248,241,.85)">DUNG NẠP</div>`,
 upd(t,o){cam(o.cam,t,685.1,694.7,1,1.03);fade($('b53T'),t,684.95,.4);
  pop($('b53E'),t,at('tai',687.6)-.2,.45,0,40);$('b53W').style.opacity=t>at('tiếng',688.6)?(.4+.6*Math.abs(Math.sin(t*6))):0;
  const a=at('nhiều',690);[0,1,2,3].forEach(i=>{const h=[170,290,400,494][i]*eOut(P(t,a-.6+i*.35,.5));$('b53b'+i).style.height=h+'px'});
  slap($('b53St'),t,at('dung',694.2),-5)}});

// ===== 54: ma túy đá – thức trắng – ngáo đá =====
scene({n:54,s:694.7,e:704.4,dark:true,html:`
  <div class="abs anton" id="b54T" style="left:150px;top:100px;font-size:84px;color:#F4EFE4">RIÊNG VỚI MA TÚY ĐÁ</div>
  <div class="card" id="b54Cal" style="left:150px;top:240px;width:700px;height:560px;padding:30px">
   <div class="lbl" style="font-size:28px">THỨC TRẮNG NHIỀU NGÀY</div>
   <div class="abs" style="left:30px;top:90px;display:grid;grid-template-columns:repeat(7,86px);gap:8px">${Array.from({length:28},(_,i)=>`<div style="height:86px;background:#F1E9D8;position:relative;font-family:Fira;font-weight:700;font-size:22px;color:#8a8275;padding:6px">${i+1}<svg class="abs" id="b54x${i}" style="left:10px;top:10px;opacity:0" width="66" height="66"><path d="M8 8 L58 58 M58 8 L8 58" stroke="#C9302A" stroke-width="9" stroke-linecap="round"/></svg></div>`).join('')}</div></div>
  <div class="abs" id="b54Sp" style="left:1000px;top:230px;width:700px;height:600px">
   <svg id="b54Svg" width="700" height="600" viewBox="-350 -300 700 600"><path id="b54Spr" d="${(()=>{let d='M0 0';for(let a=0;a<6*Math.PI*2;a+=.15){const r=8+a*12;d+=` L${(r*Math.cos(a)).toFixed(1)} ${(r*Math.sin(a)).toFixed(1)}`}return d})()}" stroke="#E0473E" stroke-width="7" fill="none" stroke-linecap="round"/></svg>
   <div class="abs lbl" style="left:0;right:0;top:600px;text-align:center;font-size:34px;color:#F4EFE4;letter-spacing:3px">HOANG TƯỞNG · ẢO GIÁC</div></div>
  <div class="abs" id="b54N" style="left:1120px;top:880px"><div class="tape" style="position:relative;font-size:64px;background:#C9302A">“NGÁO ĐÁ”</div></div>`,
 upd(t,o){cam(o.cam,t,694.7,704.4,1,1.04);fade($('b54T'),t,694.55,.4);
  const w=at('thức',696.7);pop($('b54Cal'),t,w-.3,.45,-2,40);for(let i=0;i<28;i++){const a=w+.1+i*.06;$('b54x'+i).style.opacity=t>a?1:0;if(i%7==0&&t>a)sfx('pop',a,.3)}
  const h=at('hoang',700.6);fade($('b54Sp'),t,h-.5,.4,0);draw($('b54Spr'),t,h-.5,1.6);$('b54Svg').style.transform=`rotate(${(t-h)*40}deg)`;$('b54Svg').style.transformOrigin='350px 300px';
  pop($('b54N'),t,at('ngáo',703.4),.4,-3,0)}});

// ===== 55: Long Nhật =====
scene({n:55,s:704.4,e:720.0,html:`
  <div class="card" id="b55P" style="left:150px;top:150px;width:400px;height:540px">${photo('A04.jpg','50% 22%')}<div class="tape" style="left:-12px;bottom:-20px;font-size:48px;transform:rotate(-2deg)">LONG NHẬT</div></div>
  <div class="card torn" id="b55C" style="left:640px;top:150px;width:1130px;height:400px;padding:50px 60px">
   <div class="lbl" style="font-size:26px;color:#8a8275">THEO THÔNG TIN TỪ CÔNG AN TP.HCM</div>
   <div class="ital" style="font-size:52px;line-height:1.25;margin-top:16px">Khai đã dùng ma túy đá <span class="hl"><span class="mark" id="b55M"></span>từ đầu năm 2026</span>, cùng với những người khác</div></div>
  <div class="abs" id="b55Cal" style="left:640px;top:620px;width:1130px;height:300px">
   <div class="card" style="left:0;top:0;width:220px;height:240px;text-align:center;padding-top:20px;background:#C9302A"><div class="lbl" style="font-size:26px;color:#FBF8F1">ĐẦU NĂM</div><div class="anton" style="font-size:110px;color:#FBF8F1">2026</div></div>
   <svg class="abs" style="left:240px;top:80px" width="880" height="80"><path id="b55Ar" d="M10 40 H840" stroke="#161412" stroke-width="8" stroke-dasharray="20 14"/><path d="M820 15 L860 40 L820 65" id="b55Ah" stroke="#161412" stroke-width="8" fill="none" stroke-linecap="round"/></svg>
   <div class="abs ital" style="left:300px;top:170px;font-size:40px" id="b55K">một dịp vui chơi có thể kéo dài tới mức nào?</div></div>
  <div class="abs lbl" id="b55E" style="left:150px;top:760px;font-size:26px;letter-spacing:2px;color:#6d655a;white-space:normal;width:420px">VỤ ÁN ĐANG TRONG QUÁ TRÌNH TỐ TỤNG</div>`,
 upd(t,o){cam(o.cam,t,704.4,720,1,1.03);pop($('b55P'),t,704.25,.45,-2,-60);
  slide($('b55CW'),t,at('theo',705.9)-.2,500,0,1,.45);sweep($('b55M'),t,at('tết',710.6),.5);
  fade($('b55E'),t,at('vụ',713.4),.4);const k=at('kéo',716.4);fade($('b55Cal'),t,k-1.2,.4,20);draw($('b55Ar'),t,k-.4,1.4);$('b55Ar').style.strokeDasharray='20 14';$('b55Ah').style.opacity=t>k+1?1:0}});

// ===== 56: Châu Việt Cường (không hình nạn nhân) =====
scene({n:56,s:720.0,e:751.0,dark:true,html:`
  <div class="abs anton" id="b56T" style="left:150px;top:100px;font-size:76px;color:#F4EFE4">KHI MA TÚY ĐÁ CHIẾM LẤY TÂM TRÍ</div>
  <div class="card" id="b56P" style="left:150px;top:230px;width:300px;height:380px">${photo('A08.jpg','40% 25%')}<div class="tape" style="left:-12px;bottom:-18px;font-size:34px">CHÂU VIỆT CƯỜNG</div></div>
  <div class="abs anton" id="b56Y" style="left:520px;top:220px;font-size:120px;color:#E0473E">2018</div>
  ${[['MỘT ĐÊM CẢ NHÓM DÙNG MA TÚY'],['RƠI VÀO ẢO GIÁC'],['MỘT CÔ GÁI 20 TUỔI TỬ VONG']].map(([n],i)=>`<div class="abs" id="b56s${i}" style="left:520px;top:${390+i*100}px;display:flex;align-items:center;gap:22px">
    <div class="dot" style="position:relative;width:36px;height:36px;background:${i==2?'#E0473E':'#F4EFE4'};flex:none"></div><div class="anton" style="font-size:46px;color:${i==2?'#E0473E':'#F4EFE4'}">${n}</div></div>`).join('')}
  <div class="card" id="b56V" style="left:1340px;top:240px;width:460px;height:380px;padding:36px">
   <div class="lbl" style="font-size:26px;color:#8a8275">TỘI DANH</div><div class="anton" style="font-size:72px">GIẾT NGƯỜI</div>
   <div style="height:4px;background:#161412;margin:20px 0"></div><div class="lbl" style="font-size:26px;color:#8a8275">PHÚC THẨM</div><div class="anton" style="font-size:96px;color:#C9302A" id="b56N">11 NĂM TÙ</div></div>
  <div class="abs ital" id="b56Q" style="left:0;right:0;top:760px;text-align:center;font-size:56px;color:#F4EFE4;line-height:1.35">Một người trẻ đã ra đi.<br>Một người khác mất trọn tuổi thanh xuân sau song sắt.</div>
  <div class="abs ital" id="b56Z" style="left:0;right:0;top:940px;text-align:center;font-size:44px;color:#C8BFAE">Tất cả chỉ sau một đêm mà ai cũng nghĩ là cuộc vui.</div>`,
 upd(t,o){cam(o.cam,t,720,751,1,1.03);fade($('b56T'),t,719.85,.5);$('b56T').style.opacity*=1-P(t,at('đây',723.7),.4);
  const y=at('2018',726.4);pop($('b56P'),t,at('đây',723.7),.45,-2,-40);pop($('b56Y'),t,y-.1,.4,0,0);
  [at('sau',728.2),at('ca',730.3),at('khiến',733)].forEach((a,i)=>fade($('b56s'+i),t,a,.5,10));
  const v=at('kết',735.6);slide($('b56V'),t,v-.3,400,0,1,.5);$('b56N').style.opacity=t>at('mười',742.5)?1:0;
  const q=at('một',743.9);const sh=P(t,q-.4,.5);[0,1,2].forEach(i=>{$('b56s'+i).style.opacity*=1-.6*sh});$('b56V').style.opacity*=1-.5*sh;
  fade($('b56Q'),t,q,.6);fade($('b56Z'),t,at('tất',747.9),.6)}});

// ===== 57: 27 vụ =====
scene({n:57,s:751.0,e:759.5,html:`
  <div class="abs" id="b57Map" style="left:60px;top:40px">${vnMap('b57VN',.98)}</div>
  <div class="abs" style="left:0;top:0" id="b57Dots">${Array.from({length:27},(_,i)=>{const pts=['HN','CB','DN','QNg','HCM'];const k=pts[i%5];const p=vp(k,.98,60,40);return `<div class="dot" id="b57d${i}" style="left:${p[0]-14+(rnd(i)*80-40)}px;top:${p[1]-14+(rnd(i+50)*80-40)}px;width:28px;height:28px;background:#C9302A;border:3px solid #FBF8F1"></div>`}).join('')}</div>
  <div class="abs" id="b57B" style="left:1000px;top:250px"><div class="anton" style="font-size:300px;line-height:1;color:#C9302A" id="b57N">0</div><div class="anton" style="font-size:72px">VỤ ÁN</div>
   <div class="ital" style="font-size:44px;margin-top:10px;width:800px">do người loạn thần vì ma túy đá gây ra</div><div class="lbl" style="font-size:30px;margin-top:20px;color:#6d655a">TÍNH ĐẾN THÁNG 10/2025</div></div>
  <div class="src" style="left:1000px;top:1010px">Nguồn: Báo Đại biểu Nhân dân, 9/10/2025</div>`,
 upd(t,o){cam(o.cam,t,751,759.5,1,1.03);fade($('b57Map'),t,750.85,.5,0);fade($('b57B'),t,at('chỉ',752.7),.4);
  const a=at('hai',755.4);num($('b57N'),t,a-.4,1.6,0,27);for(let i=0;i<27;i++){const s=a-.4+i*.06;$('b57d'+i).style.opacity=t>s?1:0;$('b57d'+i).style.transform=`scale(${eBack(P(t,s,.25))})`}
  if(t>a)sfx('pop',a,.5)}});

// ===== 58: Prince vs nước vui =====
scene({n:58,s:759.5,e:776.0,html:`
  <div class="abs" style="left:0;top:0;width:960px;height:1080px;background:#E3D8C2" id="b58L">
   <div class="card" style="left:120px;top:130px;width:320px;height:420px">${photo('A10.jpg','50% 25%')}<div class="tape" style="left:-10px;bottom:-16px;font-size:36px">PRINCE</div></div>
   <svg class="abs" style="left:500px;top:250px" width="330" height="140" viewBox="0 0 330 140"><g transform="rotate(-12 165 70)"><rect x="25" y="35" width="280" height="80" rx="40" fill="#F4EFE4" stroke="#161412" stroke-width="7"/><path d="M65 35 h100 v80 h-100 a40 40 0 0 1 0 -80z" fill="#E7C77E"/></g></svg>
   <div class="abs ital" style="left:120px;top:640px;width:760px;font-size:46px;line-height:1.2">“chỉ là một viên thuốc giảm đau quen thuộc”</div>
   <div class="abs lbl" style="left:120px;top:80px;font-size:30px">Ở NƯỚC NGOÀI</div></div>
  <div class="abs" style="left:960px;top:0;width:960px;height:1080px;background:#F1E9D8" id="b58R">
   <div class="abs lbl" style="left:120px;top:80px;font-size:30px">Ở VIỆT NAM</div>
   <svg class="abs" style="left:150px;top:150px" width="300" height="420" viewBox="0 0 300 420"><path d="M40 20 H260 L230 400 H70Z" fill="rgba(150,200,230,.35)" stroke="#161412" stroke-width="8"/><path d="M58 120 H242 L226 390 H74Z" fill="#FF8FB0" opacity=".85"/><path d="M200 20 L240 -30" stroke="#C9302A" stroke-width="10"/></svg>
   <div class="abs" style="left:500px;top:220px">${ICON.people(3,'#2A2622')}</div>
   <div class="abs ital" style="left:120px;top:640px;width:760px;font-size:46px;line-height:1.2">“chỉ là một ly nước vui”</div></div>
  <div class="card torn" id="b58C" style="left:360px;top:780px;width:1200px;height:200px;display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div class="anton" style="font-size:76px">CÙNG MỘT CÁI BẪY</div><div class="ital" style="font-size:36px;color:#6d655a" id="b58S">không ai nghĩ lần này sẽ là lần mất kiểm soát</div></div>
  <div class="abs" id="b58Me" style="left:1720px;top:560px">${ICON.person('#C9302A',1.3)}</div>`,
 upd(t,o){cam(o.cam,t,759.5,776,1,1.02);
  slide($('b58L'),t,759.35,-960,0,0,.5,0);const v=at('còn',762.7);slide($('b58R'),t,v-.2,960,0,0,.5);
  const c=at('cùng',768.3);slide($('b58CW'),t,c-.3,0,400,0,.45);
  const n=at('chẳng',773);const p=eIO(P(t,n,1.6));$('b58Me').style.opacity=t>n?1:0;$('b58Me').style.transform=`translate(${-380*p}px,${60*p}px)`;if(t>n)sfx('paper_slide',n,.4)}});

// ===== 59: cái giá – sự nghiệp =====
scene({n:59,s:776.0,e:795.5,html:`
  <div class="abs anton" id="b59T" style="left:150px;top:100px;font-size:90px">CÁI GIÁ ĐẦU TIÊN: SỰ NGHIỆP</div>
  <div class="card" id="b59W" style="left:150px;top:240px;width:860px;height:740px;padding:0;overflow:hidden">
   <div style="height:70px;background:#2A2622;display:flex;align-items:center;padding-left:30px;font-family:Fira;font-weight:700;font-size:26px;color:#F4EFE4">Danh sách nghệ sĩ · trang minh họa</div>
   <div class="abs" style="left:30px;top:100px;display:grid;grid-template-columns:repeat(3,250px);gap:20px">
    ${[0,1,2,3,4,5].map(i=>`<div id="b59g${i}" style="height:280px;background:${i==1?'transparent':'#E6DCC8'};position:relative">${i==1?`<div class="abs" id="b59M" style="inset:0">${photo('A03.jpg','50% 18%')}</div><div class="abs" id="b59Mx" style="inset:0;border:5px dashed #C9302A;opacity:0"></div>`:`<div style="position:absolute;left:20px;right:20px;bottom:20px;height:18px;background:#C8BFAE"></div>`}</div>`).join('')}</div></div>
  <div class="abs" id="b59Sh" style="left:1080px;top:260px;width:700px">
   ${['Chương trình A','Chương trình B','Chương trình C'].map((n,i)=>`<div class="card" id="b59s${i}" style="position:relative;height:100px;margin-bottom:24px;display:flex;align-items:center;padding-left:30px;gap:24px">
     <svg width="56" height="56"><circle cx="28" cy="28" r="27" fill="#161412"/><path d="M22 16 L40 28 L22 40Z" fill="#FBF8F1"/></svg><div class="anton" style="font-size:44px">${n.toUpperCase()}</div>
     <div class="abs stamp" id="b59x${i}" style="right:20px;top:18px;font-size:34px;padding:4px 12px;border-width:5px">ĐÃ GỠ</div></div>`).join('')}</div>
  <div class="card torn" id="b59Q" style="left:1080px;top:640px;width:700px;height:340px;padding:40px">
   <div class="lbl" style="font-size:24px;color:#8a8275">AN TÂY TẠI PHIÊN TÒA VN10</div>
   <div class="ital" style="font-size:42px;line-height:1.25;margin-top:14px">ma túy đã hủy hoại sự nghiệp, cuộc sống và tương lai; nghĩ mình không còn cơ hội làm lại</div></div>`,
 upd(t,o){cam(o.cam,t,776,795.5,1,1.03);fade($('b59T'),t,775.85,.4);
  slide($('b59W'),t,at('sau',778),0,600,-1,.5);const g=at('gỡ',780.3);
  {const p=eIO(P(t,g,.7));$('b59M').style.transform=`translateY(${-500*p}px) rotate(${-20*p}deg)`;$('b59M').style.opacity=1-p;$('b59Mx').style.opacity=t>g+.4?1:0;if(t>g)sfx('paper_tear',g,.6)}
  [0,1,2].forEach(i=>{fade($('b59s'+i),t,at('chương',782.6)+i*.2,.3,0);slap($('b59x'+i),t,at('gỡ',784)+.2+i*.3,-6)});
  const q=at('an',787.5);const sh=P(t,q-.6,.5);$('b59Sh').style.opacity*=1-sh;slide($('b59QW'),t,q-.3,500,0,1,.45)}});

// ===== 60: gia đình giấu =====
scene({n:60,s:795.5,e:809.0,html:`
  <div class="abs anton" id="b60T" style="left:150px;top:100px;font-size:80px">KHÔNG CHỈ NGƯỜI TRONG CUỘC GÁNH</div>
  <div class="abs" id="b60H" style="left:200px;top:300px">${ICO.house('#E7C77E')}<div class="abs" style="left:70px;top:60px;width:60px;height:60px;border-radius:50%;background:#161412;opacity:.0" id="b60Sh"></div></div>
  <div class="abs anton" id="b60Q" style="left:200px;top:560px;font-size:70px;width:600px;line-height:1.1">NẾU NGƯỜI THÂN DÍNH VÀO THÌ SAO?</div>
  <div class="card torn" id="b60N" style="left:880px;top:250px;width:900px;height:620px;padding:50px 60px">
   <div class="lbl" style="font-size:26px;color:#C9302A">SÀI GÒN GIẢI PHÓNG · 15/3/2019</div>
   <div class="serif" style="font-size:60px;margin-top:14px">“Ngáo đá” – ngăn chặn cách nào?</div>
   <div style="height:4px;background:#161412;margin:26px 0 30px"></div>
   ${['Nhiều gia đình giấu chuyện con nghiện vì sĩ diện','Chỉ biết khi người đó đã có biểu hiện tâm thần'].map((n,i)=>`<div class="abs" id="b60r${i}" style="left:60px;top:${280+i*140}px;display:flex;gap:20px;width:780px"><div style="width:22px;height:22px;background:#C9302A;border-radius:50%;margin-top:18px;flex:none"></div><span class="hl ital" style="font-size:46px;white-space:normal;display:inline-block"><span class="mark" id="b60m${i}" style="top:8%"></span>${n}</span></div>`).join('')}
   <div class="src" style="right:60px;bottom:26px">Dựng lại từ bài báo</div></div>`,
 upd(t,o){cam(o.cam,t,795.5,809,1,1.03);fade($('b60T'),t,795.35,.4);pop($('b60H'),t,at('gia',797.6),.45,0,40);
  fade($('b60Q'),t,at('vậy',798.9),.4);const s=at('báo',801.6);slide($('b60NW'),t,s-.3,500,0,1,.45);
  sweep($('b60m0'),t,at('sĩ',803.3),.6);sweep($('b60m1'),t,at('biểu',807.6),.6);fade($('b60r0'),t,s+.6,.3,0);fade($('b60r1'),t,at('để',805.5),.3,0)}});

// ===== 61: nên / không nên =====
scene({n:61,s:809.0,e:823.8,html:`
  <div class="abs anton" id="b61T" style="left:150px;top:100px;font-size:80px">KHI NGƯỜI THÂN DÍNH VÀO</div>
  ${[['KHÔNG NÊN','#C9302A',['La rầy không đúng cách','Chỉ khuyên suông'],'✕'],['NÊN','#2F7D4F',['Nói chuyện lúc người đó tỉnh táo','Hỏi để họ được kể, không tra khảo','Cùng tới gặp bác sĩ, chuyên gia tâm lý'],'✓']].map(([h,c,items,m],i)=>`
   <div class="card torn" id="b61c${i}" style="left:${150+i*830}px;top:250px;width:790px;height:720px;padding:50px 56px">
    <div class="anton" style="font-size:80px;color:${c}">${m} ${h}</div><div style="height:5px;background:${c};margin:20px 0 30px"></div>
    ${items.map((n,k)=>`<div class="abs" id="b61i${i}_${k}" style="left:56px;top:${230+k*130}px;display:flex;gap:22px;width:680px"><div class="anton" style="font-size:52px;color:${c};flex:none">${m}</div><div class="ital" style="font-size:46px;line-height:1.2">${n}</div></div>`).join('')}
    ${i==0?`<div class="abs ital" id="b61Ex" style="left:56px;top:520px;font-size:36px;color:#6d655a;width:680px">“Con ơi, thương bố mẹ thì đừng chơi nữa…”</div>`:''}</div>`).join('')}`,
 upd(t,o){cam(o.cam,t,809,823.8,1,1.03);fade($('b61T'),t,808.85,.4);
  slide($('b61c0W'),t,at('chuyên',809.1),-400,0,-1,.45);fade($('b61i0_0'),t,at('la',810.3),.3,0);fade($('b61i0_1'),t,at('khuyên',811.7),.3,0);fade($('b61Ex'),t,at('con',812.8),.4);
  const n=at('điều',816.4);slide($('b61c1W'),t,n-.3,400,0,1,.45);[at('nói',817),at('hỏi',818.3),at('cùng',821.4)].forEach((a,k)=>fade($('b61i1_'+k),t,a-.1,.3,0))}});

// ===== 62: kỳ thị bị phạt =====
scene({n:62,s:823.8,e:838.6,html:`
  <div class="abs anton" id="b62T" style="left:150px;top:100px;font-size:80px">LUẬT ĐỨNG VỀ PHÍA NGƯỜI MUỐN QUAY LẠI</div>
  <div class="card" id="b62F" style="left:150px;top:270px;width:900px;height:460px;padding:50px 60px;background:#EFE6D2">
   <div class="lbl" style="font-size:24px;color:#8a8275;white-space:normal;letter-spacing:3px">TỪ 15/12/2025 · KỲ THỊ NGƯỜI SỬ DỤNG MA TÚY, NGƯỜI ĐANG CAI</div>
   <div class="anton" style="font-size:60px;margin-top:20px">CÓ THỂ BỊ PHẠT TỚI</div>
   <div class="anton" style="font-size:180px;line-height:1;color:#C9302A;margin-top:10px"><span id="b62N">0</span><span style="font-size:90px"> TRIỆU ĐỒNG</span></div></div>
  <div class="stamp" id="b62St" style="left:780px;top:600px;font-size:84px;padding:8px 22px;background:rgba(251,248,241,.85)">PHẠT</div>
  <div class="abs" id="b62D" style="left:1180px;top:300px;width:620px;height:500px">
   <div class="abs" style="left:40px;top:160px">${ICON.people(3,'#2A2622')}</div>
   <div class="abs" id="b62P" style="left:340px;top:160px">${ICON.person('#C9302A',1)}</div>
   <div class="abs ital" style="left:0;top:320px;font-size:40px;width:600px;line-height:1.2">càng bị xa lánh thì càng khó quay lại</div></div>
  ${srcTag('Nghị định 282/2025/NĐ-CP (hiệu lực 15/12/2025)',150,1010)}`,
 upd(t,o){cam(o.cam,t,823.8,838.6,1,1.03);fade($('b62T'),t,823.65,.4);
  const k=at('từ',826.8);slide($('b62F'),t,k-.2,-400,0,-1,.45);const m=at('hai',832.4);num($('b62N'),t,m-.2,.8,0,2);slap($('b62St'),t,m+.6,-8);
  const x=at('xa',836.4);fade($('b62D'),t,at('nghe',833.7),.4,0);$('b62P').style.transform=`translateX(${240*eIO(P(t,x-.3,1))}px)`}});

// ===== 63: hỗ trợ cai tự nguyện =====
scene({n:63,s:838.6,e:854.3,html:`
  <div class="abs anton" id="b63T" style="left:150px;top:100px;font-size:80px">NHÀ NƯỚC HỖ TRỢ KINH PHÍ CAI TỰ NGUYỆN</div>
  ${[['TẠI GIA ĐÌNH',ICO.house('#E7C77E')],['TẠI CỘNG ĐỒNG',ICON.people(3,'#2A2622')],['TẠI CƠ SỞ',`<svg width="220" height="180" viewBox="0 0 220 180"><rect x="20" y="40" width="180" height="130" fill="#B9CED6" stroke="#161412" stroke-width="7"/><rect x="95" y="10" width="30" height="80" fill="#C9302A"/><rect x="70" y="35" width="80" height="30" fill="#C9302A"/></svg>`]].map(([n,svg],i)=>`
   <div class="card" id="b63c${i}" style="left:${150+i*360}px;top:270px;width:320px;height:340px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px">${svg}<div class="anton" style="font-size:44px">${n}</div></div>`).join('')}
  <div class="abs" id="b63D" style="left:1300px;top:230px;width:440px;height:640px;perspective:1600px">
   <div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 60%,#FFF2C4,#F5CF2E 50%,#E07A3B)"></div>
   <div class="abs" id="b63Lf" style="inset:0;background:#B4875A;border:10px solid #5a3f25;transform-origin:0 50%"><div class="abs" style="right:40px;top:310px;width:32px;height:32px;border-radius:50%;background:#E7C77E;border:4px solid #161412"></div></div></div>
  <div class="card torn" id="b63N" style="left:150px;top:720px;width:1080px;height:200px;display:flex;align-items:center;justify-content:center"><div class="ital" style="font-size:44px;text-align:center;line-height:1.25">dám nói ra sớm, trước khi pháp luật phải vào cuộc,<br>thì con đường quay lại vẫn còn mở</div></div>
  ${srcTag('Luật Phòng, chống ma túy 2025, Điều 30 và 32',150,1010)}`,
 upd(t,o){cam(o.cam,t,838.6,854.3,1,1.03);fade($('b63T'),t,838.45,.4);
  [at('gia',843.6),at('cộng',844.8),at('trại',846.4)].forEach((a,i)=>pop($('b63c'+i),t,a-.2,.45,[-2,2,-1][i],50));
  fade($('b63D'),t,at('tức',848.6)-.2,.4,0);$('b63Lf').style.transform=`rotateY(${-95*eIO(P(t,at('mở',853.5)-1.6,1.8))}deg)`;
  slide($('b63NW'),t,at('dám',849.2)-.2,0,300,0,.45)}});

// ===== 64: không phải dù – mà chính vì =====
scene({n:64,s:854.3,e:864.5,html:`
  <div class="card" id="b64C" style="left:300px;top:150px;width:1320px;height:300px;padding:40px 50px;background:#FFFDF8;display:flex;gap:30px;align-items:center">
   <div style="flex:none;width:96px;height:96px;border-radius:50%;background:${TONES[2]};display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:46px">T</div>
   <div class="ital" style="font-size:56px;line-height:1.25">“Có tiền, có danh, có tất cả rồi sao còn dại thế?”</div></div>
  <div class="abs" id="b64A" style="left:0;right:0;top:560px;text-align:center">
   <span class="anton" style="font-size:130px;position:relative;color:#8a8275" id="b64D">DÙ&nbsp;<svg class="abs" style="left:-20px;top:40px;overflow:visible" width="200" height="80"><path id="b64X" d="M0 60 L200 10" stroke="#C9302A" stroke-width="16" stroke-linecap="round"/></svg></span>
   <span class="anton" style="font-size:130px"> CÓ TẤT CẢ</span></div>
  <div class="abs" id="b64B" style="left:0;right:0;top:760px;text-align:center"><span class="hl anton" style="font-size:150px;color:#C9302A"><span class="mark" id="b64M"></span>CHÍNH VÌ</span><span class="anton" style="font-size:90px"> những thứ đi kèm</span></div>`,
 upd(t,o){cam(o.cam,t,854.3,864.5,1,1.03);pop($('b64C'),t,854.15,.45,-1,60,'paper_slide');
  const k=at('không',859.6);fade($('b64A'),t,k,.4,20);draw($('b64X'),t,at('chính',860.9)-.3,.35);
  fade($('b64B'),t,at('chính',860.9),.35,20);sweep($('b64M'),t,at('chính',860.9)+.3,.45)}});

// ===== 65: tóm tắt 4 bẫy =====
scene({n:65,s:864.5,e:878.7,html:`
  <div class="abs" id="b65Row" style="left:0;top:0;width:1920px;height:1080px">${trapRow('b65',240,TRAPS)}</div>
  <div class="tape" id="b65N" style="left:880px;top:740px;font-size:56px;background:#C9302A;transform:rotate(-2deg)">KHÔNG CHỈ DÀNH CHO NGƯỜI NỔI TIẾNG</div>`,
 upd(t,o){cam(o.cam,t,864.5,878.7,1,1.03);
  const ks=[at('cuộc',865),at('rủ',866.9),at('cô',869.4),at('thử',871.7)];
  [0,1,2,3].forEach(i=>{slide($('b65t'+i),t,864.35+i*.1,0,600,[-3,2,-2,3][i],.45,i?0:undefined);flip($('b65f'+i),t,ks[i]-.3);$('b65t'+i).style.transform+=` scale(${1+.06*Math.sin(Math.PI*P(t,ks[i],.5))})`});
  const n=at('không',876.4);const z=eIO(P(t,n-.3,.6));[0,1,2].forEach(i=>{$('b65t'+i).style.opacity=1-.55*z});$('b65t3').style.transform+=` scale(${1+.1*z})`;$('b65t3').style.zIndex=5;
  pop($('b65N'),t,n,.45,-2,40)}});

// ===== 66: người tiếp theo =====
scene({n:66,s:878.7,e:895.1,html:`
  <div class="abs anton" id="b66T" style="left:0;right:0;top:110px;text-align:center;font-size:84px">CHÊ TRÁCH THÌ DỄ. HIỂU MỚI KHÓ.</div>
  <div class="abs ital" id="b66S" style="left:0;right:0;top:230px;text-align:center;font-size:48px">nhưng chỉ có hiểu mới giúp người tiếp theo không trượt theo</div>
  <div class="card" id="b66Star" style="left:810px;top:360px;width:300px;height:400px;padding:12px">${sil('short',TONES[3])}<div class="abs" style="left:110px;top:-40px;font-size:70px;color:#F5CF2E">★</div><div class="tape" style="left:-10px;bottom:-18px;font-size:34px">NGƯỜI NỔI TIẾNG</div></div>
  ${['MỘT NGƯỜI BẠN','MỘT NGƯỜI EM','CON CỦA CHÚNG TA'].map((n,i)=>`<div class="card" id="b66p${i}" style="left:${330+i*480}px;top:380px;width:300px;height:400px;padding:12px">${sil(['cap','long','bun'][i],TONES[i])}<div class="tape" style="left:-10px;bottom:-18px;font-size:34px">${n}</div></div>`).join('')}`,
 upd(t,o){cam(o.cam,t,878.7,895.1,1,1.03);
  const a=at('chê',881.5);fade($('b66T'),t,a-.2,.4);fade($('b66S'),t,at('nhưng',885.6),.4);
  pop($('b66Star'),t,878.55,.45,-2,-60);const nx=at('chưa',889.8);const sw=eIO(P(t,nx-.2,.6));$('b66Star').style.opacity*=1-sw;
  [at('bạn',891.6),at('em',892.4),at('con',893.7)].forEach((x,i)=>pop($('b66p'+i),t,x-.15,.45,[-3,2,-2][i],-60))}});

// ===== 67: câu hỏi + hỗ trợ (mèo ghép sau) =====
scene({n:67,s:895.1,e:910.2,html:`
  <div class="abs" style="left:250px;top:930px;width:520px;height:60px;border-radius:50%;background:radial-gradient(ellipse,rgba(60,40,20,.35),transparent 70%)"></div>
  <div class="abs" id="b67V" style="left:900px;top:110px;width:900px">
   <div class="anton" style="font-size:66px">CÁI BẪY NÀO ĐÁNG SỢ NHẤT?</div>
   ${TRAPS.map((n,i)=>`<div class="card" id="b67o${i}" style="position:relative;height:84px;margin-top:20px;display:flex;align-items:center;gap:22px;padding-left:24px"><div class="anton" style="font-size:44px;color:#C9302A">${i+1}</div><div class="anton" style="font-size:40px">${n}</div></div>`).join('')}
   <div class="lbl" style="font-size:28px;margin-top:20px;color:#6d655a">KỂ CHO MÈO NGHE Ở PHẦN BÌNH LUẬN</div></div>
  <div class="card torn" id="b67H" style="left:900px;top:640px;width:900px;height:330px;padding:40px 50px">
   <div class="lbl" style="font-size:26px;color:#2F7D4F">ĐỪNG GIỮ MỘT MÌNH · TÌM TƯ VẤN TẠI</div>
   ${['Trạm y tế phường, xã','Cơ sở cai nghiện tự nguyện ở địa phương'].map((n,i)=>`<div class="abs" id="b67h${i}" style="left:50px;top:${100+i*100}px;display:flex;gap:20px;align-items:center"><div style="width:52px;height:52px;background:#2F7D4F;display:flex;align-items:center;justify-content:center;flex:none"><svg width="34" height="34"><rect x="12" y="2" width="10" height="30" fill="#FBF8F1"/><rect x="2" y="12" width="30" height="10" fill="#FBF8F1"/></svg></div><div class="anton" style="font-size:52px">${n.toUpperCase()}</div></div>`).join('')}</div>`,
 upd(t,o){const v=at('còn',895.2);fade($('b67V'),t,895.3,.4);TRAPS.forEach((n,i)=>fade($('b67o'+i),t,at('bốn',896.4)+.2+i*.15,.3,0));
  const q=at('cái',897.7)+.5;const pick=Math.floor(Math.max(0,t-q)*3)%4;TRAPS.forEach((n,i)=>{$('b67o'+i).style.background=(t>q&&t<at('kể',899.3)+.6&&pick==i)?'#F5CF2E':'#FBF8F1'});
  const h=at('nếu',901.4);const sw=P(t,h-.4,.4);slide($('b67HW'),t,at('đừng',904.2)-.4,0,400,0,.45);
  fade($('b67h0'),t,at('trạm',905.6)-.1,.3,0);fade($('b67h1'),t,at('cơ',907.2)-.1,.3,0)}});

// ===== 68: kết =====
scene({n:68,s:910.2,e:920.0,dark:true,html:`
  <svg class="abs" style="left:0;top:0" width="1920" height="1080"><defs><radialGradient id="spot2" cx="50%" cy="100%" r="80%"><stop offset="0" stop-color="#FFF2C4" stop-opacity=".9"/><stop offset="1" stop-color="#FFF2C4" stop-opacity="0"/></radialGradient></defs>
   <path id="b68Sp" d="M900 0 L1020 0 L1300 860 L620 860Z" fill="url(#spot2)"/><rect x="0" y="860" width="1920" height="220" fill="#0e0d10"/></svg>
  <div class="abs" id="b68Mic" style="left:930px;top:560px"><svg width="60" height="300" viewBox="0 0 60 300"><rect x="10" y="0" width="40" height="70" rx="20" fill="#26242b"/><rect x="26" y="70" width="8" height="220" fill="#26242b"/><rect x="0" y="286" width="60" height="12" rx="6" fill="#26242b"/></svg></div>
  <div class="abs ital" id="b68A" style="left:0;right:0;top:200px;text-align:center;font-size:58px;color:#F4EFE4">Ánh đèn sân khấu có thể khiến một người nổi tiếng,</div>
  <div class="abs ital" id="b68B" style="left:0;right:0;top:300px;text-align:center;font-size:58px;color:#F5CF2E">nhưng không bao giờ khiến người ấy hết đau.</div>
  <div class="abs" id="b68E" style="left:0;right:0;top:640px;text-align:center"><div class="lbl" style="font-size:32px;color:#C8BFAE">KÊNH</div><div class="anton" style="font-size:130px;color:#F4EFE4">TÊN KÊNH</div></div>`,
 upd(t,o){const off=at('đau',914.6)+.3;const lit=P(t,910.2,.3)*(1-.85*P(t,off,2.4));$('b68Sp').style.opacity=lit;
  fade($('b68A'),t,at('ánh',910.4),.6);fade($('b68B'),t,at('nhưng',913.2),.6);fade($('b68E'),t,off+1.6,.8);$('b68Mic').style.opacity=1-P(t,off+1,.8);
  $('grain').style.opacity=.9}});
