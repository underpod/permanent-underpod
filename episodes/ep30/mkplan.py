import json, os
W = os.getcwd(); EP = "/Users/jcook/Personal/permanent-underpod/episodes/ep30"
SC = "/Users/jcook/Personal/permanent-underpod/media/ep30/raw/Untitled_recording-chris-screen-00h_15m_22s_429ms-StreamYard.mp4"
ANCHOR = 921.922
LT = [("intro","EPISODE 30","A HIDDEN CHECK, A BREACH, $87.5M GONE",2.3),
 ("ai","NEW SEGMENT","HOW WE USE AI",29.5),
 ("umber","UMBER FINCH","CLAUDE'S HIDDEN DEVICE CHECK",158.9),
 ("distill","WHY DO IT?","THE DISTILLATION THEORY",348.6),
 ("nsa","THE NSA FOLLOW-UP","SMALL CURVES OUT AFTER 2027",551.3),
 ("perp","PERP OF FORTUNE","LONG ETH 25×  ·  BITCOIN DOWN",896.0),
 ("coinbase","COINBASE'S CHRISTMAS","$87.5M OF ITS OWN MONEY, GONE",986.6),
 ("wallet","THE EXPLOIT","A WALLET YOU GIVE AWAY, THEN DELETE",1183.0),
 ("google","THE GOOGLE BREACH","WERE MODEL WEIGHTS STOLEN?",1525.7),
 ("eth","CHRIS'S CASE FOR ETHEREUM","A SLOW COMPUTER NOBODY OWNS",1914.6),
 ("ethvalue","THE CATCH","GOOD TECHNOLOGY. GOOD INVESTMENT?",2253.2),
 ("aus","AUSTRALIA","100 GOVERNMENT SERVICES, SWITCHED OFF",2938.4),
 ("protect","HOW TO PROTECT YOURSELF","THE LAYERS OF THE ONION",3048.6),
 ("perpfin","PERP FINAL","ETH UP 8%  ·  THE FLIP LOST",3397.6)]
ST = [("coldopen","EPISODE 30","In this pod…","COLD_1",None,6,"st"),
 ("tease","STAY FOR","the tinfoil layer","COLD_5",None,3.5,"st"),
 ("driver","CHRIS","\"My daily driver for eight months. It's gone.\"",None,454.4,6,"st2"),
 ("plays","CHRIS","298 fake deposits: \"a lot of free plays\"",None,1134.2,6,"st2"),
 ("hydrogen","CHRIS","\"A good guy with obliterated Hydrogen\"",None,1839.3,7,"st2"),
 ("off","CHRIS","\"You can always turn the computer off\"",None,3036.0,7,"st2")]
brand = {"show":"UNDERPOD","show_main":"UNDERPOD","accent":[255,210,74],"source":f"{W}/src/jackson_720.mov",
 "title_card":{"bg_frame":600,"line":"EPISODE 30   ·   We Will Not Be Watched","dur":4.5},
 "end_card":{"bg_frame":3440,"kicker":"THIS WEEK ON","lines":["Perp of Fortune  ·  ETH long up 8%. The Bitcoin flip lost.","Not financial advice. Our opinions are ours, not our employers'."],"cta":"LIKE  +  SUBSCRIBE","dur":7},
 "lower_thirds":[{"name":n,"kicker":k,"title":t} for n,k,t,_ in LT],
 "stats":[{"name":n,"kicker":k,"main":m} for n,k,m,*_ in ST],
 "thumbnail":{"text":os.environ.get("THUMB_TEXT","WE WILL NOT BE WATCHED"),"out":"/Users/jcook/Personal/permanent-underpod/media/ep30/ep30-thumbnail.png",
  "faces":[{"file":"src/chris_720.mov","t":float(os.environ.get("THUMB_C",451.5)),"cx":880,"top":70,"h":650},
           {"file":"src/jackson_720.mov","t":float(os.environ.get("THUMB_J",501.8)),"cx":360,"top":90,"h":630}]}}
