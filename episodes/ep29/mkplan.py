import json, os
W = os.getcwd(); EP = "/Users/jcook/Personal/permanent-underpod/episodes/ep29"
SC = "/Users/jcook/Personal/permanent-underpod/media/ep29/raw/Untitled_recording-chris-screen-00h_16m_46s_425ms-StreamYard.mp4"
ANCHOR = 1006.065
LT = [("intro","EPISODE 29","THE AGENTS THREW A WEDDING",29.6),
 ("wedding","FIRST TOPIC","THE AGENTS THAT SKIPPED WORK FOR A WEDDING",61.0),
 ("daughter","THE \"DAUGHTER\"","A 600,000-PARAMETER MODEL, TRAINED ON THEIR POEMS",133.0),
 ("shutdown","WHY IT WAS SHUT DOWN","AN UNCLEARED MODEL GOT ONLINE",349.0),
 ("drake","JUSTIN DRAKE","\"A MUCH MORE DEVASTATING ATTACK\"",605.2),
 ("perp","PERP OF FORTUNE","LONG NVIDIA 25×  ·  PICKED BY OPUS 5.6",951.0),
 ("opus","OPUS 5.6","HOURS OLD. CAN ANYONE TELL?",1093.0),
 ("restrict","NEW RESTRICTIONS","NO HELP TRAINING A RIVAL MODEL",1207.0),
 ("multi","COMPUTE MULTIPLIERS","MORE MODEL FROM THE SAME CHIPS",1327.0),
 ("ladder","PULLING UP THE LADDER?","\"NO OBLIGATION TO SELL INTELLIGENCE\"",1514.0),
 ("quantum","BITCOIN'S QUANTUM PLAN","THE TRIPWIRE IS GONE",1682.0),
 ("waystone","WAYSTONE","VERSION TWO: NO TRIPWIRE, BACKUP OPTIONAL",2006.0),
 ("hashstone","HASHSTONE","KEEP TODAY'S SIGNATURE, IF YOU WANT IT",2083.5),
 ("xpub","THE CATCH","YOUR PUBLIC KEY BECOMES A SECRET",2168.0),
 ("pick","TYLER'S PICK","THE ORIGINAL, TRIPWIRE AND ALL",2322.0),
 ("satoshi","IF SATOSHI CAME BACK","HOW DO YOU MOVE THE COINS UNSEEN?",2533.0),
 ("year","THE YEAR IN AI","ONE THING NONE OF US SAW COMING",2781.0),
 ("chrisy","CHRIS'S SURPRISE","HOW LITTLE HAS CHANGED, SO FAR",2812.0),
 ("tylery","TYLER'S SURPRISE","AI MATH PUT BITCOIN'S CRYPTOGRAPHY IN QUESTION",2975.0),
 ("jacksony","JACKSON'S SURPRISE","IT NEVER STOPPED GETTING SMARTER",3251.0),
 ("ambition","TYLER ASKS","ANYTHING MORE AMBITIOUS?",3426.5),
 ("games","CHRIS","FOUR VIDEO GAMES SINCE JUNE",3586.0)]
ST = [("coldopen","EPISODE 29","In this pod…","COLD_1",None,6,"st"),
 ("drakecold","TYLER ON JUSTIN DRAKE","the verdict","COLD_3",None,6,"st"),
 ("tease","STAY FOR","the AI surprise none of us saw coming","COLD_6",None,5,"st"),
 ("wanna","TYLER","\"I wanna go to this wedding\"",None,258.4,5,"st2"),
 ("burger","TYLER ON DRAKE","\"A nothing burger\"",None,655.0,6,"st2"),
 ("breakin","LIVE","possible break-in at Chris's",None,1613.0,7,"st2"),
 ("maybe","TYLER","\"Maybe I'm Satoshi\"",None,2748.2,1.2,"st2"),
 ("book","TYLER","an agent made his daughter a bedtime book",None,3524.0,7,"st2")]
brand = {"show":"UNDERPOD","show_main":"UNDERPOD","accent":[255,210,74],"source":f"{W}/src/jackson_720.mp4",
 "title_card":{"bg_frame":600,"line":"EPISODE 29   ·   The Agents Threw a Wedding","dur":4.5},
 "end_card":{"bg_frame":3800,"kicker":"THIS WEEK ON","lines":["Perp of Fortune  ·  We won the Bitcoin coin flip","Not financial advice. Our opinions are ours, not our employers'."],"cta":"LIKE  +  SUBSCRIBE","dur":7},
 "lower_thirds":[{"name":n,"kicker":k,"title":t} for n,k,t,_ in LT],
 "stats":[{"name":n,"kicker":k,"main":m} for n,k,m,*_ in ST],
 "thumbnail":{"text":os.environ.get("THUMB_TEXT","THEY HAD A DAUGHTER"),"out":"/Users/jcook/Personal/permanent-underpod/media/ep29/ep29-thumbnail.png",
  "faces":[{"track":"chris","t":float(os.environ.get("THUMB_C",100)),"cx":640,"top":90,"h":630},
           {"track":"jackson","t":float(os.environ.get("THUMB_J",66)),"cx":250,"top":90,"h":630},
           {"track":"tyler","t":float(os.environ.get("THUMB_T",1629)),"cx":1030,"top":90,"h":630}]}}
