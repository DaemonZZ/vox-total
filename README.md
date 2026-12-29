# vox-total

Plugin Claude Code làm video YouTube trọn gói cho một kênh: kịch bản (từ ý tưởng hoặc video nguồn) → dựng → thumbnail → SEO → xuất.
Phong cách dựng mặc định: **Lemo hỗn hợp** (nền giấy cắt dán + các đoạn Lemo).

## Cài
```
/plugin marketplace add DaemonZZ/vox-total
/plugin install vox-total@vox-total
/vox-total:setup
```

## Lệnh
| Lệnh | Việc |
|---|---|
| `/vox-total:setup` | Tên kênh, host, logo, nơi lưu (Drive/local), API voice/ảnh/animation, nhạc |
| `/vox-total:new-video 001` | Tạo video mới, chọn lối vào: ý tưởng hoặc video nguồn |
| `/vox-total:clone-nhanh 004 <video gốc>` | Clone nhanh: bắt buộc có video gốc (link hoặc file), bỏ bước từ khóa/cụm, thư mục giao hàng tên `004 - Clone` cùng chỗ các video khác (kênh chuyên clone thì không đánh dấu). Kiểu làm mặc định của kênh (`studio.py kieu day-du|clone-nhanh`): auto bật thì không hỏi lại |
| `/vox-total:lam-short 005` | Làm Short (video dọc 1080×1920, ≤ 59 giây) cho video chính đã xong: video độc lập với kịch bản mới (không trích video chính), chạy đủ kịch bản, dựng, thumbnail dọc, SEO, giao vào `N.3 - Short <kênh>/005-S1`, ghi vào thư viện Short riêng (có cột video chính và ghi chú). Muốn cắt đoạn từ video chính: thêm `cat 0:45-1:20` |
| `/vox-total:continue 001` | Xem đang ở bước nào và làm tiếp |
| `/vox-total:kenh` | Xem kênh, chọn kênh cho session này, thêm kênh mới (mỗi session gắn một kênh riêng) |
| `/vox-total:phong-cach` | Chọn phong cách dựng: Vox cơ bản (giấy cắt dán), Lemo hỗn hợp; `them <mã>` thêm phong cách dựng mới (lưu ở `~/.vox-total/styles/`), `xoa <mã>` |
| `/vox-total:kich-ban 001` | Giai đoạn 1: kịch bản (bắt buộc trước các giai đoạn sau) |
| `/vox-total:dung-video 001` | Giai đoạn 2: dựng video (cần kịch bản đã chốt) |
| `/vox-total:lam-thumbnail 001` | Giai đoạn 3: thumbnail (cần kịch bản đã chốt); thêm `anh-that` hoặc `anh-ve` để chọn ảnh thật hay ảnh vẽ |
| `/vox-total:lam-seo 001` | Giai đoạn 4: SEO, chương, tags (cần kịch bản đã chốt) |
| `/vox-total:giao-hang 001` | Giai đoạn 5: giao hàng, thư viện, dọn dẹp (cần kịch bản đã chốt) |

## Nhịp giữ chân (tùy chọn, mặc định tắt)
`studio.py retention-check on` bật cho kênh đang chọn: dàn ý phải có bảng nhịp và nhãn, `check_retention.py` đo vị trí đáp án, mở đầu, con số mới, ví von, lời mời đăng ký; cổng dàn ý, đánh giá và chốt kịch bản bị chặn khi còn lỗi. Ngưỡng và mẫu câu nằm ở `style.json` → `retention`. Sau khi đăng: `studio.py --channel "<kênh>" retention 001 --avg-view-pct 30 --avg-view-sec 298 [--drops 123,310] --notes "…"`; ba mục gần nhất được nhắc khi viết kịch bản mới. Kiểm thử: `python3 -m unittest discover tests`.

## Đoạn Huashu trong Lemo hỗn hợp
`studio.py huashu install` cài Huashu Art Motion (MIT, github.com/alchaincyf/huashu-art-motion) ở bản đã ghim vào `~/.vox-total/vendor/` và vá phông, xuống dòng tiếng Việt. Khi dựng: `studio.py huashu render <số> --spec huashu/spec/<cảnh>.json [--alpha]`, rồi `studio.py huashu ghep <số>` phủ các đoạn lên video Lemo theo `huashu/ghep.tsv`. Cách chọn kiểu dựng: `styles/lemo-hon-hop/STYLE.md`.

Phong cách `ban-do-mau-nuoc` (Bản đồ màu nước vẽ tay): bản đồ phẳng vẽ bằng canvas trên giấy màu nước, bờ biển Natural Earth 1:10m, Hoàng Sa và Trường Sa tự vẽ, khổ ngang và dọc. Bộ vẽ ở `styles/ban-do-mau-nuoc/engine/`, cách dùng trong `styles/ban-do-mau-nuoc/STYLE.md`; đoạn bản đồ ghép vào video Lemo bằng `studio.py huashu ghep`.

## Dấu hiệu văn máy
Ở bước chấm và sửa kịch bản, `check_ai_signs.py` đếm khuôn câu lặp quá dày, nhịp câu đều và khuôn đã dùng ở 3 video gần nhất; người chấm đọc thêm theo `skills/script/references/ai-signs.md`. Chỉ nhắc xem lại, không chặn cổng, không chấm phần trăm. Theo công tắc `style-check`; kênh chỉnh ở `style.json` → `ai_signs`.

## Dữ liệu người dùng (không nằm trong repo)
- Hồ sơ kênh: `~/.vox-total/config.json`; khóa API: `~/.vox-total/secrets.env` (quyền 600).
- Video đang làm nằm ở `work_dir` (local); thành phẩm nằm ở `storage_dir` (Drive hoặc local) do người dùng chọn lúc setup. Repo chỉ chứa mã, quy trình, phong cách, mẫu.

## Cấu trúc
`commands/` lệnh · `skills/` 5 skill (script, produce, thumbnail, seo, publish) · `providers/` voice/ảnh/animation · `styles/` phong cách · `library-template/` mẫu cột Sheet thư viện (chung mọi kênh, có cột Ưu tiên Cao/Vừa và cột Loại Gốc/Clone) · `template/` engine dựng · `bin/studio.py` cấu hình · `hooks/`.

Trạng thái: v0.1 khung; nội dung quy trình chuyển dần từ vox-video.

## Plugin cần kèm (từ 0.14.0)
Bước thumbnail và SEO dùng plugin `youtube-thumbnail` (2.0.0 trở lên):
```
claude plugin marketplace add DaemonZZ/youtube-thumbnail-plugin
claude plugin install youtube-thumbnail@thumbskill
```
