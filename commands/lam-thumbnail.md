---
description: Giai đoạn 3 - Thumbnail theo quy trình youtube-thumbnail:thumbnail (cần kịch bản đã chốt)
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: $ARGUMENTS (số video, ví dụ `005`; thêm `anh-that` hoặc `anh-ve` để chọn phong cách ảnh cho video này, không ghi thì theo mặc định của session, đặt bằng `/youtube-thumbnail:phong-cach`, rồi `thumb_style` của kênh; chưa đặt thì hỏi).

**Cổng kịch bản (làm trước mọi việc):** chạy `studio.py gate check <số> script_locked`.
- Exit 0 (đã chốt kịch bản): làm tiếp.
- Exit 1: chưa chốt. Không làm giai đoạn thumbnail. Nếu có `script/08_final.txt` trong thư mục video (`studio.py progress <số>`), Auto mode bật (`studio.py auto <số>` ra `on`): KHÔNG hỏi, việc người dùng gọi giai đoạn này đã là xác nhận; chạy ngay lệnh gate approve dưới đây với `--note "auto: có 08_final.txt, người dùng yêu cầu chạy giai đoạn này"` rồi làm tiếp. Auto tắt: hỏi người dùng đúng một câu: đó có phải kịch bản cuối cùng đã chốt không? Chỉ khi họ nói đúng, chạy `studio.py gate approve <số> script_locked --by user --external --note "người dùng xác nhận kịch bản đã có (nhập từ ngoài quy trình)"` (`--external` bỏ qua các cổng review và kiểm chứng của skill kịch bản, chỉ cần có `08_final.txt`) rồi làm tiếp. Nếu họ có kịch bản ở nơi khác, nhờ họ đưa file, chép vào `script/08_final.txt`, rồi hỏi xác nhận như trên. Nếu chưa có kịch bản nào, nói ngắn là cần làm kịch bản trước và chỉ `/vox-total:kich-ban <số>`; dừng.
Chưa có thư mục video thì chỉ `/vox-total:new-video <số>`.

Gọi skill `thumbnail` (nó chạy quy trình `youtube-thumbnail:thumbnail`). Chưa có video cuối cũng làm được phần ý tưởng; vẽ/ghép ảnh thật cần nhân vật và ảnh của video, hỏi nếu thiếu.

**Auto mode bật:** xong giai đoạn này thì tự chạy giai đoạn kế tiếp, không dừng hỏi "làm tiếp không" (xem mục "không dừng giữa các bước" trong skill); chỉ dừng ở cổng người dùng, câu hỏi phong cách ảnh khi cả session và kênh chưa đặt mặc định, hoặc `escalate_if`.
