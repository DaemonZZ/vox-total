# Watercolor Hand-drawn Map 手绘水彩地图 · Bản đồ Màu nước Vẽ tay — Hướng dẫn phong cách

Làm từ trang trắng, bằng code (canvas 2D), không dùng ảnh vệ tinh. Ngữ pháp tham khảo: các video giải thích lịch sử, ngôn ngữ dạng bản đồ vẽ tay trên giấy màu nước. Không chép kịch bản, nhân vật, logo, bố cục cảnh hay nhạc của kênh nào.

> Một bản đồ phẳng vẽ tay trên giấy cũ: bờ biển thật vẽ bằng nét mực hơi run, vùng được nhắc tới loang màu nước từ một điểm ra, nhãn chữ và con dấu bật lên đúng lúc giọng đọc nói tới, mũi tên nét đứt vẽ dần chỉ hướng lan truyền. Khung hình trôi và phóng to rất chậm.

## 1. Bản chất, và những gì nó không phải
- **Hình đất thật, nét vẽ tay.** Bờ biển, đảo, ranh giới quốc gia lấy từ Natural Earth 1:10 triệu (miền công cộng), chỉ làm run nét. Không vẽ đồ lại, không bịa hình đất.
- **Màu nước kể chuyện vùng.** Mỗi lần loang là một ý: vùng ảnh hưởng, vùng bị chiếm, nơi một thứ lan tới. Một khung hình tối đa 3 màu loang.
- **Chỉ có bờ biển là nét đậm.** Biên giới giữa các nước không vẽ, trừ khi câu chuyện cần (khi đó vẽ riêng nước đó với `outline`).
- **Không phải** bản đồ vệ tinh (dùng `satellite-cutout-map`), không phải bản đồ 3D, không phải trang trình chiếu có khung tiêu đề.

## 2. Chất liệu
- **Giấy:** kem #EEE5D0, vệt loang lớn xanh ngọc #AAC4BA và vàng đất #E5C48C, hạt giấy, tối nhẹ bốn góc. Giấy đứng yên theo màn hình, bản đồ trôi trên đó.
- **Đất liền:** kem sáng #F7F1E2 phủ kín; nét viền mực #2A2420 dày khoảng 3,2 px (khổ ngang) với nét phác thứ hai lệch 2 px, mờ 35%.
- **Màu nước:** lan từ một điểm, mép nhiễu không đều, đậm nhạt theo hạt màu, mép loang hơi đậm hơn, tràn qua bờ biển vài pixel, hòa vào giấy bằng multiply.
- **Nét phụ:** núi chữ "^" mực đen, sóng gạch ngắn xanh ngọc, con dấu đỏ vuông bo góc, mũi tên nét đứt xanh mực đầu tam giác.

## 3. Màu
- Đỏ #C8412E = Việt Nam, chủ thể chính, con dấu, Hoàng Sa, Trường Sa.
- Vàng đất #E6BD6A, xanh ngọc #86BBA9 = hai vùng đối sánh. Màu thứ ba nếu cần: hồng đất #D9A08C hoặc xanh xám #9DB0C8.
- Chữ: nâu #4A3C2C cho tên nước, nâu đậm #7A4B12 / xanh đậm #245F57 cho tiêu đề theo màu vùng, xanh #3F7F78 cho tên biển, xanh mực #2F4F78 cho mũi tên.

## 4. Chữ
- Be Vietnam Pro Bold, viền kem quanh chữ để đọc được trên mọi nền, nét chữ được vuốt tròn. Kiểm dấu tiếng Việt trên từng nhãn.
- Tiêu đề vùng 48–54 px (khổ ngang) kèm gạch chân nét cọ cùng màu vùng và một dòng phụ nhỏ; tên nước 17–22 px viết hoa; tên biển viết thường.
- Khổ dọc: chữ to hơn 1,3 lần; nhãn tự thu nhỏ khi quá rộng và tự lùi vào trong khung.

