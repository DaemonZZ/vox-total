---
description: Cài đặt kênh - hỏi tên kênh, host, logo, nơi lưu, API voice/ảnh/animation
---
Shorthand used below: `studio.py` = `python3 ~/.vox-total/plugin/bin/studio.py` (the link is created at session start).

Trả lời bằng ngôn ngữ của người dùng. Chạy `python3 ~/.vox-total/plugin/bin/studio.py status` trước.

**Nhiều kênh:** `studio.py channels` cho biết kênh đã có. Đã có kênh mà người dùng muốn thêm kênh mới: `studio.py add-channel "<tên kênh>" [--from "<kênh đã có>"]` (`--from` chỉ chép lựa chọn kỹ thuật: nhà cung cấp voice/ảnh, thư mục làm việc, model, ngôn ngữ; không chép thư mục, thư viện, logo, văn phong), rồi hỏi các mục dưới đây cho kênh mới. Muốn sửa kênh đã có: `studio.py use "<tên>"` rồi hỏi. Đừng dùng `set channel=` để đổi sang kênh khác (lệnh từ chối). Khóa API dùng chung cho mọi kênh.

Hỏi lần lượt (AskUserQuestion, mỗi lượt vài câu), rồi ghi bằng `studio.py set ...` (ghi vào kênh đang dùng):
1. Tên kênh, tên host/nhân vật dẫn, ngôn ngữ, xưng hô và giọng kể.
2. Logo: đường dẫn ảnh, góc đặt, độ mờ (mặc định góc trên phải, 0.35).
3. **Nơi lưu và cây thư mục kênh** (làm một lần, rồi mọi video theo cây này):
   a. Hỏi: lưu **trên Google Drive** (thư mục Drive đồng bộ trên máy) hay **local** (một thư mục bất kỳ).
   b. Drive: chạy `studio.py find-drive`; rỗng thì hướng dẫn cài Google Drive cho máy tính và đăng nhập, chờ người dùng báo xong; có nhiều tài khoản thì hỏi dùng cái nào (không gửi đường dẫn ra dịch vụ ngoài). Hỏi thư mục Workspace (gợi ý từ `workspace_goi_y`, hoặc tạo mới `WorkSpace` trong My Drive). Local: hỏi thư mục gốc.
   c. Cho người dùng xem cây sẽ tạo rồi xác nhận, với kênh số N:
      ```
      <thư mục gốc>/N - <Kênh>/
        N.0 - Thông tin kênh        ← logo, mô tả kênh, ảnh bìa (bỏ qua nếu kênh đã có thư mục N.0)
        N.1 - Kịch bản              ← chỉ tài liệu CHUNG của kênh (quy trình, kho chủ đề, sổ tay, thư viện)
        N.2 - Video <Kênh>          ← mỗi video một thư mục <số>/ (video, phụ đề, thumbnail, Ảnh, music, Tài liệu: MỌI Doc của video đó, kể cả kịch bản và bảng cảnh gửi duyệt)
        N.3 - Short <Kênh>
        CLAUDE-kenh.md              ← quy tắc riêng của kênh
        Thư viện <Kênh>.csv         ← bảng thư viện video, có sẵn dòng mẫu
      ```
      Thư mục riêng của kênh (vd Test Clone, Video dự phòng) do người dùng tự thêm.
   d. Tạo: `studio.py init-tree --root "<thư mục gốc>" --storage drive|local [--number N] [--create] [--library "<đường dẫn khác>"]`. Lệnh dùng lại thư mục kênh nếu đã có, ghi `channel_dir`, `video_dir`, `script_dir`, `short_dir`, tạo thư viện mẫu. Người dùng muốn đặt bảng thư viện ở chỗ khác thì dùng `--library`.
   e. Thư mục làm việc local (`work_dir`, mặc định `~/vox-total-work`; nặng, tự dọn sau khi giao: bảng asset tạm cũng nằm đây) và `subtitle_locale` (vd `vi_VN`).
   f. **Thư viện video:** hỏi kênh đã có Google Sheet thư viện chưa. Có: lấy link hoặc ID, `studio.py set library_sheet=<ID>` (chạy TRƯỚC `init-tree` để lệnh không tạo CSV); các cập nhật sau đó do Claude ghi vào Sheet bằng công cụ Sheets. Chưa có: hỏi muốn tạo Google Sheet mới (khuyến nghị) hay CSV. Sheet mới: chạy `studio.py library-template` rồi dựng đúng mẫu đó bằng công cụ Sheets (tab "Thư viện", hàng 3 nhóm, hàng 4 tiêu đề, cột Loại (Gốc/Clone), cột Ưu tiên Cao/Vừa có màu, Trạng thái 9 giá trị, cố định 5 cột đầu), tạo trong thư mục `N.0 - Thông tin kênh` hoặc thư mục kênh, rồi `studio.py set library_sheet=<ID>`. Mọi kênh dùng chung một mẫu cột; cột phụ riêng đặt sau Ghi chú. Kênh cũ có sheet khác mẫu: đối chiếu với `library-template` và đề nghị chuyển (di chuyển cột, không gõ lại để giữ link). CSV: `init-tree` tạo CSV mẫu.
