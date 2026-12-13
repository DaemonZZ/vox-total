---
description: Clone nhanh một video - bắt buộc có video gốc; bỏ bước từ khóa/cụm, thư mục tên "<số> - Clone" cùng chỗ các video khác
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: $ARGUMENTS = `<số video> <link hoặc đường dẫn video gốc>`, ví dụ `004 https://…`.

**Bắt buộc có video gốc.** Thiếu số hoặc thiếu link/file: dừng, nói rõ cần cả hai (AskUserQuestion nếu cần), không tự chọn đề tài, không chuyển sang làm từ ý tưởng. Chạy `studio.py status`; chưa setup thì bảo chạy `/vox-total:setup`.

1. Hỏi AUTO như `/vox-total:new-video` (AskUserQuestion, bật/tắt), rồi `studio.py new-video <số> --clone "<video gốc>" --auto on|off`. Lệnh từ chối nếu link rỗng hoặc file không tồn tại. Video đã có: hỏi có phải làm lại không, đồng ý thì thêm `--redo`.
2. Thư mục: làm việc vẫn là `<thư mục làm việc>/<kênh>/<số>`; thư mục giao hàng là **`<số> - Clone`** (vd `004 - Clone`) nằm cạnh các video khác của kênh (sau khi `init-tree` thì trong `<N>.2 - Video …`). Kênh đặt kiểu mặc định `clone-nhanh` (kênh chuyên clone) thì không cần đánh dấu, thư mục chỉ là `<số>`. Thư viện: dòng mã `<số>`, cột **Loại = Clone**, cột **Nguồn tham khảo = link video gốc**.
3. Gọi skill `script` đường **clone nhanh** (đọc `references/entry-clone.md`), toàn bộ quy tắc kịch bản của kênh vẫn áp dụng. Kết thúc ở cổng `script_locked`.
4. Sau khi chốt kịch bản: auto mode bật thì dựng luôn, KHÔNG hỏi "Dựng luôn hay để sau?" (auto tắt mới hỏi). Dựng, thumbnail, SEO, giao hàng chạy như video thường (`/vox-total:dung-video`, `lam-thumbnail`, `lam-seo`, `giao-hang`); giao hàng chép vào `<số> - Clone`.

**Auto mode bật:** xong giai đoạn này thì tự chạy giai đoạn kế tiếp, không dừng hỏi "làm tiếp không" (xem mục "không dừng giữa các bước" trong skill); chỉ dừng ở cổng người dùng hoặc `escalate_if`.
