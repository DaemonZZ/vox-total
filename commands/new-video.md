---
description: Tạo video mới - thư mục làm việc và thư mục xuất, chọn lối vào (ý tưởng hoặc video nguồn)
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: số video (thêm `short` nếu là Short). Chạy `studio.py status`; chưa setup thì bảo chạy `/vox-total:setup`.
**Hỏi trước (AskUserQuestion): bật chế độ AUTO cho video này không?** Bật: agent tự quyết mọi mốc loại agent (không hỏi lại, chỉ báo cuối mỗi giai đoạn); chỉ hỏi ở mốc loại người dùng và khi gặp điều kiện `escalate_if`. Tắt: hỏi ở mọi mốc. Rồi `studio.py new-video <số> --auto on|off`. Nếu lệnh báo video đã có: hỏi người dùng đây có phải làm lại không; đồng ý thì chạy lại với `--redo` (thư mục cũ được đổi tên giữ lại, cổng cũ không bị ghi đè). Sau `--redo`, đọc cảnh báo lệnh in ra và hỏi người dùng xử lý từng thứ của lần làm trước: file ở nơi lưu, tài liệu của kênh (Doc duyệt, bản chốt, kiểm chứng), mục sổ tay đã ghi; ghi lựa chọn vào `NOTES.md`. Rồi hỏi lối vào: (a) ý tưởng, (b) link video nguồn (khi chọn (b), skill `script` hỏi tiếp kiểu clone: giữ ý gốc, hay sửa đổi hợp lý có kiểm chứng, bản địa hoá, gợi ý câu từ). Chuyển sang skill `script`.
