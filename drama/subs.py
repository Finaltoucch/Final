"""Transcribe a video and write a small-caption ASS subtitle file (short chunks, like TikTok/Reels)."""
import sys, subprocess
import numpy as np
from faster_whisper import WhisperModel

video, out = sys.argv[1], sys.argv[2]
MAX_WORDS, MAX_CHARS = 5, 26

model = WhisperModel("small.en", device="cpu", compute_type="int8")
raw = subprocess.run(["ffmpeg","-loglevel","error","-i",video,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout
audio = np.frombuffer(raw, np.float32)
segs, _ = model.transcribe(audio, word_timestamps=True, vad_filter=False, condition_on_previous_text=False)

chunks = []
for s in segs:
    cur = []
    for w in s.words:
        cur.append(w)
        text = "".join(x.word for x in cur).strip()
        if len(cur) >= MAX_WORDS or len(text) >= MAX_CHARS or w.word.strip()[-1:] in ".?!,":
            chunks.append((cur[0].start, cur[-1].end, text))
            cur = []
    if cur:
        chunks.append((cur[0].start, cur[-1].end, "".join(x.word for x in cur).strip()))

# merge tiny leftover chunks ("it.", "Diane.") into the previous line when it stays short
merged = []
for a, b, t in chunks:
    if merged and len(t.split()) <= 2 and len(merged[-1][2]) + len(t) < 34 and a - merged[-1][1] < 0.8:
        pa, pb, pt = merged[-1]
        merged[-1] = (pa, b, pt + " " + t)
    else:
        merged.append((a, b, t))
chunks = merged
FIX = {"Cole.": "Coal.", "Cole,": "Coal,"}
chunks = [(a, b, " ".join(FIX.get(w, w) for w in t.split())) for a, b, t in chunks]

def ts(t):
    h, m = int(t // 3600), int(t % 3600 // 60)
    return f"{h}:{m:02d}:{t % 60:05.2f}"

head = """[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,1.5,1,2,60,60,370,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open(out, "w") as f:
    f.write(head)
    for i, (a, b, t) in enumerate(chunks):
        # hold each line until the next starts (max 0.6s gap) so text doesn't flicker
        nxt = chunks[i + 1][0] if i + 1 < len(chunks) else b + 0.4
        b = max(b, min(nxt, b + 0.6))
        if t:
            f.write(f"Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{t}\n")
print(out, len(chunks), "lines")
