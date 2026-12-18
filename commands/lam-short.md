---
description: Làm Short (video dọc 9:16, ≤ 59 giây) cho video chính đã xong: video độc lập, kịch bản mới, chạy đủ kịch bản, dựng, thumbnail, SEO, giao hàng
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Tham số: $ARGUMENTS (mã video chính, ví dụ `005`; có thể kèm góc muốn kể; thêm `cat 0:45-1:20` nếu người dùng muốn **cắt một đoạn** từ video chính thay vì làm video độc lập). Trả lời bằng ngôn ngữ của người dùng.

1. `studio.py status` và `studio.py short plan <mã>`: video chính phải đã có kịch bản chốt (trong thư mục làm việc hoặc gói nguồn đã đóng); chưa có thì nói video chính phải làm xong trước và dừng.
2. Gọi skill `short`. Mặc định là **Short độc lập**: hỏi AUTO một lần, chạy `studio.py short new <mã> --chinh-title "…" --auto on|off`, rồi làm lần lượt như video thường: kịch bản (`/vox-total:kich-ban <mã>-S<k>`), dựng (`dung-video`), thumbnail dọc (`lam-thumbnail`), SEO (`lam-seo`), giao hàng (`giao-hang`). Các lệnh đó nhận mã Short, ví dụ `005-S1`. Short chỉ được tham khảo sự kiện của video chính, **không trích câu nào**.
3. Short đi vào thư mục `N.3 - Short <kênh>/<mã>-S<k>` và **thư viện Short riêng** (có cột video chính và ghi chú video chính).
4. `studio.py short list <mã>` liệt kê các Short đang làm; một video chính làm được nhiều Short (`005-S1`, `005-S2`…).

**Auto mode bật:** xong giai đoạn nào tự chạy giai đoạn kế tiếp (xem mục "không dừng giữa các bước" trong skill `script`); chỉ dừng ở các cổng người dùng còn lại và `escalate_if`.
