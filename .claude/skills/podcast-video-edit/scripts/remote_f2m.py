"""usage: remote_f2m.py <workdir> <m:ss | seconds> ...   final-cut time -> block + master time (from clips.json)"""
import json, sys
CL = json.load(open(f"{sys.argv[1]}/clips.json"))
for a in sys.argv[2:]:
    p = a.split(':')
    f = float(p[0]) * 60 + float(p[1]) if len(p) == 2 else float(a)
    for c in CL:
        if c['final_start'] <= f < c['final_start'] + c['dur']:
            print(a, c['block'], round(c['m0'] + f - c['final_start'], 2) if 'm0' in c else None)
