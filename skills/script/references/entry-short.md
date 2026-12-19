# Entry: Short độc lập (video dọc ≤ 59 s với kịch bản mới)

Dùng khi video được tạo bằng `studio.py short new <mã chính>` (VIDEO.json có `short: true`, `kieu_short: doc-lap`). Đây là một video ngắn **trọn vẹn và độc lập**, không phải đoạn trích.

**Tài liệu tham khảo** (chỉ để lấy sự kiện, không lấy câu chữ): `data/chinh/final.txt` (kịch bản video chính), `factcheck.md`, `seo-keywords.md`, `source_transcript.txt` nếu có. `data/chinh/khong_trich.txt` là bản ghép dùng cho bộ kiểm tra trùng.

1. **Chốt góc kể (thay cho bước từ khóa/cụm)**: đọc kịch bản video chính và chọn **một ý duy nhất** hợp với 20–59 giây: một sự thật gây sốc, một câu hỏi người xem hay hỏi, một hiểu lầm cần sửa. Đưa 2–3 góc có lý do (người dùng chọn; auto bật thì agent chọn góc mạnh nhất và ghi `--note`), điền vào `script/02_goc.md` (ý chính, móc mở đầu, cú chốt, câu dẫn về video chính) → duyệt `cluster_chosen` (cổng này chỉ cần `02_goc.md` và `data/chinh/final.txt`).
2. **Phân tích văn phong + dàn ý** (`03_style_analysis.md`, `04_outline.md`) → `outline_approved`. Dàn ý một phần duy nhất: **móc (≤ 3 giây, khoảng 12 âm tiết) → ý chính theo 2–3 nhịp → cú chốt → một câu dẫn về video chính** (nói tên chủ đề, không đọc lại câu của video chính). Ngân sách **200–230 âm tiết** (đo lại bằng độ dài voice thật, tốc độ voice theo kênh, vượt 59 giây thì cắt).
3. **Viết `script/p0.txt`** (một phần). Chạy bộ kiểm tra: `check_script.py script/p0.txt --style <style.json> --source data/chinh/khong_trich.txt --notebook <notebook.md>`. Mọi ERROR trùng 6 từ với video chính hoặc video gốc phải viết lại câu. Câu ngắn, nói được trong một hơi, mỗi câu một ý; không dùng "như đã nói ở trên"; Short phải hiểu được khi chưa xem video chính.
4. **Đánh giá chuyên gia ít nhất 2 vòng, soát dấu hiệu văn máy (`ai-signs.md`), kiểm chứng, bản cuối** như video thường (`06_review_v1/v2/independent`, `09_factcheck.md`, `08_final.txt`). Có thể dùng lại số liệu đã kiểm chứng ở `data/chinh/factcheck.md` nhưng ghi rõ "lấy từ kiểm chứng video chính" và kiểm tra lại số nào bạn thêm mới.
5. Chốt `script_locked` (người dùng). Rồi chuyển sang `produce` (xem `skills/produce/references/short.md`).