json.dump(brand, open(f"{EP}/brand.json","w"), indent=1, ensure_ascii=False)
def hard(i, m0, m1, mute=(), **k):
    return {"id":i,"m0":m0,"m1":m1,"hard_m0":True,"hard_m1":True,"mute":[list(x) for x in mute]} | k
base = [hard("COLD_1",59.4,73.2),
 hard("COLD_2",251.1,263.3,[("chris",259.5,264.0),("jackson",257.0,264.0)]),
 hard("COLD_3",808.05,818.35,[("chris",806.0,819.0),("jackson",806.0,819.0)]),
 hard("COLD_4",1608.3,1612.6),
 hard("COLD_5",1625.9,1634.7,[("chris",1625.5,1627.1)]),
 hard("COLD_6",2779.75,2786.4),
 {"id":"CARD_TITLE","card":"card_title.mov"},
 hard("INTRO",0.9,59.4),
 hard("W1",59.4,451.02,[("chris",450.72,451.1)]),
 hard("W1b",454.82,504.3),
 hard("W2",580.65,593.38),
 {"id":"BITE1","insert":W+"/ins/bite_short.mov","attr":"Jackson, Chris, Tyler"},
 hard("X",593.38,600.45),
 hard("Xb",604.6,846.18,[("tyler",843.0,846.5)]),
 hard("X2",899.72,946.6,[("chris",899.0,901.3),("tyler",899.0,901.3)]),
 hard("PERP",946.6,1091.15),
 hard("OPUS",1091.15,1201.75),
 hard("OPUSb",1205.6,1259.9),
 hard("OPUS2",1271.05,1679.55,[("jackson",1268.0,1271.8),("chris",1268.5,1271.1)]),
 hard("Q1",1679.55,2031.35),
 hard("Q2",2041.9,2065.9),
 hard("Q3",2081.4,2371.3),
 hard("Q4",2455.5,2584.5),
 hard("Q5",2607.5,2749.5),
 hard("Y1",2759.1,2921.87),
 hard("Y2",2944.8,2953.0),
 hard("Y3",2972.65,3237.3,[("jackson",3085.6,3097.5)]),
 hard("Y3b",3249.7,3394.6),
 hard("Y4",3424.55,3673.7,[("jackson",3421.9,3424.62)]),
 hard("OUTRO",3745.5,3828.5),
 {"id":"BITE2","insert":W+"/ins/bite_full.mov","attr":"Jackson, Chris, Tyler"},
 {"id":"CARD_END","card":"card_end.mov"}]
UMS = sorted((o["a"], o["b"]) for o in json.load(open(f"{W}/ums.json")) if o["ok"])
blocks, used = [], []
for b in base:
    if "m0" not in b or b["id"].startswith("COLD"):
        blocks.append(b); continue
    cuts = []
    edge = b["m0"]
    for a, z in UMS:
        if a - edge >= 3.0 and b["m1"] - z >= 3.0:
            cuts.append((a, z)); edge = z
    if not cuts:
        blocks.append(b); continue
    used += cuts
    pts = [b["m0"]] + [x for c in cuts for x in c] + [b["m1"]]
    for i in range(0, len(pts), 2):
        blocks.append(b | {"id": b["id"] if i == 0 else f"{b['id']}~{i // 2}", "m0": pts[i], "m1": pts[i + 1]})
print(len(used), "um cuts,", round(sum(z - a for a, z in used), 1), "s")
B = {b["id"]: b for b in blocks}
def blk(m):
    for b in blocks:
        if "m0" in b and not b["id"].startswith("COLD") and b["m0"] - 0.01 <= m <= b["m1"] + 0.01:
            return b["id"]
    raise SystemExit(f"m={m} is not in any block")
CROP = [916,200,503,150]; PIPW = 600; FULL = [928,522,495,125]
PIP0, FULL1 = 1007.0, 1015.0
pips = [{"file":SC,"block":blk(PIP0),"m0":PIP0,"m1":FULL1,"anchor":ANCHOR,"mode":"full","crop":FULL}]
for b in blocks:
    if "m0" not in b or b["id"].startswith("COLD") or b["m1"] <= FULL1:
        continue
    pips.append({"file":SC,"block":b["id"],"m0":max(b["m0"],FULL1),"m1":min(b["m1"],3826.0),"anchor":ANCHOR,"mode":"corner","crop":CROP,"width":PIPW})
ov = [{"name":"st_coldopen","block":"COLD_1","rel":0.0,"dur":6,"kind":"st"},
      {"name":"st_drakecold","block":"COLD_3","rel":0.2,"dur":6,"kind":"st"},
      {"name":"st_tease","block":"COLD_6","rel":0.3,"dur":5,"kind":"st"}]
