---
description: Giai đoạn 2 - Dựng video: giọng, storyboard, ảnh, cảnh, xem trước, bản cuối (cần kịch bản đã chốt)
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: $ARGUMENTS (số video, ví dụ `005`).

**Cổng kịch bản (làm trước mọi việc):** chạy `studio.py gate check <số> script_locked`.
- Exit 0 (đã chốt kịch bản): làm tiếp.
- Exit 1: chưa chốt. Không làm giai đoạn dựng video. Nếu có `script/08_final.txt` trong thư mục video (`studio.py progress <số>`), hỏi người dùng đúng một câu: đó có phải kịch bản cuối cùng đã chốt không? Chỉ khi họ nói đúng, chạy `studio.py gate approve <số> script_locked --by user --external --note "người dùng xác nhận kịch bản đã có (nhập từ ngoài quy trình)"` (`--external` bỏ qua các cổng review và kiểm chứng của skill kịch bản, chỉ cần có `08_final.txt`) rồi làm tiếp. Nếu họ có kịch bản ở nơi khác, nhờ họ đưa file, chép vào `script/08_final.txt`, rồi hỏi xác nhận như trên. Nếu chưa có kịch bản nào, nói ngắn là cần làm kịch bản trước và chỉ `/vox-total:kich-ban <số>`; dừng.
Chưa có thư mục video thì chỉ `/vox-total:new-video <số>`.

Gọi skill `produce`. Nhớ hai lần xác nhận trước khi render cả đợt: duyệt storyboard, rồi người dùng nhắn "dựng đi" (`build_go`).
