# Nhà cung cấp

Mỗi loại (voice, image, animation) có một giao diện chung; mỗi nhà cung cấp là một file Python:

    def generate(request: dict, cfg: dict) -> dict   # trả {"files": [...], "cost": ...}

`studio.py` đọc `kenh.json` để chọn file. Thêm nhà cung cấp = thêm một file, không sửa quy trình.
Nhà cung cấp `tu-gui`: dừng và nhờ người dùng gửi file.