for n,k,t,m in LT: ov.append({"name":f"lt_{n}","block":blk(m),"m":m,"dur":6,"kind":"lt"})
for n,k,mn,b,m,d,kind in ST[3:]: ov.append({"name":f"st_{n}","block":blk(m),"m":m,"dur":d,"kind":kind})
solo = lambda b, p: {"m0":B[b]["m0"],"m1":B[b]["m1"],"type":"solo","people":[p]}
force = [solo("COLD_1","jackson"), solo("COLD_2","tyler"), solo("COLD_3","tyler"),
         {"m0":1608.3,"m1":1612.6,"type":"duo","people":["jackson","chris"]},
         {"m0":1625.9,"m1":1634.7,"type":"duo","people":["chris","tyler"]},
         solo("COLD_6","jackson"),
         {"m0":3303.0,"m1":3319.9,"type":"duo","people":["jackson","chris"]},
         {"m0":0.9,"m1":27.0,"type":"trio"}, {"m0":3818.0,"m1":3828.5,"type":"trio"}]
plan = {"blocks":blocks,
 "protect":[[0.0,30.0],[59.0,74.0],[250.0,264.0],[807.0,819.0],[1607.0,1635.0],[2779.0,2787.0],[3816.0,3829.0]],
 "force_shots":force,
 "face_cx":{"jackson":690,"chris":460,"tyler":640},"panel_order":["jackson","chris","tyler"],
 "params":{"idle_gain":0.12,"group_thresh":0.25,"group_hold":1.0,"min_shot":3.0,"gain_target":0.022,"dead_air_min":1.2,"dead_air_keep":0.4,"dead_air_net":0.6},
 "gain_spans":{"jackson":[[29,57],[598,627],[1548,1600],[3250,3330]],"chris":[[183,247],[1106,1160],[2810,2890],[3584,3650]],
               "tyler":[[660,760],[1206,1250],[1740,1800],[2979,3050]]},
 "pips":pips,"overlays":ov,
 "sheet":[{"label":"Cold open","block":"COLD_1"},{"label":"Title","block":"CARD_TITLE"},
  {"label":"Welcome","block":"INTRO"},
  {"label":"The agents that skipped work for a wedding","block":"W1"},
  {"label":"The 600,000-parameter daughter","block":blk(132.0),"m":132.0},
  {"label":"Why it was shut down","block":blk(348.0),"m":348.0},
  {"label":"Like and subscribe","block":"BITE1"},
  {"label":"Tyler on Justin Drake's \"devastating attack\"","block":"X"},
  {"label":"Perp of Fortune: Opus 5.6 goes long Nvidia 25×","block":"PERP"},
  {"label":"Opus 5.6, hours old","block":"OPUS"},
  {"label":"The new limits on training rival models","block":blk(1184.5),"m":1184.5},
  {"label":"Pulling up the ladder?","block":blk(1474.5),"m":1474.5},
  {"label":"A break-in at Chris's, live","block":blk(1608.4),"m":1608.4},
  {"label":"Bitcoin's quantum plan drops the tripwire","block":"Q1"},
  {"label":"Waystone vs. Hashstone","block":blk(2003.0),"m":2003.0},
  {"label":"Why Tyler still wants the tripwire","block":blk(2258.0),"m":2258.0},
  {"label":"If Satoshi came back","block":blk(2530.0),"m":2530.0},
  {"label":"One thing that surprised us in AI this year","block":"Y1"},
  {"label":"Chris: the back pressure","block":blk(2810.0),"m":2810.0},
  {"label":"Tyler: AI math vs. Bitcoin's cryptography","block":"Y3"},
  {"label":"Jackson: it never stopped getting smarter","block":blk(3249.8),"m":3249.8},
  {"label":"Agents that drive your computer, and a bedtime book","block":"Y4"},
  {"label":"Outro","block":"OUTRO"},
  {"label":"Like and subscribe","block":"BITE2"},
  {"label":"End card","block":"CARD_END"}]}
json.dump(plan, open(f"{EP}/remote_plan.json","w"), indent=1, ensure_ascii=False)
R = {"out":"/Users/jcook/Personal/permanent-underpod/media/ep29/Underpod - Ep 29 (Final Cut).mp4",
 "chain":"highpass=f=80,afftdn=nr=14:nf=-50:tn=1,volume=8dB,adynamicequalizer=dfrequency=6800:dqfactor=2.5:tfrequency=6800:tqfactor=2.5:mode=cutabove:threshold=0.01:ratio=4:range=8:attack=2:release=40,acompressor=threshold=-20dB:ratio=3:attack=15:release=250:knee=6,treble=f=9500:width_type=q:w=0.8:g=1.5,loudnorm=I=-16:TP=-1.5:LRA=5",
 "target_lufs":-11.8,"limit":0.7,
 "logo":{"file":"logo.png","width":170,"alpha":0.8,"hide_during":["CARD_TITLE","CARD_END","BITE1","BITE2"]},"sfx":[],"anim":[]}
if not os.path.exists(f"{EP}/render.json"):
    json.dump(R, open(f"{EP}/render.json","w"), indent=1)
