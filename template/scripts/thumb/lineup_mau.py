"""Mẫu thumbnail "hàng nhận diện" (video dài 1280×720) (nền xanh, vạch chiều cao trắng, dải giấy trắng
xé cho tiêu đề, nhân vật dán sticker viền trắng, thanh đen che mắt). Tông: đỏ – đen – xanh – trắng.
Video mới: chép file này thành lineup.py, sửa TIÊU ĐỀ, tên ảnh L_*.png, vị trí/chiều cao nhân vật.
Chạy trong thư mục out/thumb<số>/:  python scripts/thumb/lineup.py (chạy trong out/thumb/)
Sinh 4 file: thumb_case_{cut,pencil}.html (không chữ) và thumb_case_{cut,pencil}_tieude.html (có chữ).
Thanh che mắt đọc từ eyebars.html (nếu có) trong thư mục hiện tại."""
import os
BARS=open('eyebars.html').read() if os.path.exists('eyebars.html') else ''
o=[]
for i,y in enumerate(range(260,721,30)):
    thick=(i%3==0)
    o.append(f'<line x1="0" x2="1280" y1="{y}" y2="{y}" stroke="#FFFFFF" stroke-width="{4 if thick else 2}" opacity="{.85 if thick else .45}"/>')
    if thick and i>0:
        v=190-i//3*10
        o.append(f'<text x="1262" y="{y-8}" text-anchor="end" font-family="Anton" font-size="26" fill="#FFFFFF">{v}</text>')
        o.append(f'<text x="18" y="{y-8}" font-family="Anton" font-size="26" fill="#FFFFFF">{v}</text>')
LINES=''.join(o)
TITLE_HTML='''  <div class="abs" id="title" style="left:0;right:0;top:22px;height:200px;display:flex;align-items:center;justify-content:center;gap:24px;font-family:Anton;line-height:1;white-space:nowrap">
    <span style="font-size:114px;color:#161412;letter-spacing:1px">VẾT DẦU LOANG</span>
    <span style="font-size:114px;color:#FFFFFF;background:#D7261E;padding:8px 22px 14px;transform:rotate(-2.5deg);box-shadow:0 8px 14px rgba(40,25,10,.35);letter-spacing:2px">SHOWBIZ</span>
  </div>
'''
for V in ['cut','pencil']:
    F="brightness(1.07) saturate(1.3) contrast(1.06)" if V=='cut' else "saturate(1.15)"
    html=f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8">
<style>
@font-face{{font-family:Anton;src:url(../../render/fonts/Anton-Regular.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1280px;height:720px;overflow:hidden}}
#s{{position:absolute;inset:0;background:#1D4FA3;overflow:hidden}}
#s::before{{content:"";position:absolute;inset:0;background:url(../../render/paper.png) center/1920px 1080px;mix-blend-mode:multiply;opacity:.22}}
#grain{{position:absolute;inset:0;background:url(../../render/grain.png);mix-blend-mode:multiply;opacity:.35;pointer-events:none}}
.abs{{position:absolute}}
.stk{{position:absolute;filter:drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 14px 18px rgba(40,25,10,.45))}}
.stk img{{display:block;height:100%;filter:{F}}}
.box{{position:absolute;border:4px dashed rgba(0,0,0,0)}}
</style></head><body>
<div id="s">
  <svg class="abs" style="left:0;top:0" width="1280" height="720">{LINES}</svg>
  <!-- dải giấy kem cho tiêu đề -->
  <svg class="abs" style="left:-10px;top:-10px;filter:drop-shadow(0 8px 10px rgba(40,25,10,.3))" width="1300" height="270" viewBox="0 0 1300 270"><path d="M0 0 H1300 V236 L1240 250 L1170 232 L1090 254 L1010 236 L930 250 L850 230 L770 252 L690 234 L610 250 L530 232 L450 254 L370 236 L290 250 L210 232 L130 252 L50 236 L0 248Z" fill="#FFFFFF"/></svg>
  <div class="box" id="titleArea" style="left:40px;top:26px;width:1200px;height:196px"></div>
  <div class="abs" id="title" style="left:0;right:0;top:22px;height:200px;display:flex;align-items:center;justify-content:center;gap:24px;font-family:Anton;line-height:1;white-space:nowrap">
    <span style="font-size:114px;color:#161412;letter-spacing:1px">VẾT DẦU LOANG</span>
    <span style="font-size:114px;color:#FFFFFF;background:#D7261E;padding:8px 22px 14px;transform:rotate(-2.5deg);box-shadow:0 8px 14px rgba(40,25,10,.35);letter-spacing:2px">SHOWBIZ</span>
  </div>
  <div class="stk" style="left:470px;top:218px;height:512px"><img src="L_p2_{V}.png"></div>
  <div class="stk" style="left:-170px;top:207px;height:587px"><img src="L_p1_{V}.png"></div>
  <!-- thanh đen che mắt (sinh bằng eyebars.py) -->
{BARS}
</div>
<div id="grain"></div>
</body></html>'''
    open(f'thumb_case_{V}.html','w').write(html.replace(TITLE_HTML,''));open(f'thumb_case_{V}_tieude.html','w').write(html)
