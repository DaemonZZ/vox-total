# SEO cho Short (khi `VIDEO.json` có `short: true`)

- **Nghiên cứu từ khóa vẫn bắt buộc** (`nghien-cuu.md` của skill `youtube-seo`: ≥ 4 loại nguồn, file bằng chứng `script/data/seo-keywords.md`, bảng `tag | nguồn | tín hiệu`). Dùng lại `data/chinh/seo-keywords.md` của video chính làm điểm xuất phát, nhưng từ khóa chính là của **riêng Short** (góc kể hẹp hơn): tìm thêm gợi ý tìm kiếm và Short đứng đầu cho góc đó.
- **Không có chương**: bỏ qua `chapters_filled` (tool không đòi cổng này cho Short).
- **Tiêu đề** độ dài tự do (ngắn đọc dễ hơn trên điện thoại), đúng nội dung Short.
- **Mô tả**: 2–3 dòng nói đúng ý Short, một dòng "Xem đầy đủ: <tên video chính hoặc link công khai của nó>", rồi dòng cuối là 3–5 hashtag gồm `#Shorts`.
- **Hashtag** là mục riêng (3–5, bắt đầu bằng `#`, có `#Shorts`).
- **Tags**: 5–10, viết **một dòng, cách nhau dấu phẩy, không có `#`**, mỗi tag có dòng nguồn trong bảng bằng chứng. Kiểm bằng `check_tags.py script/tags.txt --evidence script/data/seo-keywords.md --main "<từ khóa chính>"`.
- File: `script/10_metadata.md` (đủ chín mục như mẫu, không link tệp khác) và `script/tags.txt` (chỉ để làm việc). Kiểm bằng `check_metadata.py --short`. Giao hàng: tạo một Google Doc metadata trong `Tài liệu/` của Short.
