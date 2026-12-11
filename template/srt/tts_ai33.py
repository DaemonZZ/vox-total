"""Tạo voice bằng ai33.pro (giọng clone) từ kịch bản → data/voice.mp3 + data/orig.srt + data/asr.json.
Khóa và giọng đọc ở ~/.vox-total/secrets.env (AI33_API_KEY, AI33_VOICE_ID); không ghi khóa vào mã hay chat.

Dùng (ở thư mục video):
  PY srt/tts_ai33.py data/script.txt [--speed 1.0] [--voice clone_xxx]
Sau đó: PY srt/fix_by_script.py (sửa chữ SRT theo kịch bản) → PY srt/words_from_asr.py (mốc từng từ).
asr.json ở đây lấy từ bản ghi từng từ của ai33 (không cần model nhận dạng giọng).
API: POST https://api.ai33.pro/v3/text-to-speech (form-data) → task_id; GET /v3/task/<id> tới khi status=done.
"""
import argparse, json, os, pathlib, sys, time, urllib.request, urllib.parse, uuid

BASE = 'https://api.ai33.pro'
UA = 'vox-total-tts/0.1 (python-urllib)'
SECRETS = pathlib.Path.home() / '.vox-total' / 'secrets.env'


def env():
    if SECRETS.exists():
        for line in SECRETS.read_text().splitlines():
            if '=' in line and not line.startswith('#'):
                k, v = line.split('=', 1); os.environ.setdefault(k.strip(), v.strip())
    if not os.environ.get('AI33_API_KEY'):
        sys.exit('Thiếu AI33_API_KEY (ghi vào ~/.vox-total/secrets.env, quyền 600).')


def req(method, path, fields=None):
    headers = {'xi-api-key': os.environ['AI33_API_KEY'], 'User-Agent': UA}
    data = None
    if fields is not None:
        b = uuid.uuid4().hex; parts = []
        for k, v in fields.items():
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n')
        data = (''.join(parts) + f'--{b}--\r\n').encode('utf-8')
        headers['Content-Type'] = f'multipart/form-data; boundary={b}'
    r = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    with urllib.request.urlopen(r, timeout=120) as f:
        return json.loads(f.read().decode('utf-8'))


def fetch(url, dest):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=600) as f, open(dest, 'wb') as o:
        o.write(f.read())


def ts(s):
    h, m, r = s.split(':'); sec, ms = r.split(','); return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def to_asr(srt_path, words_json, out):
    """Ghép mốc từng từ của ai33 vào từng cue SRT theo định dạng asr.json mà words_from_asr.py đọc."""
    j = json.load(open(words_json, encoding='utf-8'))
    words = [w for blk in (j if isinstance(j, list) else [j]) for w in blk.get('words', []) if w.get('type') == 'word']
    cues = []
    for b in open(srt_path, encoding='utf-8').read().strip().split('\n\n'):
        L = b.split('\n'); a, e = L[1].split(' --> ')
        cues.append(dict(i=int(L[0]), s=ts(a), e=ts(e), text=' '.join(L[2:])))
    for c in cues:
        tok = [(' ' + w['text'].strip().upper(), round(w['start'], 3)) for w in words if c['s'] - 0.05 <= w['start'] < c['e'] + 0.02]
        c['asr'] = ''.join(t for t, _ in tok).strip(); c['tok'] = tok
    json.dump(cues, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return len(cues), len(words)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('text_file'); ap.add_argument('--speed', type=float, default=1.0)
    ap.add_argument('--voice'); ap.add_argument('--out', default='data')
    a = ap.parse_args(); env()
    voice = a.voice or os.environ.get('AI33_VOICE_ID') or sys.exit('Thiếu --voice hoặc AI33_VOICE_ID')
    text = open(a.text_file, encoding='utf-8').read().strip()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    r = req('POST', '/v3/text-to-speech', dict(text=text, voice_id=voice, speed=a.speed, with_transcript='true'))
    if not r.get('success'): sys.exit(f'Lỗi tạo task: {r}')
    tid = r['task_id']; print('task', tid, '·', len(text), 'ký tự', flush=True)
    (out / 'tts_task.json').write_text(json.dumps(dict(task_id=tid, voice=voice, speed=a.speed), ensure_ascii=False))
    t0 = time.time()
    while True:
        d = req('GET', f'/v3/task/{tid}')['data']; st = d.get('status')
        m = d.get('metadata', {})
        if st == 'done' and (m.get('transcript_status') in (None, 'completed')): break
        if st in ('failed', 'error') or m.get('transcript_status') == 'failed': sys.exit(f'Task lỗi: {json.dumps(d, ensure_ascii=False)[:800]}')
        if time.time() - t0 > 3600: sys.exit('Quá 60 phút chưa xong, chạy lại để kiểm tra task ' + tid)
        print('  …', st, int(time.time() - t0), 's', flush=True); time.sleep(10)
    fetch(m['audio_url'], out / 'voice.mp3'); fetch(m['srt_url'], out / 'orig.srt'); fetch(m['json_url'], out / 'tts_words.json')
    n, nw = to_asr(out / 'orig.srt', out / 'tts_words.json', out / 'asr.json')
    print(f'xong · credit {d.get("credit_cost")} (+transcript {m.get("transcript_credit_cost")}) · {n} cue · {nw} từ')
    print('→', out / 'voice.mp3', out / 'orig.srt', out / 'asr.json')


if __name__ == '__main__':
    main()
