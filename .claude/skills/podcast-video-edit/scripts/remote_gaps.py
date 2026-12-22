import json, sys, wave
import numpy as np
W = sys.argv[1]
OFF = json.load(open(f"{W}/offsets.json"))
E = {}
for nm in OFF:
    w = wave.open(f"{W}/audio/{nm}_16k.wav", 'rb')
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    n = len(x) // 160
    e = np.sqrt(np.mean(x[:n * 160].reshape(n, 160) ** 2, axis=1))
    thr = max(np.percentile(e, 10) * 6, 0.004)
    E[nm] = np.convolve((e > thr).astype(np.float32), np.ones(7), 'same') > 0
def act(nm, t):
    i = int((t - OFF[nm]) * 100)
    return 0 <= i < len(E[nm]) and E[nm][i]
for win in sys.argv[2:]:
    a, b = map(float, win.split('-'))
    out = []
    for nm in OFF:
        s = None; sp = []
        t = a
        while t < b:
            on = act(nm, t)
            if on and s is None: s = t
            if not on and s is not None:
                sp.append((s, t)); s = None
            t += 0.01
        if s is not None: sp.append((s, b))
        m = []
        for p in sp:
            if m and p[0] - m[-1][1] < 0.15: m[-1] = (m[-1][0], p[1])
            else: m.append(p)
        out.append(nm[0].upper() + ": " + " ".join(f"{p[0]:.2f}-{p[1]:.2f}" for p in m if p[1] - p[0] > 0.08))
    g = []; s = None; t = a
    while t < b:
        on = any(act(nm, t) for nm in OFF)
        if not on and s is None: s = t
        if on and s is not None:
            if t - s >= 0.14: g.append((s, t))
            s = None
        t += 0.01
    if s is not None and b - s >= 0.14: g.append((s, b))
    print(f"[{win}]"); print("\n".join(out)); print("GAPS: " + " ".join(f"{p[0]:.2f}-{p[1]:.2f}" for p in g)); print()