## 5. Quy tắc bắt buộc
- **Hoàng Sa, Trường Sa:** khi khung hình có vùng này, bộ vẽ **tự** vẽ vòng tròn đỏ nét đứt và nhãn "QĐ. Hoàng Sa (Việt Nam)", "QĐ. Trường Sa (Việt Nam)"; không có tùy chọn tắt. Đảo của mọi nước trong hai vùng này đã bỏ khỏi dữ liệu, nên màu loang của nước khác không bao giờ phủ lên đó. Cảnh chỉ được chỉnh vị trí nhãn (`islands: [{dx, dy}, {dx, dy}]`).
- Biển Đông ghi "Biển Đông".
- Vùng ảnh hưởng, vùng văn hóa là khái niệm tương đối: lời đọc và nguồn phải nói rõ, không vẽ như biên giới chính trị.

## 6. Chuyển động
- 0–2 giây đầu cảnh: đất hiện, bờ biển tự vẽ dần.
- Mỗi màu loang 1,2–2,2 giây, bắt đầu đúng chữ được đọc. Nhãn và con dấu bật lên có nảy nhẹ (0,4 giây), lệch nhau 0,1–0,3 giây.
- Camera không bao giờ đứng yên: trôi và phóng to 5–10% mỗi cảnh. Đổi vùng thì nội suy camera qua nhiều mốc, không cắt.

## 7. Cách dựng (thư mục `engine/`)
- Bộ vẽ đi kèm plugin ở `~/.vox-total/plugin/styles/ban-do-mau-nuoc/engine/`. Khi làm video, chép cả thư mục này vào thư mục video (ví dụ `<video>/bando/`) rồi viết cảnh ở bản chép; không sửa bản trong plugin. Ảnh mẫu: `styleframe.jpg` cạnh file này.
- `wmap.js`: bộ vẽ. `data/coast.js`: bờ biển cả thế giới (2,6 MB). `scene.js`: một cảnh mô tả bằng dữ liệu (camera, vùng loang, nhãn, con dấu, núi, sóng, mũi tên; ghi chú ngay trong file). `index.html` nạp ba file đó.
- Cảnh mới: chép `scene.js` thành file khác, sửa nội dung. Tọa độ theo kinh độ, vĩ độ; vị trí cố định trên màn hình dùng `at: [x, y]` theo tỉ lệ khung. Khổ dọc: thêm `portrait: {...}` vào cảnh hoặc từng mục để ghi đè (camera, vị trí, cỡ chữ).
- Render (Python có playwright, ví dụ `~/.vox-total/venv/bin/python -I`):
  - Soi ảnh: `<bản chép>/tools/render.py <bản chép> <thư mục ra> --scene <cảnh>.js --stills 1,3.5,9`
  - Video: `<bản chép>/tools/render.py <bản chép> out.mp4 --scene <cảnh>.js [--size 1080x1920] --workers 4`
  - Khoảng 30 giây cho mỗi giây video (khổ ngang, 4 luồng).
- Dữ liệu khác: `tools/make_coast.py <ne_10m_admin_0_countries.json> <out.js> 0.05 [lon0,lon1,lat0,lat1]`.
- Dùng trong vox-total Lemo hỗn hợp: render cảnh thành đoạn mp4 rồi ghép vào video Lemo bằng `studio.py huashu ghep` (danh sách `giây<TAB>file`).

## 8. Lỗi đã gặp
- Bộ dữ liệu 1:110 triệu quá thô (bờ biển tròn, mất vịnh, đảo): dùng 1:10 triệu.
- Biên giới giữa các nước lọt ra thành vạch mờ khi đất liền không phủ kín hẳn: lớp đất liền phải đục và có viền cùng màu.
- Đảo nhỏ với nét viền dày thành chấm đen: bỏ đảo diện tích dưới ngưỡng (`area < 0.12` trong `make_coast.py`).
- Nhãn Hoàng Sa đè lên Philippines: đặt nhãn phía trên vòng tròn.
- Phông Fredoka của Lemo thiếu dấu tiếng Việt (U+1EA0–1EF1): dùng Be Vietnam Pro.
