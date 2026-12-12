---
description: Xem các kênh, đổi kênh đang dùng, thêm kênh mới
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: $ARGUMENTS (tên kênh, hoặc `them <tên kênh>`). Trả lời bằng ngôn ngữ của người dùng.

1. `studio.py channels`: danh sách kênh (thư mục, thư viện, phong cách) và kênh đang dùng.
2. Có tên kênh trong tham số: `studio.py use "<tên>"`. `them <tên>`: `studio.py add-channel "<tên>" [--from "<kênh>"]` rồi chuyển sang `/vox-total:setup` cho kênh mới.
3. Không có tham số: hỏi bằng AskUserQuestion (mỗi kênh một lựa chọn, thêm "Thêm kênh mới").
4. Báo kênh đang dùng. Lệnh có số video (`gate`, `progress`, `finish`...) tự tìm đúng kênh theo thư mục video; trùng số ở hai kênh thì dùng kênh đang dùng, hoặc thêm `--channel "<tên>"` (đứng trước tên lệnh).
