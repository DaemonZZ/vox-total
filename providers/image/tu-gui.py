"""Người dùng tự tạo ảnh: agent soạn prompt vào tài liệu, người dùng tạo và thả file vào thư mục."""


def generate(request, cfg):
    return {'manual': True, 'message': 'Provider tu-gui: ghi prompt vào một tài liệu cho người dùng, nhờ họ tạo %d ảnh (%s) và thả file vào %s, rồi báo xong. (Nếu ảnh dùng Flow và auto mode bật thì đừng dùng tu-gui: đổi sang provider flow.)' % (request['count'], request['size'], request['out_dir'])}
