"""Tách nền ảnh nhân vật bằng GrabCut (OpenCV, không cần model).
Dùng: python scripts/thumb/cutout.py <ảnh gốc> <ra.png> x y w h
x y w h: khung chữ nhật bao trọn người (pixel ảnh gốc). Mở ảnh ra đo trước.
Nền tường sáng/ít màu mà GrabCut còn sót: chỉnh khung hẹp lại, hoặc đánh dấu nền bằng mask
(xem ghi chú trong CLAUDE.md, mục Thumbnail)."""
import sys, cv2, numpy as np
from PIL import Image
def cut(src, out, rect, iters=8):
    im = cv2.cvtColor(np.asarray(Image.open(src).convert('RGB')), cv2.COLOR_RGB2BGR)
    mask = np.zeros(im.shape[:2], np.uint8); bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
    cv2.grabCut(im, mask, rect, bg, fg, iters, cv2.GC_INIT_WITH_RECT)
    m = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)          # giữ vùng lớn
    keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, 4] > 0.02 * m.size: keep[lab == i] = 255
    cnts, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    keep = np.zeros_like(m); cv2.drawContours(keep, cnts, -1, 255, -1)  # lấp lỗ
    keep = cv2.morphologyEx(keep, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    a = cv2.GaussianBlur(keep, (5, 5), 0)
    Image.fromarray(np.dstack([cv2.cvtColor(im, cv2.COLOR_BGR2RGB), a]), 'RGBA').save(out); print(out)
if __name__ == '__main__':
    s, o, *r = sys.argv[1:]
    cut(s, o, tuple(int(v) for v in r))
