---
description: Xem video đang ở bước nào và làm tiếp
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Chạy `studio.py progress <số>`; báo bước hiện tại và chuyển sang giai đoạn tương ứng: `/vox-total:kich-ban`, `dung-video`, `lam-thumbnail`, `lam-seo`, `giao-hang`. Từ giai đoạn dựng trở đi cần cổng `script_locked` (mỗi lệnh tự kiểm).

**Auto mode bật:** xong giai đoạn này thì tự chạy giai đoạn kế tiếp, không dừng hỏi "làm tiếp không" (xem mục "không dừng giữa các bước" trong skill); chỉ dừng ở cổng người dùng hoặc `escalate_if`.
