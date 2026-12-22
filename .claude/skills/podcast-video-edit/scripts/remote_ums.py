import json, sys, wave, subprocess, os, re
import numpy as np
W = sys.argv[1]
OFF = json.load(open(f"{W}/offsets.json"))
X, E, ON, LO = {}, {}, {}, {}
for nm in OFF:
    w = wave.open(f"{W}/audio/{nm}_16k.wav", 'rb')
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    X[nm] = x
    n = len(x) // 160
    e = np.sqrt(np.mean(x[:n * 160].reshape(n, 160) ** 2, axis=1))
    thr = max(np.percentile(e, 10) * 6, 0.004)
    E[nm] = e
    ON[nm] = e > thr
    LO[nm] = e > thr * 0.5
def idx(nm, t): return int(round((t - OFF[nm]) * 100))
def quiet(nm, a, b):
    i, j = max(0, idx(nm, a)), min(len(E[nm]), idx(nm, b))
    return not LO[nm][i:j].any()
cands = []
for nm in OFF:
    on = ON[nm]
    runs = []; s = None
    for i, v in enumerate(on):
        if v and s is None: s = i
        if not v and s is not None:
            runs.append([s, i]); s = None
    m = []
    for r in runs:
        if m and r[0] - m[-1][1] < 6: m[-1][1] = r[1]
        else: m.append(r)
    for k in range(1, len(m) - 1):
        s, e = m[k]
        d = (e - s) / 100
        pre = (s - m[k - 1][1]) / 100; post = (m[k + 1][0] - e) / 100
        if not (0.12 <= d <= 0.75 and pre >= 0.22 and post >= 0.22): continue
        t0 = s / 100 + OFF[nm]; t1 = e / 100 + OFF[nm]
        a = t0 - min(pre, 1.5) + min(0.15, pre / 2); b = t1 + min(post, 1.5) - min(0.15, post / 2)
        if b - a < 0.45: continue
        if not all(quiet(o, a - 0.15, b + 0.15) for o in OFF if o != nm): continue
        if not (quiet(nm, a - 0.08, t0 - 0.06) and quiet(nm, t1 + 0.06, b + 0.08)): continue
        cands.append((nm, t0, t1, a, b))
print(len(cands), "candidates", file=sys.stderr)
os.makedirs(f"{W}/seam/um", exist_ok=True)
FILL = re.compile(r"^(um+|uh+|uhm+|er+|ah+|hm+|mm+|and um+|and uh+|but um+|so um+|so uh+|like um+|um uh|uh um)$")
out = []
for n, (nm, t0, t1, a, b) in enumerate(sorted(cands, key=lambda c: c[1])):
    i, j = idx(nm, t0 - 0.08) * 160, idx(nm, t1 + 0.08) * 160
    seg = np.concatenate([np.zeros(8000, np.float32), X[nm][i:j], np.zeros(16000, np.float32)])
    p = f"{W}/seam/um/{n}.wav"
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000)
    w.writeframes((seg * 32767).astype(np.int16).tobytes()); w.close()
    r = subprocess.run(["whisper-cli", "-m", os.path.expanduser("~/.cache/whisper/ggml-small.en.bin"), "-f", p, "-mc", "0", "-np", "-nt",
                        "--prompt", "Um, uh, so, like, yeah."], capture_output=True, text=True)
    txt = re.sub(r"[^a-z ]", "", r.stdout.strip().lower()).strip()
    ok = bool(FILL.match(txt))
    out.append(dict(track=nm, t0=round(t0, 2), t1=round(t1, 2), a=round(a, 2), b=round(b, 2), text=txt, ok=ok))
json.dump(out, open(f"{W}/ums.json", "w"), indent=0)
from collections import Counter
print(Counter((o['track'], o['ok']) for o in out))
print(Counter(o['text'] for o in out).most_common(40))
print("removable s:", sum(o['b'] - o['a'] for o in out if o['ok']))
