# Phong cách: Lemo hỗn hợp (`lemo-hon-hop`)

Dựng cả video bằng **một trang canvas** theo thư viện Lemo-Opuscar (`~/lemo-opuscar`, khoảng 100 phong cách), trong đó **mỗi cảnh chọn một phong cách Lemo hợp với ý của đoạn kịch bản**, đổi phong cách khi đổi ý. Giấy cắt dán Vox chỉ làm nền nối hoặc cảnh có mèo/nhân vật dẫn truyện; **đa số thời lượng là đoạn Lemo**.

**Hợp với:** video giải thích có nhiều ý rời nhau cần đổi chất liệu liên tục: tiền, thủ tục, quy trình, so sánh, chuyện có nhân vật vẽ minh họa; khi muốn video phong phú hơn Vox thuần. **Không hợp:** chuyện lịch sử cần nhiều ảnh thật và tư liệu (dùng `giay-cat-dan`), kịch bản đi qua từng khu trong một không gian (dùng `mo-phong-khong-gian`).

## Nguyên tắc cốt lõi 
**Tăng Lemo, Vox chỉ nối.** Phần lớn thời lượng và số cảnh là Lemo; giấy cắt dán Vox chỉ làm nền nối giữa các đoạn hoặc cảnh có mèo/nhân vật dẫn. Không biến thành "Vox là chính, thêm vài cảnh Lemo". Khi lập bảng cảnh, đếm số cảnh: Vox không quá một phần nhỏ, và mỗi cảnh Vox phải có lý do nối/dẫn.

**Đoạn Huashu cho thêm phong phú.** Xen các đoạn hoạt hình Huashu Art Motion (8 kiểu dựng: chữ động, biểu đồ, bảng trắng, Kurzgesagt, 3Blue1Brown, giao diện ra mắt, Vox cắt dán, nhân vật kể chuyện) vào những câu mà một kiểu dựng ấy nói rõ hơn Lemo: con số được nhấn, danh sách vài ý, chuỗi suy luận, cơ chế. Khoảng 10–25% thời lượng, mỗi đoạn 2–8 giây; Lemo vẫn là phần chính (máy ghép cảnh báo khi Huashu quá 40%). Không xếp hai đoạn Huashu liền nhau quá 2 lần.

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
| Một con số cần nhấn, câu chốt, danh sách 2–4 ý | Huashu `y5_kinetic_type` (chữ động) |
| Số liệu theo năm, tăng giảm, so sánh vài cột | Huashu `t3_finance_chart` (biểu đồ, số thật đã kiểm chứng) |
| Suy luận từng bước, "vì sao", quy trình | Huashu `y3_whiteboard` (bảng trắng vẽ dần) |
| Bên trong một thứ có gì, đổi tỉ lệ to nhỏ | Huashu `y1_kurzgesagt` |
| Cơ chế biến đổi một bước sang bước sau, công thức | Huashu `t1_3b1b` |
| Sản phẩm, ứng dụng, thông số, các bước dùng | Huashu `t2_keynote_ui` (có ảnh chụp màn hình thật thì đặt làm chính) |
| Tin tức, tài liệu, ảnh chụp bài báo cần khoanh một chỗ | Huashu `y2_vox` (ảnh thật, có nguồn) |
| Nhân vật kể trải nghiệm, phản ứng | Huashu `y4_storytime`, chỉ khi có bộ khung nhân vật (Flow: rest, talk, point, shrug) |

