---
description: Chọn phong cách dựng (Vox cơ bản, Lemo hỗn hợp...) cho cả kênh hoặc cho một video
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: $ARGUMENTS (tên phong cách, và `--video <số>` nếu chỉ áp cho một video). Trả lời bằng ngôn ngữ của người dùng.

1. `studio.py style list [--video <số>]`: danh sách (mã, tên, hợp với) và phong cách đang dùng.
2. Có mã trong tham số thì dùng luôn. Không có thì hỏi bằng AskUserQuestion, mỗi lựa chọn là một phong cách (nhãn = tên, mô tả = "hợp với"), đánh dấu cái đang dùng.
3. Phong cách mặc định của kênh là cái được dùng tự động khi video bật auto mode (`studio.py style choose`); video tắt auto mode vẫn được hỏi. Áp dụng: `studio.py style use <mã> [--video <số>]`. Có `--video` thì chỉ video đó (ghi vào `VIDEO.json`); không có thì là mặc định của kênh cho các video tạo sau. Đang dở một video mà người dùng muốn đổi luôn thì thêm `--video`.
4. Báo phong cách đã chọn, áp cho đâu, và file hướng dẫn `styles/<mã>/STYLE.md`. Skill `produce` tự đọc phong cách bằng `studio.py style show --video <số>`.
