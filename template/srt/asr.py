"""Nhận dạng giọng từng cue → data/asr.json (token + thời gian). Chạy trong data/:
  ffmpeg -i voice.mp3 -ac 1 -ar 16000 voice16k.wav && PY ../srt/asr.py
Model: ~/.vox-total/models/sherpa-onnx-zipformer-vi-int8-2025-04-20 (60MB, k2-fsa/sherpa-onnx releases), đổi bằng ASR_MODEL."""
import sherpa_onnx, soundfile as sf, re, json, sys
import os
M=os.environ.get('ASR_MODEL',os.path.expanduser('~/.vox-total/models/sherpa-onnx-zipformer-vi-int8-2025-04-20/'))
if not M.endswith('/'): M+='/'
rec=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M+'encoder-epoch-12-avg-8.int8.onnx',decoder=M+'decoder-epoch-12-avg-8.onnx',joiner=M+'joiner-epoch-12-avg-8.int8.onnx',tokens=M+'tokens.txt',num_threads=2,decoding_method='greedy_search')
audio,sr=sf.read('voice16k.wav',dtype='float32')
def ts(s):h,m,r=s.split(':');sec,ms=r.split(',');return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
cues=[]
for b in open('orig.srt',encoding='utf-8').read().strip().split('\n\n'):
    L=b.split('\n');a,e=L[1].split(' --> ');cues.append(dict(i=int(L[0]),s=ts(a),e=ts(e),text=' '.join(L[2:])))
out=[]
for c in cues:
    s0=max(0,c['s']-0.08);e0=c['e']+0.08
    st=rec.create_stream();st.accept_waveform(sr,audio[int(s0*sr):int(e0*sr)]);rec.decode_stream(st)
    r=st.result
    c['asr']=r.text;c['tok']=[(t,round(s0+x,3)) for t,x in zip(r.tokens,r.timestamps)]
    out.append(c)
json.dump(out,open('asr.json','w'),ensure_ascii=False,indent=0)
print(len(out))
