import wave, subprocess, sys
from piper import PiperVoice
v=PiperVoice.load('en_GB-alba-medium.onnx')
L={'q1':"How did the first instructions for life begin?",
'q2':"How does a cell decide, moment by moment, which genes to use?",
'q3':"What does most of our DNA do?",
'q4':"Why do some plants, such as onions, have far more DNA than people?",
'q5':"How exactly does a body follow DNA to grow the right shape, such as a leaf in threes, or a hand with five fingers?"}
for k,t in L.items():
    with wave.open(k+'.wav','wb') as w: v.synthesize_wav(t,w)
