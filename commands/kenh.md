---
description: Xem các kênh, đổi kênh đang dùng, thêm kênh mới
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: $ARGUMENTS (tên kênh, hoặc `them <tên kênh>`). Trả lời bằng ngôn ngữ của người dùng.

1. `studio.py channels`: danh sách kênh (thư mục, thư viện, phong cách) và kênh đang dùng.
2. Có tên kênh trong tham số: `studio.py use "<tên>"` (chỉ gắn kênh cho **session này**, khóa theo `CLAUDE_CODE_SESSION_ID`; session khác không đổi; thêm `--global` để đổi kênh chung của máy). `them <tên>`: `studio.py add-channel "<tên>" [--from "<kênh>"]` rồi chuyển sang `/vox-total:setup` cho kênh mới.
3. Không có tham số: hỏi bằng AskUserQuestion (mỗi kênh một lựa chọn, thêm "Thêm kênh mới").
4. Báo kênh đang dùng. Mỗi lệnh `studio.py` đọc lại kênh ở mỗi lần chạy theo thứ tự: `--channel` > biến `VOX_CHANNEL` > kênh gắn cho session > kênh chung của máy, và in `[kênh: X (nguồn)]` khi máy có nhiều kênh. Có nhiều kênh mà session chưa gắn kênh thì các lệnh ghi (`new-video`, `set`, `init-tree`, `style use`) từ chối cho tới khi chọn kênh. Lệnh có số video (`gate`, `progress`, `finish`...) tự tìm đúng kênh theo thư mục video; trùng số ở hai kênh thì dùng kênh đang dùng, hoặc thêm `--channel "<tên>"` (đứng trước tên lệnh).
