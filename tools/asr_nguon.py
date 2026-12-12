"""Chép lời video gốc thành chữ (tiếng Việt) bằng sherpa-onnx. Dùng: asr_nguon.py goc.wav out.txt  (wav 16k mono)
Cắt theo chỗ lặng (<=25 s mỗi đoạn), ghi mỗi dòng "mm:ss<TAB>chữ". Model: ~/.vox-total/models/sherpa-onnx-zipformer-vi-int8-2025-04-20 (đổi bằng ASR_MODEL)."""
import sys, os, re, subprocess
import sherpa_onnx, soundfile as sf
wav, out = sys.argv[1], sys.argv[2]
name = 'sherpa-onnx-zipformer-vi-int8-2025-04-20/'
M = os.environ.get('ASR_MODEL') or next((os.path.expanduser(b + name) for b in ('~/.vox-total/models/', '~/.vox-video/models/') if os.path.exists(os.path.expanduser(b + name + 'tokens.txt'))), os.path.expanduser('~/.vox-total/models/' + name))
if not M.endswith('/'): M += '/'
if not os.path.exists(M + 'tokens.txt'): sys.exit('thiếu model ASR: ' + M + ' (tải sherpa-onnx-zipformer-vi-int8-2025-04-20 từ k2-fsa/sherpa-onnx releases)')
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M+'encoder-epoch-12-avg-8.int8.onnx', decoder=M+'decoder-epoch-12-avg-8.onnx',
    joiner=M+'joiner-epoch-12-avg-8.int8.onnx', tokens=M+'tokens.txt', num_threads=2, decoding_method='greedy_search')
a, sr = sf.read(wav, dtype='float32'); dur = len(a) / sr
log = subprocess.run(['ffmpeg', '-i', wav, '-af', 'silencedetect=noise=-35dB:d=0.35', '-f', 'null', '-'], capture_output=True, text=True).stderr
cuts = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
segs, s0 = [], 0.0
for t in cuts + [dur]:
    while t - s0 > 25: segs.append((s0, s0 + 20)); s0 += 20
    if t - s0 >= 8 or t == dur: segs.append((s0, t)); s0 = t
lines = []
for x, y in segs:
    if y - x < 0.5: continue
    st = rec.create_stream(); st.accept_waveform(sr, a[int(x*sr):int(y*sr)]); rec.decode_stream(st)
    if st.result.text.strip(): lines.append('%02d:%02d\t%s' % (int(x)//60, int(x)%60, st.result.text.strip()))
open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n'); print(len(lines), 'dòng ->', out)
