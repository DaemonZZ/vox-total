# vox-total

Plugin Claude Code làm video YouTube trọn gói cho một kênh: kịch bản (từ ý tưởng hoặc video nguồn) → dựng → thumbnail → SEO → xuất.
Phong cách dựng mặc định: **Lemo hỗn hợp** (nền giấy cắt dán + các đoạn Lemo).

## Cài
```
/plugin marketplace add <github-user>/vox-total
/plugin install vox-total@vox-total
/vox-total:setup
```

## Lệnh
| Lệnh | Việc |
|---|---|
| `/vox-total:setup` | Tên kênh, host, logo, nơi lưu (Drive/local), API voice/ảnh/animation, nhạc |
| `/vox-total:new-video 001` | Tạo video mới, chọn lối vào: ý tưởng hoặc video nguồn |
| `/vox-total:continue 001` | Xem đang ở bước nào và làm tiếp |

## Dữ liệu người dùng (không nằm trong repo)
- Hồ sơ kênh: `~/.vox-total/config.json`; khóa API: `~/.vox-total/secrets.env` (quyền 600).
- Video đang làm nằm ở `work_dir` (local); thành phẩm nằm ở `storage_dir` (Drive hoặc local) do người dùng chọn lúc setup. Repo chỉ chứa mã, quy trình, phong cách, mẫu.

## Cấu trúc
`commands/` lệnh · `skills/` 5 skill (script, produce, thumbnail, seo, publish) · `providers/` voice/ảnh/animation · `styles/` phong cách · `template/` engine dựng · `bin/studio.py` cấu hình · `hooks/`.

Trạng thái: v0.1 khung; nội dung quy trình chuyển dần từ vox-video.