## Cách làm (thay bước 3, 5, 8 của `produce`; bước khác giữ nguyên)
1. **Voice, SRT, mốc từ, nhạc** như thường lệ. Nhớ tốc độ voice theo quy tắc của kênh.
2. **Bảng cảnh** (`data/bang_canh.tsv` + Google Doc gửi duyệt): mỗi cảnh ghi mốc giây, câu, phong cách, hành động trên màn hình, ảnh cần. Chưa duyệt thì chưa dựng.
3. **Hình minh họa nhân vật, đồ vật: vẽ bằng Flow** (nền xám `#D9D9D9`, **ảnh màu**, không chữ). **Flow tạo tốt tối đa 20 ảnh một lượt: gom thành MỘT prompt lớn chứa nhiều ảnh (phần phong cách chung + từng mục "Item 1…N"), tối đa 20 ảnh/prompt; cần hơn 20 thì tách thành nhiều đợt (đợt 1 ≤ 20, đợt 2…), mỗi đợt một prompt lớn. Không gửi từng ảnh một.** **Auto mode bật = agent tự tạo trên Flow (dùng Chrome của người dùng), không hỏi "có tạo Flow không"**; chỉ dừng khi Chrome không kết nối, Flow đòi đăng nhập/CAPTCHA, hết hạn mức, hoặc số ảnh vượt giới hạn: lúc đó đưa prompt vào Doc cho người dùng tạo. Auto mode tắt: hỏi một lần cho cả video rồi nhớ câu trả lời (ghi `NOTES.md`), không hỏi lại từng đợt. Tách nền xám thành PNG trong suốt. Code không tự vẽ nhân vật, chỉ dựng khung, chữ, sơ đồ, hiệu ứng, bóng đen. Ảnh thật vẫn dùng khi có đúng lời (xem quy tắc riêng của kênh).
4. **Một trang Lemo** `lemo/`: `index.html`, `harness.js` ghép các đoạn `sc(t0, t1, fn)`, `times.js` (mốc từ, mốc cảnh), `kit.js`/`styles.js` (hàm vẽ dùng chung, tự viết theo mẫu trong `~/lemo-opuscar`), mỗi nhóm phong cách một file `seg_*.js` để chia việc cho nhiều subagent song song (nạp theo `?only=`). Mỗi cảnh dùng đúng mốc từ trong `times.js`, không đoán giây.
4b. **Đoạn Huashu** (cảnh có phong cách `huashu:<kiểu dựng>` trong bảng cảnh). Lần đầu trên máy: `studio.py huashu install` (tải bản đã ghim vào `~/.vox-total/vendor/huashu-art-motion`, vá phông và xuống dòng tiếng Việt; `studio.py huashu status` để kiểm).
   - Mỗi cảnh một file `huashu/spec/<mã cảnh>.json` theo hợp đồng đoạn của Huashu (`references/09-视频动画语法.md`, mục 五 trong thư mục đã cài; ví dụ trong `scripts/engine/examples/`). `duration` = độ dài cảnh, `at` của từng cue = mốc từ trong `times.js` trừ giây bắt đầu cảnh, để chữ hiện đúng lúc giọng đọc. Cả video dùng **một** `theme` (`paper`, `poster`, `ink`, `navy`, `bauhaus`, `snow`, `wood`, `chalk`) hợp màu Lemo của video.
   - Chữ trên hình là tiếng Việt, ngắn (theo quy tắc chữ trên hình của kênh), số liệu lấy đúng từ `09_factcheck.md`, ghi nguồn trong `data.source` khi là biểu đồ. Ảnh trong cue: ảnh thật có nguồn ghi vào `credits.csv`, hoặc ảnh Flow. Không dùng nhân vật mẫu của Huashu (hình tác giả, Clawd).
   - Render: `studio.py huashu render <số> --spec huashu/spec/<cảnh>.json` → `huashu/out/<cảnh>.mp4`; muốn chồng lên cảnh Lemo (giữ nền Lemo) thì thêm `--alpha` (ra `.mov` nền trong suốt). Soi trước bằng `--stills 0.5,2,4`. Đoạn dài quá 8 giây bị cảnh báo: tách thành 2 cảnh khác kiểu.
   - Trong trang Lemo, khoảng thời gian của đoạn Huashu không mờ đục chỉ cần nền trơn cùng màu theme (đoạn sẽ phủ kín); đoạn `--alpha` thì cảnh Lemo bên dưới vẫn chạy.
   - Ghi `huashu/ghep.tsv`: mỗi dòng `giây bắt đầu<TAB>out/<cảnh>.mp4`.
   - Muốn một cảnh Lemo mang đúng chất một danh họa (Van Gogh, Monet, ukiyo-e, Bauhaus…): đọc thẻ công thức trong `references/风格配方/` của Huashu (bảng màu, nét, chuyển động đặc trưng, giới hạn) rồi tự viết cảnh trong trang Lemo. 35 cảnh mẫu của Huashu là bố cục cô gái và mèo, không dùng nguyên.
