---
description: Tạo video mới - thư mục làm việc và thư mục xuất, chọn lối vào (ý tưởng hoặc video nguồn)
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: số video (thêm `short` nếu là Short), có thể kèm link/file video gốc. Chạy `studio.py status`; chưa setup thì bảo chạy `/vox-total:setup`.
**Kiểu làm video:** `studio.py kieu` cho biết kiểu mặc định của kênh (`day-du` = làm đầy đủ từ ý tưởng hoặc video nguồn; `clone-nhanh` = clone nhanh, bắt buộc video gốc). Chưa chọn thì hỏi (AskUserQuestion) và gợi ý lưu làm mặc định (`studio.py kieu <kiểu>`). Có kiểu mặc định: hỏi AUTO trước; **AUTO bật thì dùng ngay kiểu mặc định, không hỏi lại**; AUTO tắt thì hỏi (kiểu mặc định là lựa chọn đầu). Kiểu `clone-nhanh` chuyển sang `/vox-total:clone-nhanh` (thiếu video gốc thì xin, không tự chọn đề tài). Muốn một video khác kiểu mặc định: người dùng nói rõ, `new-video` thêm `--day-du`.
**Hỏi trước (AskUserQuestion): bật chế độ AUTO cho video này không?** Bật: agent tự quyết mọi mốc loại agent (không hỏi lại, chỉ báo cuối mỗi giai đoạn); chỉ hỏi ở mốc loại người dùng và khi gặp điều kiện `escalate_if`. Tắt: hỏi ở mọi mốc. Rồi `studio.py new-video <số> --auto on|off`. Nếu lệnh báo video đã có: hỏi người dùng đây có phải làm lại không; đồng ý thì chạy lại với `--redo` (thư mục cũ được đổi tên giữ lại, cổng cũ không bị ghi đè). Sau `--redo`, đọc cảnh báo lệnh in ra và hỏi người dùng xử lý từng thứ của lần làm trước: file ở nơi lưu, tài liệu của kênh (Doc duyệt, bản chốt, kiểm chứng), mục sổ tay đã ghi; ghi lựa chọn vào `NOTES.md`. Rồi hỏi lối vào: (a) ý tưởng, (b) link video nguồn (khi chọn (b), skill `script` hỏi tiếp kiểu clone: giữ ý gốc, hay sửa đổi hợp lý có kiểm chứng, bản địa hoá, gợi ý câu từ). Chuyển sang skill `script`.

Người dùng muốn **clone nhanh** (có video gốc, không qua từ khóa/cụm): dùng `/vox-total:clone-nhanh <số> <video gốc>` (thư mục giao hàng `<số> - Clone`).
