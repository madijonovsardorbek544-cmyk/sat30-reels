# Adds bass hits (and, unless --nobeat, a quiet 124 BPM beat) under the voice (ducked by sidechain) plus bass hits. usage: mixbeat.py in.mp4 out.mp4 hit1,hit2,...
import sys, subprocess, json, numpy as np, wave
src, out, hits = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(",") if x]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
sr = 44100; n = int(dur * sr); y = np.zeros(n); beat = 60 / 124
def add(t, sig):
    i = int(t * sr); j = min(n, i + len(sig))
    if i < n: y[i:j] += sig[:j - i]
tt = np.arange(int(0.25 * sr)) / sr
kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 12)
rng = np.random.default_rng(1); hat = rng.standard_normal(int(0.05 * sr)) * np.exp(-np.arange(int(0.05 * sr)) / sr * 90)
snare = rng.standard_normal(int(0.18 * sr)) * np.exp(-np.arange(int(0.18 * sr)) / sr * 25) * 0.6
k = 0
while k * beat < dur and '--nobeat' not in sys.argv:
    t = k * beat; add(t, kick * 0.9)
    if k % 2 == 1: add(t, snare)
    add(t + beat / 2, hat * 0.35); k += 1
tb = np.arange(int(0.9 * sr)) / sr; boom = np.sin(2 * np.pi * 45 * tb) * np.exp(-tb * 4) * 1.6
for h in hits: add(h, boom)
y = y / max(1e-6, np.abs(y).max()) * 0.9
with wave.open("/tmp/beat.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype(np.int16).tobytes())
fc = ("[1:a]volume=1.4[b];[0:a]asplit[v][sc];[b][sc]sidechaincompress=threshold=0.06:ratio=4:attack=20:release=300[bd];"
      "[v][bd]amix=inputs=2:normalize=0,loudnorm=I=-13:TP=-1:LRA=9[a]")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-i", "/tmp/beat.wav", "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", out], check=True)
print("ok", out)