5. **Soi:** `cd ~/lemo-opuscar && node core/render/still.mjs <thư mục lemo> <giây…> --out <thư mục>`; xem toàn phim bằng bảng khung mỗi 4 giây, tìm khung trống, chữ cắt dấu (font Anton cắt dấu trong ô nhỏ, dùng Fira), chip đè nhau.
6. **Render:** `node core/render/video.mjs <thư mục lemo> --fps 30 --workers 6 --out lemo/out/video.mp4` (~200 giây phim mất ~3 phút). Kết quả có thể là `yuvj420p`: mã hóa lại `yuv420p` khi xuất final.
6b. **Ghép đoạn Huashu:** `studio.py huashu ghep <số>` đọc `huashu/ghep.tsv`, phủ từng đoạn lên `lemo/out/video.mp4` đúng giây, ra `lemo/out/video_huashu.mp4` (từ chối khi hai đoạn chồng nhau hoặc vượt độ dài video; giữ âm thanh nếu có). Các bước sau dùng file này thay `video.mp4`. Xem bảng khung quanh mỗi chỗ ghép: chữ đúng dấu, không cắt chữ, chuyển cảnh không giật.
7. **Ghép mèo + âm:** mèo rig (nền xanh) ghép chồng bằng ffmpeg `colorkey=0x00FF00:0.30:0.06,despill=type=green`, scale 1843×1037, overlay x=-121 y=-2, fade vào 0.3 giây và ra 0.25 giây; nền cảnh có mèo chừa trống nửa trái. Trộn âm bằng `audio/mix*.py` (giọng + nhạc tự hạ + SFX, loudnorm -14 LUFS), chèn logo watermark theo quy tắc kênh, quét màn trống (không khoảng nào > 2 giây trơ).
8. **Thumbnail:** theo skill `thumbnail` của plugin (3 phương án, chờ chọn).

## Lưu ý
- Chủ đề nhạy cảm (nạn nhân thật): đoạn nghiêm dùng thủy mặc, nhịp chậm, vẽ tôn trọng; đường dây xấu chỉ là bóng đen.
- Huashu: hướng dẫn gốc chủ yếu bằng tiếng Trung; phông gốc lệch dấu tiếng Việt và tách chữ có dấu khi xuống dòng (bản cài qua `studio.py huashu install` đã vá cả hai bằng Fira Sans). Kiểu `y4_storytime` cần bộ khung nhân vật riêng. Render cảnh mất vài giây đến vài chục giây mỗi đoạn.
- Lỗi đã gặp: Flow đầu tiên vẽ đen trắng (phải ghi rõ "full colour"); tên file trong zip Flow có ký tự lạ (giải nén bằng Python `zipfile`); `still.mjs` cần đường dẫn tuyệt đối.

> Mặc định của vox-total. Đoạn Huashu: Huashu Art Motion của 花叔 (github.com/alchaincyf/huashu-art-motion, MIT), không chép vào plugin, cài riêng bằng `studio.py huashu install`. Cần thư viện Lemo-Opuscar (`setup` tự tải về `~/lemo-opuscar` qua skill lemo-opuscar). Nền nối dùng `styles/giay-cat-dan`.
