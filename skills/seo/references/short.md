# SEO cho Short (khi `VIDEO.json` có `short: true`)

- **Nghiên cứu từ khóa vẫn bắt buộc** (`references/research.md`: ≥ 4 loại nguồn, file bằng chứng `script/data/seo-keywords.md`, bảng `tag | nguồn | tín hiệu`). Dùng lại `data/chinh/seo-keywords.md` của video chính làm điểm xuất phát, nhưng từ khóa chính là của **riêng Short** (góc kể hẹp hơn): tìm thêm gợi ý tìm kiếm và Short đứng đầu cho góc đó.
- **Không có chương**: bỏ qua `chapters_filled` (tool không đòi cổng này cho Short).
- **Tiêu đề** ≤ 60 ký tự, từ khóa và móc ở đầu, đúng nội dung Short.
- **Mô tả**: 2–3 dòng nói đúng ý Short, một dòng "Xem đầy đủ: <link/tên video chính>", 3–5 hashtag gồm `#Shorts`.
- **Tags**: 5–10, mỗi tag có dòng nguồn trong bảng bằng chứng. Kiểm bằng `check_tags.py script/tags.txt --evidence script/data/seo-keywords.md --main "<từ khóa chính>"`.
- File: `script/10_metadata.md`, `script/tags.txt` như video thường (giao hàng chép vào `Tài liệu/`).
