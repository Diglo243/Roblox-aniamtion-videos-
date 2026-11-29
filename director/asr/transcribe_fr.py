"""French ASR with token timestamps (sherpa-onnx streaming zipformer, runs offline on CPU).
usage: python3 director/asr/transcribe_fr.py <model_dir> <audio> <out.json>
-> {"text": ..., "tokens": [...], "timestamps": [...]} (seconds)"""
import json, subprocess, sys
import numpy as np
import sherpa_onnx

md, audio, out = sys.argv[1:4]
m = lambda n: f"{md}/{n}-epoch-29-avg-9-with-averaged-model.onnx"
rec = sherpa_onnx.OnlineRecognizer.from_transducer(tokens=f"{md}/tokens.txt", encoder=m("encoder"), decoder=m("decoder"), joiner=m("joiner"),
                                                   num_threads=4, sample_rate=16000, feature_dim=80, decoding_method="greedy_search")
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
s = rec.create_stream()
for i in range(0, len(x), 3200):
    s.accept_waveform(16000, x[i:i + 3200])
    while rec.is_ready(s): rec.decode_stream(s)
s.accept_waveform(16000, np.zeros(16000 * 2, np.float32)); s.input_finished()
while rec.is_ready(s): rec.decode_stream(s)
j = json.loads(rec.get_result_as_json_string(s))
json.dump(j, open(out, "w"), ensure_ascii=False)
print(j.get("text", "")[:3000])
