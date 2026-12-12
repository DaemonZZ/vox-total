# Phong cách: Lemo hỗn hợp (`lemo-hon-hop`)

Dựng cả video bằng **một trang canvas** theo thư viện Lemo-Opuscar (`~/lemo-opuscar`, khoảng 100 phong cách), trong đó **mỗi cảnh chọn một phong cách Lemo hợp với ý của đoạn kịch bản**, đổi phong cách khi đổi ý. Giấy cắt dán Vox chỉ làm nền nối hoặc cảnh có mèo/nhân vật dẫn truyện; **đa số thời lượng là đoạn Lemo**.

**Hợp với:** video giải thích có nhiều ý rời nhau cần đổi chất liệu liên tục: tiền, thủ tục, quy trình, so sánh, chuyện có nhân vật vẽ minh họa; khi muốn video phong phú hơn Vox thuần. **Không hợp:** chuyện lịch sử cần nhiều ảnh thật và tư liệu (dùng `giay-cat-dan`), kịch bản đi qua từng khu trong một không gian (dùng `mo-phong-khong-gian`).

## Nguyên tắc cốt lõi 
**Tăng Lemo, Vox chỉ nối.** Phần lớn thời lượng và số cảnh là Lemo; giấy cắt dán Vox chỉ làm nền nối giữa các đoạn hoặc cảnh có mèo/nhân vật dẫn. Không biến thành "Vox là chính, thêm vài cảnh Lemo". Khi lập bảng cảnh, đếm số cảnh: Vox không quá một phần nhỏ, và mỗi cảnh Vox phải có lý do nối/dẫn.

## Ví dụ ghép phong cách theo đoạn
| Đoạn kịch bản | Phong cách Lemo |
|---|---|
| Mở đầu, mở hồ sơ vụ việc, pháp lý | hồ sơ in chấm (halftone-dossier) |
| Con số, bảng giá, so sánh tiền | bảng tính (spreadsheet) |
| Chuyện có nhân vật, phản ứng | manga |
| Giải thích phép chia, tính toán | bảng đen phấn (chalkboard) |
| Cơ chế, vòng lặp, "bọn lừa đảo chạy bản đồ" | game: HUD, bản đồ ô vuông, ghi chú cập nhật |
| Hành trình, đường đi | bản đồ đường mòn |
| Đối thoại căng thẳng, kịch tính | phim câm |
| Đoạn nghiêm, chậm, tôn trọng nạn nhân | thủy mặc, không chọc cười |
| Thống kê, số lượng | biểu tượng người (pictogram) |
| Mua sắm, quảng cáo, đời thường | giao diện mua sắm |
| Câu dẫn, hỏi khán giả, kêu gọi | mèo dẫn truyện (rig) trên nền đơn giản |

## Cách làm (thay bước 3, 5, 8 của `produce`; bước khác giữ nguyên)
1. **Voice, SRT, mốc từ, nhạc** như thường lệ. Nhớ tốc độ voice theo quy tắc của kênh.
2. **Bảng cảnh** (`data/bang_canh.tsv` + Google Doc gửi duyệt): mỗi cảnh ghi mốc giây, câu, phong cách, hành động trên màn hình, ảnh cần. Chưa duyệt thì chưa dựng.
3. **Hình minh họa nhân vật, đồ vật: vẽ bằng Flow** (nền xám `#D9D9D9`, **ảnh màu**, không chữ). **Flow tạo tốt tối đa 20 ảnh một lượt: gom thành MỘT prompt lớn chứa nhiều ảnh (phần phong cách chung + từng mục "Item 1…N"), tối đa 20 ảnh/prompt; cần hơn 20 thì tách thành nhiều đợt (đợt 1 ≤ 20, đợt 2…), mỗi đợt một prompt lớn. Không gửi từng ảnh một.** **Auto mode bật = agent tự tạo trên Flow (dùng Chrome của người dùng), không hỏi "có tạo Flow không"**; chỉ dừng khi Chrome không kết nối, Flow đòi đăng nhập/CAPTCHA, hết hạn mức, hoặc số ảnh vượt giới hạn: lúc đó đưa prompt vào Doc cho người dùng tạo. Auto mode tắt: hỏi một lần cho cả video rồi nhớ câu trả lời (ghi `NOTES.md`), không hỏi lại từng đợt. Tách nền xám thành PNG trong suốt. Code không tự vẽ nhân vật, chỉ dựng khung, chữ, sơ đồ, hiệu ứng, bóng đen. Ảnh thật vẫn dùng khi có đúng lời (xem quy tắc riêng của kênh).
4. **Một trang Lemo** `lemo/`: `index.html`, `harness.js` ghép các đoạn `sc(t0, t1, fn)`, `times.js` (mốc từ, mốc cảnh), `kit.js`/`styles.js` (hàm vẽ dùng chung, tự viết theo mẫu trong `~/lemo-opuscar`), mỗi nhóm phong cách một file `seg_*.js` để chia việc cho nhiều subagent song song (nạp theo `?only=`). Mỗi cảnh dùng đúng mốc từ trong `times.js`, không đoán giây.
5. **Soi:** `cd ~/lemo-opuscar && node core/render/still.mjs <thư mục lemo> <giây…> --out <thư mục>`; xem toàn phim bằng bảng khung mỗi 4 giây, tìm khung trống, chữ cắt dấu (font Anton cắt dấu trong ô nhỏ, dùng Fira), chip đè nhau.
6. **Render:** `node core/render/video.mjs <thư mục lemo> --fps 30 --workers 6 --out lemo/out/video.mp4` (~200 giây phim mất ~3 phút). Kết quả có thể là `yuvj420p`: mã hóa lại `yuv420p` khi xuất final.
7. **Ghép mèo + âm:** mèo rig (nền xanh) ghép chồng bằng ffmpeg `colorkey=0x00FF00:0.30:0.06,despill=type=green`, scale 1843×1037, overlay x=-121 y=-2, fade vào 0.3 giây và ra 0.25 giây; nền cảnh có mèo chừa trống nửa trái. Trộn âm bằng `audio/mix*.py` (giọng + nhạc tự hạ + SFX, loudnorm -14 LUFS), chèn logo watermark theo quy tắc kênh, quét màn trống (không khoảng nào > 2 giây trơ).
8. **Thumbnail:** theo skill `thumbnail` của plugin (3 phương án, chờ chọn).

## Lưu ý
- Chủ đề nhạy cảm (nạn nhân thật): đoạn nghiêm dùng thủy mặc, nhịp chậm, vẽ tôn trọng; đường dây xấu chỉ là bóng đen.
- Lỗi đã gặp: Flow đầu tiên vẽ đen trắng (phải ghi rõ "full colour"); tên file trong zip Flow có ký tự lạ (giải nén bằng Python `zipfile`); `still.mjs` cần đường dẫn tuyệt đối.

> Mặc định của vox-total. Cần thư viện Lemo-Opuscar (`setup` tự tải về `~/lemo-opuscar` qua skill lemo-opuscar). Nền nối dùng `styles/giay-cat-dan`.
