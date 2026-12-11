"""Voice provider ai33.pro. Khóa AI33_API_KEY trong ~/.vox-total/secrets.env (studio.py set-key AI33_API_KEY)."""
import pathlib, subprocess, sys
ENGINE = pathlib.Path(__file__).resolve().parents[2] / 'template' / 'srt' / 'tts_ai33.py'


def generate(request, cfg):
    """request: {text_file, out_dir, speed?, voice?}. Ghi voice.mp3, orig.srt, asr.json vào out_dir."""
    cmd = [sys.executable, str(ENGINE), request['text_file'], '--out', request['out_dir'],
           '--speed', str(request.get('speed') or cfg.get('voice_speed', 1.0))]
    v = request.get('voice') or cfg.get('voice_id')
    if v: cmd += ['--voice', v]
    subprocess.run(cmd, check=True)
    d = pathlib.Path(request['out_dir'])
    return {'files': [str(d / 'voice.mp3'), str(d / 'orig.srt'), str(d / 'asr.json')]}
