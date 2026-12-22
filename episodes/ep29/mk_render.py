import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CL = json.load(open('clips.json')); OV = json.load(open('overlays.json'))
R = json.load(open(f'{HERE}/render.json'))
def blk_start(b): return next(c['final_start'] for c in CL if c['block'] == b)
def clip_at(m):
    for c in CL:
        if 'm0' in c and not c['block'].startswith('COLD') and c['m0'] - 0.01 <= m <= c['m1'] + 0.01:
            return c
    raise SystemExit(f"unmapped {m}")
def to_final(m):
    c = clip_at(m)
    return c['final_start'] + (m - c['m0'])
TRANS = ['COLD_2', 'COLD_3', 'COLD_4', 'COLD_6', 'INTRO', 'BITE1', 'W1', 'X', 'PERP', 'OPUS', 'Q1', 'Y1', 'OUTRO', 'BITE2', 'CARD_END']
CARDS = json.load(open(f'{HERE}/card_times.json'))
LIKES = [('BITE1', None), (None, CARDS.pop('likesub_mid')), ('BITE2', None)]
def clash(s, e, what):
    for o in OV:
        if o['start'] < e and o['end'] > s:
            raise SystemExit(f"{what} collides with {o}")
sfx, anim = [], []
for b in TRANS:
    cut = blk_start(b)
    lead = -0.15 if b.startswith('COLD') else -0.3
    sfx.append({'file': 'sfx_whoosh.wav', 'block': b, 'offset': lead})
    anim.append({'file': 'wipe.mov', 'start': round(cut - 0.18, 3), 'end': round(cut + 0.22, 3), 'x': 0, 'y': 0})
sfx.append({'file': 'sfx_sting.wav', 'block': 'CARD_END', 'offset': 0.0})
for b, m in LIKES:
    s = blk_start(b) + 0.3 if m is None else to_final(m)
    if m is not None:
        if abs(to_final(m + 6) - s - 6) > 0.02:
            raise SystemExit(f"likesub {m}: window crosses a splice")
        b = clip_at(m)['block']
    clash(s, s + 6, f"likesub {b}")
    sfx.append({'file': 'sfx_likesub.wav', 'block': b, 'offset': round(s - blk_start(b), 3)})
    anim.append({'file': 'likesub.mov', 'start': round(s, 3), 'end': round(s + 6, 3), 'x': 0, 'y': 0})
    print(f"likesub {b} final={s:.1f} ({int(s//60)}:{s%60:04.1f})")
for name, (m, d) in CARDS.items():
    s = to_final(m)
    if abs(to_final(m + d) - s - d) > 0.02:
        raise SystemExit(f"card {name}: window crosses a splice")
    clash(s, s + d, f"card {name}")
    for a in anim:
        if a['file'] == 'likesub.mov' and a['start'] < s + d and a['end'] > s:
            raise SystemExit(f"card {name} collides with likesub")
    f = f"cards/{name}_{d:g}.mov"
    if not os.path.exists(f):
        subprocess.run([sys.executable, f'{HERE}/cards.py', name, str(d)], check=True)
    anim.append({'file': f, 'start': round(s, 3), 'end': round(s + d, 3), 'x': 0, 'y': 0, 'hide_logo': True})
    print(f"card {name} final={int(s//60)}:{s%60:04.1f}")
for p in json.load(open('pip.json')):
    if p['mode'] == 'full':
        anim.append({'file': 'blank.mov', 'start': p['start'] - 0.1, 'end': p['end'] + 0.1, 'x': 0, 'y': 0, 'hide_logo': True})
anim.sort(key=lambda a: a['start'])
R['sfx'] = sfx; R['anim'] = anim
json.dump(R, open(f'{HERE}/render.json', 'w'), indent=1)
total = CL[-1]['final_start'] + CL[-1]['dur']
print("total", round(total, 1), f"({int(total//60)}:{total%60:04.1f})", "whoosh", sum(s['file'] == 'sfx_whoosh.wav' for s in sfx),
      "wipes", sum(a['file'] == 'wipe.mov' for a in anim), "likesub", sum(s['file'] == 'sfx_likesub.wav' for s in sfx),
      sum(a['file'] == 'likesub.mov' for a in anim))
