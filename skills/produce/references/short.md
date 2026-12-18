# Dựng Short (video dọc 1080×1920, ≤ 59 giây)

Áp dụng khi `VIDEO.json` có `short: true` và `kieu_short: doc-lap`. Các cổng, auto mode và quy tắc "dựng đi" như video thường; chỉ khác phần sau.

1. **Phong cách**: chỉ `lemo-hon-hop` dựng được khung dọc (render có `--size 1080x1920`). Gắn bằng `studio.py style use lemo-hon-hop --video <id>`. Phong cách `giay-cat-dan` (HTML 1920×1080) chưa hỗ trợ Short.
2. **Giọng và SRT**: như thường (tốc độ voice theo kênh). Voice phải **≤ 59 giây**; dài hơn thì quay lại cắt kịch bản, không tăng tốc đọc.
3. **Bảng cảnh dọc**: mỗi cảnh 2–5 giây (nhịp nhanh hơn video chính), bố cục chủ thể ở giữa và nửa trên; **đáy 18 %, cạnh phải 12 %, đỉnh 10 % để trống** (vùng nút và tiêu đề của nền tảng). Cảnh đầu (≤ 3 giây) là móc: hình mạnh nhất, không logo mở đầu, không giới thiệu kênh.
4. **Ảnh asset (Flow)**: yêu cầu khung dọc 9:16 trong prompt; quy tắc Flow (một prompt lớn ≤ 20 ảnh, auto bật tự tạo) như thường.
5. **Dựng cảnh**: trang Lemo viết cho khung dọc 1080×1920, render `video.mjs <thư mục lemo> --size 1080x1920 --fps 30`, soi `still.mjs … --size 1080x1920` (xem toàn phim bằng bảng khung mỗi 2 giây).
6. **Mèo/host (nếu kênh có rig)**: ghép chồng bằng ffmpeg như thường nhưng canh lại cho khung dọc (đặt ở nửa dưới, trên vùng phụ đề, scale vừa chiều ngang); xem lại khung hình để chắc không che chữ.
7. **Trộn âm** như thường → lưu video đã có tiếng thành `out/<id>_master.mp4` (tên có `_master`, không phải `_short`).
8. **Hoàn thiện**: `studio.py short burn <id> [--video <file>] [--srt data/fixed.srt] [--words 6] [--size 68] [--cap-y 1250] [--no-logo]` → `out/<id>_<Kênh>_short.mp4`: đưa về đúng 1080×1920, đốt phụ đề trong vùng an toàn, gắn logo theo hồ sơ, chuẩn hóa -14 LUFS, và tự kiểm (khung, ≤ 59 giây, có tiếng; báo lỗi thì sửa rồi chạy lại). Xem 3 khung hình (đầu, giữa, cuối) trước khi duyệt `final_rendered`.
9. **Xem trước**: gửi chính file `out/<id>_<Kênh>_short.mp4` trong câu trả lời (không cần bản 720p riêng) → `preview_approved`.
