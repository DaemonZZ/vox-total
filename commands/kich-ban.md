---
description: Giai đoạn 1 - Kịch bản: từ ý tưởng hoặc video nguồn tới kịch bản chốt (yêu cầu chính, các giai đoạn sau cần nó)
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: $ARGUMENTS (số video, ví dụ `005`).

Chưa có thư mục video: chạy theo `/vox-total:new-video <số>` (hỏi AUTO, tạo thư mục, hỏi lối vào). Đã có: `studio.py progress <số>` rồi gọi skill `script` và làm tiếp từ bước đang dở. Kết thúc khi cổng `script_locked` được người dùng duyệt (`08_final.txt`); báo kịch bản đã sẵn sàng và nói các giai đoạn tiếp theo (`/vox-total:dung-video`, `/vox-total:lam-thumbnail`, `/vox-total:lam-seo`, `/vox-total:giao-hang`) chỉ chạy được từ lúc này. Không tự chuyển sang giai đoạn khác khi người dùng chưa bảo.

**Auto mode bật:** xong giai đoạn này thì tự chạy giai đoạn kế tiếp, không dừng hỏi "làm tiếp không" (xem mục "không dừng giữa các bước" trong skill); chỉ dừng ở cổng người dùng hoặc `escalate_if`.