4. Voice: nhà cung cấp (`ai33`, `elevenlabs`, `tu-gui`), khóa API, voice id, tốc độ. Khóa chỉ đưa vào `studio.py set-key`, không nhắc lại, không ghi vào file khác.
5. Ảnh: nhà cung cấp (`flow` = Flow qua Chrome, tự tạo khi auto bật, `gemini`, `openai`, `tu-gui`). Animation: nhà cung cấp hoặc `khong`.
6. Nhạc nền: tự tạo (nhà cung cấp) hoặc không.
7. **Sổ tay văn phong:** hỏi người dùng sổ tay văn phong (giọng, xưng hô, từ nhạy cảm, mẫu mở/kết) của kênh nằm ở đâu (AskUserQuestion, 3 lựa chọn):
   - **Đã có sổ tay:** nhờ họ cho đường dẫn file hoặc thư mục (có thể nhiều file); mỗi cái chạy `studio.py style-ref add "<đường dẫn>"`. Đường dẫn nằm trong thư mục kênh hoặc Workspace được lưu dạng `{kênh}/...` hoặc `{workspace}/...` nên đổi máy vẫn tìm thấy.
   - **Chưa có, tạo mới:** `studio.py style-ref new` tạo `style/so_tay_van_phong.md` từ mẫu trong thư mục kênh và nối vào kênh; rồi cùng người dùng điền (giọng, xưng hô, độ hài, từ cấm), hoặc để trống và điền dần sau mỗi video.
   - **Văn phong chung của Workspace:** hỏi thêm có dùng thư mục `Văn phong chung` (cạnh các thư mục kênh, trên Drive) không: `studio.py style-ref shared [file mẫu để chép vào]` tạo thư mục nếu chưa có (không ghi đè) và nối mọi file `.md` trong đó vào kênh. Đó là nguồn duy nhất cho quy tắc chung nhiều kênh (giọng nền, kho miếng vui, bảng nói tránh); sổ tay riêng của kênh thắng khi hai bên lệch. Sau mỗi video chốt, thêm một dòng vào kho miếng vui chung theo quy tắc chỉ-thêm, kèm mã kênh và tập.
   - **Tắt tính năng:** `studio.py style-ref off` (không đọc sổ tay, không cảnh báo thiếu văn phong; bật lại bằng `style-ref on`). `studio.py style-ref list` xem tình trạng.
   Rồi chạy `studio.py style-path` để kiểm. Hỏi luôn lời kêu gọi: chỉ câu hỏi bình luận ở cuối, hay thêm một câu mời đăng ký nhẹ cuối phần mở (`cta.soft_subscribe_after_opening`: `off` / `flexible` / `required`).
8. **Mốc xác nhận `style_check_choice`:** hỏi bật hay tắt rà soát văn phong cho kênh (gồm cả máy đếm khuôn câu hay lộ văn AI; mặc định bật; tắt thì máy soát bỏ qua, người viết vẫn theo voice.md). Ghi bằng `studio.py style-check on|off`.
8b. **Mốc xác nhận `retention_choice`:** hỏi một lần có bật kiểm nhịp giữ chân không (mặc định tắt). Bật thì dàn ý phải có bảng nhịp và máy chặn khi đáp án tới quá muộn, mở đầu lạc đề, quá nhiều ví von, lời mời đăng ký sai chỗ. Ghi bằng `studio.py retention-check on|off`. Nếu bật mà kênh có mời đăng ký, `cta.soft_subscribe_after_opening` phải là `flexible` hoặc `required` thì vị trí lời mời mới bị chặn.
9a. **Kiểu làm video mặc định của kênh:** hỏi (AskUserQuestion) kênh thường làm kiểu nào: `day-du` (từ ý tưởng hoặc video nguồn, đủ bước từ khóa/cụm) hay `clone-nhanh` (luôn có video gốc, bỏ từ khóa/cụm; kênh chuyên clone). Ghi bằng `studio.py kieu <kiểu>`. Khi auto mode của video bật thì kiểu này được dùng không hỏi lại; khi tắt vẫn hỏi.
9. **Phong cách dựng mặc định của kênh:** cho xem `studio.py style list`, hỏi chọn một (khi auto mode của video bật thì phong cách này được dùng tự động; khi tắt vẫn hỏi lại từng video). Ghi bằng `studio.py style use <mã>`.
9b. **Phong cách thumbnail mặc định của kênh:** hỏi (AskUserQuestion) `anh-that` (ảnh chụp, ảnh vệ tinh có nguồn), `anh-ve` (AI tạo ảnh, minh họa), hay để trống (hỏi theo từng video). Ghi bằng `studio.py set thumb_style=<mã>`; để trống thì bỏ qua lệnh này, xóa mặc định cũ bằng `studio.py set thumb_style=`.
10. Model theo giai đoạn: mặc định kịch bản dùng Opus, các bước còn lại dùng Sonnet (`studio.py model script|build`); đổi bằng `studio.py set model_script=<id> model_build=<id>` nếu người dùng muốn.
11. Môi trường: `studio.py install-env` (venv, Playwright Chromium, kiểm ffmpeg). Kênh dùng phong cách `lemo-hon-hop`: thêm `studio.py huashu install` (đoạn hoạt hình Huashu, khoảng 160 MB, tải từ GitHub ở bản đã ghim).
Cuối cùng chạy `studio.py status` và báo mục còn thiếu.
