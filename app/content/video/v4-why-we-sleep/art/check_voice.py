# Speech-to-text check of every line (faster-whisper base.en): what a listener would hear.
import subprocess, numpy as np, sys
from faster_whisper import WhisperModel
m = WhisperModel('base.en', device='cpu', compute_type='int8')
for k in sys.argv[1:]:
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', k + '.wav', '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout, np.float32)
    seg, _ = m.transcribe(a, beam_size=5); print(k, ':', ' '.join(s.text.strip() for s in seg))
