"""Tìm mắt trên thumbnail đã chụp (bản CHƯA có thanh che) và sinh HTML thanh đen che mắt.
Dùng: python scripts/thumb/eyebars.py <thumb.jpg> [ra.html]   (mặc định: eyebars.html cạnh ảnh)
Dùng YuNet (models/face_detection_yunet_2023mar.onnx). Thanh xoay theo đường nối 2 mắt,
rộng = khoảng cách mắt × 2.7, cao = max(34, khoảng cách × 0.62). In danh sách mặt tìm thấy để soi."""
import sys, math, pathlib, cv2
ROOT = pathlib.Path(__file__).resolve().parents[2]
src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else str(pathlib.Path(src).with_name('eyebars.html'))
im = cv2.imread(src); h, w = im.shape[:2]
det = cv2.FaceDetectorYN.create(str(ROOT / 'models/face_detection_yunet_2023mar.onnx'), '', (w, h), 0.6)
_, faces = det.detect(im)
divs = []
for f in (faces if faces is not None else []):
    (rx, ry), (lx, ly) = f[4:6], f[6:8]           # mắt phải, mắt trái (theo người trong ảnh)
    d = math.hypot(lx - rx, ly - ry); ang = math.degrees(math.atan2(ly - ry, lx - rx))
    cx, cy = (rx + lx) / 2, (ry + ly) / 2; bw = d * 2.7; bh = max(34, d * .62)
    print(f'mặt tại ({cx:.0f},{cy:.0f}) điểm tin cậy {f[14]:.2f}')
    divs.append(f'<div class="abs" style="left:{cx-bw/2:.0f}px;top:{cy-bh/2:.0f}px;width:{bw:.0f}px;height:{bh:.0f}px;'
                f'background:#0E0E0E;transform:rotate({ang:.1f}deg);box-shadow:0 3px 6px rgba(0,0,0,.35)"></div>')
open(out, 'w').write('\n'.join(divs)); print(out, len(divs), 'thanh')
