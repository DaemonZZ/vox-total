---
description: Cài đặt kênh - hỏi tên kênh, host, logo, nơi lưu, API voice/ảnh/animation
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Trả lời bằng ngôn ngữ của người dùng. Chạy `python3 ~/.vox-total/plugin/bin/studio.py status` trước.

Hỏi lần lượt (AskUserQuestion, mỗi lượt vài câu), rồi ghi bằng `studio.py set ...`:
1. Tên kênh, tên host/nhân vật dẫn, ngôn ngữ, xưng hô và giọng kể.
2. Logo: đường dẫn ảnh, góc đặt, độ mờ (mặc định góc trên phải, 0.35).
3. Nơi lưu thành phẩm: `storage_dir` (thư mục Google Drive đồng bộ trên máy hoặc một thư mục local bất kỳ) và `work_dir` (thư mục làm việc local, mặc định `~/vox-total-work`; video đang làm nằm ở đây, nặng, được dọn sau khi xuất). Ngôn ngữ/quốc gia phụ đề: `subtitle_locale` (vd `vi_VN`).
4. Voice: nhà cung cấp (`ai33`, `elevenlabs`, `tu-gui`), khóa API, voice id, tốc độ. Khóa chỉ đưa vào `studio.py set-key`, không nhắc lại, không ghi vào file khác.
5. Ảnh: nhà cung cấp (`gemini`, `openai`, `tu-gui`). Animation: nhà cung cấp hoặc `khong`.
6. Nhạc nền: tự tạo (nhà cung cấp) hoặc không.
7. Văn phong kênh: hỏi kênh đã có sẵn tài liệu văn phong (sổ tay, quy tắc, bảng từ nhạy cảm, quy trình) ở đâu. Chạy `studio.py style-path`, ghi các đường dẫn đó vào `style.json` → `style_refs`; chưa có tài liệu nào thì cùng người dùng điền `voice.md`. Hỏi luôn lời kêu gọi: chỉ câu hỏi bình luận ở cuối, hay thêm một câu mời đăng ký nhẹ cuối phần mở (`cta.soft_subscribe_after_opening`: `off` / `flexible` / `required`).
8. **Mốc xác nhận `style_check_choice`:** hỏi bật hay tắt rà soát văn phong cho kênh (mặc định bật; tắt thì máy soát bỏ qua, người viết vẫn theo voice.md). Ghi bằng `studio.py style-check on|off`.
9. Môi trường: `studio.py install-env` (venv, Playwright Chromium, kiểm ffmpeg).
Cuối cùng chạy `studio.py status` và báo mục còn thiếu.
