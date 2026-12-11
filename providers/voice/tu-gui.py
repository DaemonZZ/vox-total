"""Người dùng tự gửi voice MP3 + SRT."""


def generate(request, cfg):
    return {'manual': True, 'message': 'Nhờ người dùng gửi voice MP3 và SRT, chép vào %s/voice.mp3 và %s/orig.srt. Mốc từng từ: chạy asr.py rồi words_from_asr.py.' % (request['out_dir'], request['out_dir'])}