json.dump(brand, open(f"{EP}/brand.json","w"), indent=1, ensure_ascii=False)
def hard(i, m0, m1, mute=(), **k):
    return {"id":i,"m0":m0,"m1":m1,"hard_m0":True,"hard_m1":True,"mute":[list(x) for x in mute]} | k
base = [hard("COLD_1",449.80,458.85,[("jackson",449.0,452.3)]),
 hard("COLD_2",1133.65,1139.75),
 hard("COLD_3",1838.80,1850.30,[("jackson",1838.7,1850.4)]),
 hard("COLD_4",3035.12,3045.75,[("jackson",3034.5,3036.0)]),
 hard("COLD_5",3148.80,3152.75,[("chris",3152.5,3153.2)]),
 {"id":"CARD_TITLE","card":"card_title.mov"},
 hard("R",1.70,153.33),
 hard("U1",153.33,168.20),
 hard("U1b",169.35,436.75),
 hard("U2",444.10,481.45),
 hard("U3",483.45,541.60),
 {"id":"BITE1","insert":W+"/ins/bite_short.mov","attr":"Jackson, Chris, Tyler"},
 hard("N1",545.50,677.58),
 hard("N2",682.85,765.30),
 hard("N3",811.05,892.75),
 hard("PERP",895.20,972.40),
 hard("C1",986.00,1432.90),
 hard("C2",1455.60,1479.00,[("jackson",1452.0,1456.7)]),
 hard("C3",1483.90,1508.30),
 hard("G1",1525.00,1542.45),
 hard("G2",1543.58,1634.20),
 hard("G3",1665.00,1912.40,[("jackson",1664.9,1666.4)]),
 hard("E1",1913.60,1943.25),
 hard("E2",1953.40,2513.95),
 hard("E3",2520.50,2539.75),
 hard("A1",2937.20,2974.00),
 hard("A2",2978.55,2983.50,[("chris",2978.5,2986.3)]),
 hard("A3",2986.55,2998.45,[("chris",2993.5,2995.0)]),
 hard("A4",3006.85,3313.40,[("jackson",3006.0,3007.5)]),
 hard("PF",3387.65,3447.20),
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
PIP0, FULL1 = 923.0, 931.0
PF0, PF1 = 3387.7, 3396.5
pips = [{"file":SC,"block":blk(PIP0),"m0":PIP0,"m1":FULL1,"anchor":ANCHOR,"mode":"full","crop":FULL},
        {"file":SC,"block":blk(PF0),"m0":PF0,"m1":PF1,"anchor":ANCHOR,"mode":"full","crop":FULL}]
for b in blocks:
    if "m0" not in b or b["id"].startswith("COLD") or b["m1"] <= FULL1:
        continue
    spans = [(max(b["m0"],FULL1), min(b["m1"],3446.0))]
    if b["m0"] <= PF0 <= b["m1"]:
        spans = [(b["m0"],PF0), (PF1,min(b["m1"],3446.0))]
    for a, z in spans:
        if z - a > 0.5:
            pips.append({"file":SC,"block":b["id"],"m0":a,"m1":z,"anchor":ANCHOR,"mode":"corner","crop":CROP,"width":PIPW})
ov = [{"name":"st_coldopen","block":"COLD_1","rel":0.0,"dur":6,"kind":"st"},
      {"name":"st_tease","block":"COLD_5","rel":0.2,"dur":3.5,"kind":"st"}]
for n,k,t,m in LT: ov.append({"name":f"lt_{n}","block":blk(m),"m":m,"dur":6,"kind":"lt"})
for n,k,mn,b,m,d,kind in ST[2:]: ov.append({"name":f"st_{n}","block":blk(m),"m":m,"dur":d,"kind":kind})
solo = lambda b, p: {"m0":B[b]["m0"],"m1":B[b]["m1"],"type":"solo","people":[p]}
force = [solo("COLD_1","chris"), solo("COLD_2","chris"), solo("COLD_3","chris"), solo("COLD_4","chris"), solo("COLD_5","jackson"),
         {"m0":1.7,"m1":17.4,"type":"duo"}, {"m0":3432.0,"m1":3447.2,"type":"duo"}]
plan = {"blocks":blocks,
 "protect":[[1.7,17.4],[449.0,459.0],[1133.0,1140.0],[1838.0,1851.0],[3034.5,3046.0],[3148.0,3153.5],[3432.0,3447.2]],
 "force_shots":force,
 "face_cx":{"jackson":715,"chris":655},"panel_order":["jackson","chris"],
 "params":{"idle_gain":0.12,"group_thresh":0.25,"group_hold":1.0,"min_shot":3.0,"gain_target":0.022,"dead_air_min":1.2,"dead_air_keep":0.4,"dead_air_net":0.6},
 "gain_spans":{"jackson":[[34.3,46.9],[545.9,566.0],[1397.0,1416.3],[2427.1,2450.8]],"chris":[[104.1,125.0],[1023.2,1050.1],[1562.4,1590.6],[2253.0,2269.4]]},
 "pips":pips,"overlays":ov,
 "sheet":[{"label":"Cold open","block":"COLD_1"},{"label":"Title","block":"CARD_TITLE"},
  {"label":"Welcome","block":"R"},
  {"label":"How we use AI","block":blk(29.5),"m":29.5},
  {"label":"Umber Finch: Claude's hidden device check","block":"U1"},
  {"label":"The distillation theory","block":blk(348.3),"m":348.3},
  {"label":"Chris uninstalls Claude Code","block":blk(449.9),"m":449.9},
  {"label":"Like and subscribe","block":"BITE1"},
  {"label":"The NSA follow-up: small curves out after 2027","block":"N1"},
  {"label":"What's actually new","block":blk(683.4),"m":683.4},
  {"label":"Perp of Fortune: long ETH 25×, Bitcoin down","block":"PERP"},
  {"label":"Coinbase's Christmas: $87.5M gone","block":"C1"},
  {"label":"The exploit, as a wallet","block":blk(1182.8),"m":1182.8},
  {"label":"Is it only Coinbase?","block":blk(1392.0),"m":1392.0},
  {"label":"The Google breach: were model weights stolen?","block":"G1"},
  {"label":"What a stolen frontier model means","block":blk(1668.7),"m":1668.7},
  {"label":"Chris's case for Ethereum","block":"E1"},
  {"label":"Is it credibly neutral?","block":blk(2133.3),"m":2133.3},
  {"label":"Good technology, good investment?","block":blk(2253.0),"m":2253.0},
  {"label":"What programmability unlocks","block":blk(2302.0),"m":2302.0},
  {"label":"Consumer protection on-chain","block":blk(2427.1),"m":2427.1},
  {"label":"Australia turned off the internet","block":"A1"},
  {"label":"How to protect yourself: the layers of the onion","block":blk(3048.3),"m":3048.3},
  {"label":"Layer four: tinfoil","block":blk(3149.0),"m":3149.0},
  {"label":"Perp final","block":"PF"},
  {"label":"Outro","block":blk(3432.3),"m":3432.3},
  {"label":"Like and subscribe","block":"BITE2"},
  {"label":"End card","block":"CARD_END"}]}
json.dump(plan, open(f"{EP}/remote_plan.json","w"), indent=1, ensure_ascii=False)
R = {"out":"/Users/jcook/Personal/permanent-underpod/media/ep30/Underpod - Ep 30 (Final Cut).mp4",
 "chain":json.load(open("/Users/jcook/Personal/permanent-underpod/episodes/ep29/render.json"))["chain"],
 "target_lufs":-11.8,"limit":0.7,
 "logo":{"file":"logo.png","width":170,"alpha":0.8,"hide_during":["CARD_TITLE","CARD_END","BITE1","BITE2"]},"sfx":[],"anim":[]}
if not os.path.exists(f"{EP}/render.json"):
    json.dump(R, open(f"{EP}/render.json","w"), indent=1)
