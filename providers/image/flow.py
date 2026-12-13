"""Flow (Google) qua Chrome của người dùng. Auto mode bật: agent tự tạo, không hỏi. Tắt: gửi prompt cho người dùng tạo."""


def generate(request, cfg):
    n, out = request['count'], request['out_dir']
    if request.get('auto'):
        return {'manual': False, 'via': 'chrome', 'auto': True,
                'message': 'Provider flow, auto mode BẬT: KHÔNG hỏi người dùng. Tự tạo %d ảnh trên Flow bằng Chrome đã kết nối (một prompt lớn, tối đa 20 ảnh/đợt, nền #D9D9D9, ảnh màu, không chữ), tải về %s. Chỉ dừng khi Chrome không kết nối, Flow đòi đăng nhập/CAPTCHA, hết hạn mức: lúc đó mới đưa prompt vào Doc cho người dùng.' % (n, out)}
    return {'manual': True, 'auto': False,
            'message': 'Provider flow, auto mode TẮT: không tự tạo. Ghi prompt (mỗi prompt lớn tối đa 20 ảnh) vào một Google Doc rồi gửi cho người dùng tạo %d ảnh trên Flow, nhờ thả file vào %s và báo xong.' % (n, out)}
