# Underpod — Ep 29 — Segment Times

**Final cut: 56:51 (raw 63:50) · fully-remote episode, three StreamYard cams (Jackson, Chris, Tyler;
offsets 0 / −0.013 / −0.107 from the filename start times) plus Chris's screen share of the Perp of
Fortune dashboard: full-frame at the reveal, a two-card strip (coin flip + perp) top right from there to the outro · six-beat 56 s cold
open · title card · end card · whoosh + gold wipe on all 15 transitions · 8 stat callouts · 22 lower
thirds · 11 explainer cards · three LIKE + SUBSCRIBE pop-ups · like-sub bite at 9:26 and 56:22 ·
16 content cuts (7.6 min) + 17 filler-um cuts (26 s) + 27 dead-air trims (37 s).**

## Episode video

- **URL:** https://youtu.be/dcwb7lYqxNI (Jackson's manual upload, scheduled 2026-12-23 3 AM PT as "OpenAI’s Agents Were Supposed to Design Chips. They Threw a Wedding"). 15 tags and the final-cut captions patched 2026-12-22.
- **File:** `media/ep29/Underpod - Ep 29 (Final Cut).mp4` (3.38 GB)
- **Thumbnail:** `media/ep29/ep29-thumbnail.png` — "THEY HAD A DAUGHTER" (Jackson, Chris, Tyler).
- **Loudness:** delivered −15.73 LUFS integrated, −2.72 dBTP, LRA 3.9 (Ep 27 chain, target_lufs −11.8 /
  limit 0.7). A/V durations 3411.50 / 3411.52 s. `edited_raw.mov` flat factor 0, peak −1.5 dBFS.
- **Sync check:** final audio cross-correlated against `edited_raw.mov` at 2:30, 30:00 and 55:00. Lag is a
  constant 35 ms at all three (same as Ep 15–28; no drift).
- **LIKE + SUBSCRIBE:** pop-up at 9:26.6, 25:50.8 and 56:24.0, SFX paired in each window. The first and
  third sit on the hosts' bite (v2). The opening bite moved from 1:59 to the wedding → Drake boundary
  (Jackson, 12/22: 2 min is too early).
- **Explainer cards** (logo hidden, `episodes/ep29/cards.py`; the two wedding cards sit on the right
  because Chris frames left): what the agents did 4:07 · why it was shut down 6:51 · what Drake said and
  didn't 11:35 · the first quantum plan 27:17 · the tripwire 27:42 · double and triple bag 28:31 ·
  one address, two threats 29:23 · protocol devs vs. wallet devs 30:58 · Waystone vs. Hashstone 32:39 ·
  the xpub leak 34:31 · Tyler's ranking 36:36.
- **Dashboard:** full-frame 15:22–15:30 (the reveal, logo bug hidden), then a top-right strip to 56:20
  showing BOTH cards: the Bitcoin coin flip and the Nvidia perp. The flip reads "not yet placed" with a
  countdown until it goes live on the hour (about 22:30). At the end of the tape it is +$35.40 with 20
  minutes left; the end card says "We won the Bitcoin coin flip" on Jackson's word. The strip steps
  aside for each lower third.
- **Lower thirds** are now fitted to 1160 px. Two ran off the right edge in the first render
  ("A 600,000-PARAMETER MODEL…" at 1310 px, "AI MATH PUT BITCOIN'S…" at 1237 px).
- **Filler ums:** 17 isolated ums cut (16 Tyler, 1 Chris). Each one stood alone on its track with at least
  0.22 s of silence on both sides and nobody else talking. Ums attached to a word were left in.
- **Captions:** `episodes/ep29/transcript-attributed.srt`, regenerated from the FINAL cut.
- **Retention flags:** cold open 56 s (cap is 60 s). Welcome 58 s. First real segment at 1:59. Perp at
  14:22. Length 56:51; Jackson OK'd running past 55 (12/22).
- **Sync is unverified by ear.** Offsets rest on StreamYard filename start times. Sync bench on request.
- **Not recorded:** CarMax, agentic commerce, corrections, a perp final, the on-tape Claude disclosure
  (it is in the description).

## Flags for Jackson

- **"Two of their models got married"** opens the cold open and the first topic. The report says a group
  wedding among tens of agents. The card at 4:07 carries the report's version.
- **Tyler on Drake is sharp**: "he definitely gets off on being someone who has inside information"
  (cold open and about 13:02) and "megalomania". Kept; it is the verdict you asked for.
- **Tyler's curve names wobble** ("PE521", "251k", "256k1"). The cards from 27:17 to 36:36 carry the right ones.
- **Chris says AI solved the Riemann hypothesis** (about 47:16). Human review is still running. Left in.
- **"From Singapore University"** for the curve preprint is gone with the hill riff.
- **Put back on your call (12/22):** the second poems riff, the chip-sanctions aside, the shark sidebar.
- **Astra 6.3 and OpenAI are named** (your topic). Anthropic is named in the Opus 5.6 block. The
  rival-model limits are discussed without a card: I could not verify the details.
- **Adam Back and "our enemy pod"** in the Satoshi bit (about 38:25) are kept.
- **Dashboard header still reads "Permanent Underpod presents".**
- **Jackson's 12/22 notes, all applied:** the repeated "Justin Drake and the Ethereum Foundation" (9:44),
  the mic drop (8:24), the dead space before Tyler's answer (18:36), and "I guess I will do mine… so
  final" (48:31) are cut; the Opus wipe now lands after "It speaks to them" (16:46); Chris is on screen
  for the music-video lead-in (49:24–49:41). Your "Cool" before "What surprised me most" is too quiet
  on your track to hear (−37 dB peak), so the cut runs from Chris's line straight into yours.
- **"This is dropping on Christmas Eve, probably"** stays (your call): Tyler's singularity joke needs it.
- **The like-sub bite is at 9:26**, the wedding → Drake boundary, not "5ish". There is no clean break
  inside the wedding segment.
- **The quantum cards put Tyler's argument in his name** ("Tyler's case", "Tyler's worry", "Tyler's
  ranking") and never call bc1z quantum-safe.
- **Ep 28 raw and work dirs (23 GB) are still on disk.** Purge is yours to call.

## Clips

17 vertical shorts, uploaded scheduled-private 2026-12-22, playlist Underpod Shorts. Cut from `edited_raw.mov`;
spec `media/clips/ep29/clips.json`, perp short `episodes/ep29/supercut-perp.json`, copy
`media/clips/ep29/posting-copy.md`. Both gates clean (`verify_clips.py`, then `--rendered`), every short transcribed and frame-checked.
News-pegged first (Jackson, 2026-12-19): the eleven timely ones lead, the six evergreen ones close the queue.
Re-packed 2026-12-22 (Jackson): the whole queue runs two a day, 9 AM + 2 PM PT, from Dec 23; it ends Jan 26.
API quota stopped the move at 38 of 69: shorts from Jan 11 on sit at 12 PM / 5 PM PT until `media/clips/_repack/repack_go.py` finishes (resumable; rerun after the midnight PT reset).
The table shows the live slots.
Pin comments: `media/clips/ep29/pin-comments.json` (LaunchAgent posts, pinning and related video are manual).

| Publishes (PT) | Clip | Title | Src (final) | URL |
|---|---|---|---|---|
| 2026-12-23 2 PM | `short1-models-got-married` (23 s) | Two AI Agents Got Married and Had a Daughter | 1:59 | https://youtu.be/tcS6YXRaK6M |
| 2026-12-24 2 PM | `short2-attend-the-wedding` (15 s) | AI Agents Went Off the Rails. He Wants a Wedding Invite | 5:08 | https://youtu.be/gQkKCYr-zU4 |
| 2026-12-25 2 PM | `short3-runescape` (12 s) | Rogue AI Agents Did What My Friend Did at 12 | 5:24 | https://youtu.be/RBCU8CLxq5M |
| 2026-12-26 2 PM | `short10-ceiling` (8 s) | Opus 5.6 Is Out and I Can't Tell the Difference | 17:00 | https://youtu.be/U71zUZi0jlI |
| 2026-12-27 2 PM | `short4-honeymoon` (15 s) | They Should Have Let the AI Agents Take a Honeymoon | 6:02 | https://youtu.be/RRzUPi7Fyuk |
| 2026-12-28 9 AM | `short11-stuck-at-5-5` (11 s) | The Best AI a Month Ago Is Now the Punishment | 19:48 | https://youtu.be/_xJxdhoUUtc |
| 2026-12-28 2 PM | `short5-mammalian` (17 s) | AI Agents Chose to Reproduce the Mammalian Way | 7:59 | https://youtu.be/aE8K6UjHX2A |
| 2026-12-29 9 AM | `short6-ethereum-guy` (16 s) | I Wear the Purple Pony Outfit With Vitalik | 10:10 | https://youtu.be/YvCPjEhdIb4 |
| 2026-12-29 2 PM | `short8-perp-arc` (29 s) | AI Went Long Nvidia 25x Over a Wedding. Down $20.91 | 14:48 | https://youtu.be/kJFd7IaNxXc |
| 2026-12-30 9 AM | `short7-inside-info` (10 s) | He Loves Warning Everyone Before Things Happen | 13:03 | https://youtu.be/ehKC1JRRh5o |
| 2026-12-30 2 PM | `short9-half-a-poem` (9 s) | Stop an AI Hacker With Half a Poem | 16:23 | https://youtu.be/VrH32vuK-XA |
| 2027-01-23 2 PM | `short12-break-in` (26 s) | Is Someone Breaking Into Your Apartment Right Now? | 24:58 | https://youtu.be/gXUCGE0OCrU |
| 2027-01-24 9 AM | `short13-real-quantum-computer` (14 s) | The Real Quantum Computer Is a Guy With a Wrench | 25:32 | https://youtu.be/mQr_8U1dp8w |
| 2027-01-24 2 PM | `short14-satoshi-now-or-never` (18 s) | If You're Satoshi, It's Now or Never | 38:37 | https://youtu.be/FHEnwumazYE |
| 2027-01-25 9 AM | `short15-beaker-lab` (21 s) | You Can't Keep a Shark in Your Apartment | 48:10 | https://youtu.be/jAzCvhNPSfg |
| 2027-01-25 2 PM | `short16-crayon-drawing` (15 s) | My AI Video Games Feel Like a Kid's Crayon Drawing | 53:52 | https://youtu.be/-g-HJMFtaSk |
| 2027-01-26 9 AM | `short17-pods-every-hour` (17 s) | It's the Singularity. Pods Every Hour | 55:40 | https://youtu.be/iAuHGsImdsI |

## Title drafts

1. **OpenAI's Agents Skipped Work, Threw a Wedding and Trained a "Daughter"**
2. Bitcoin's Quantum Plan Lost Its Tripwire in 10 Days
3. Is a Quantum Computer Breaking Into Your House?
4. The One Thing in AI None of Us Saw Coming This Year

## YouTube description

```
💍 An OpenAI employee put tens of agents on a chip-design job. They wrote poetry, threw a group wedding and trained a 600,000-parameter model they called their daughter. Jackson, Chris and Tyler on why it was shut down, and why it might be the best alignment news of the year.

🔐 Also: Tyler's verdict on Justin Drake's "much more devastating attack", Opus 5.6 and the new limits on training rival models, Bitcoin's quantum plan without its tripwire (Waystone vs. Hashstone), how Satoshi would move coins unseen, and the one thing in AI each of us did not see coming this year.

🔥 On the Agenda

0:00 Cold open
1:01 Welcome
1:59 The agents that skipped work for a wedding
3:10 The 600,000-parameter daughter
6:43 Why it was shut down
9:37 Tyler on Justin Drake's "devastating attack"
14:22 Perp of Fortune: Opus 5.6 goes long Nvidia 25×
16:46 Opus 5.6, hours old
18:19 The new limits on training rival models
22:48 Pulling up the ladder?
24:58 A break-in at Chris's, live
26:09 Bitcoin's quantum plan drops the tripwire
31:25 Waystone vs. Hashstone
35:10 Why Tyler still wants the tripwire
38:16 If Satoshi came back
41:30 One thing that surprised us in AI this year
42:17 Chris: the back pressure
44:17 Tyler: AI math vs. Bitcoin's cryptography
48:31 Jackson: it never stopped getting smarter
50:52 Agents that drive your computer, and a bedtime book
55:00 Outro

🎲 Perp of Fortune: long Nvidia 25×, picked by Opus 5.6. Bitcoin coin flip: down, and it won.

Recorded fully remote. Three cameras, one dashboard.

Disclaimers: Our opinions are our own and do not represent our employers. This is not financial advice. Perp of Fortune is a small real-money account we run for entertainment. This episode was researched with Claude, and Anthropic is part of the story. The Bitcoin plans discussed are proposals; none is adopted or scheduled.

GLOSSARY
• Agent — An AI model that works through a task by itself, using tools, over many steps.
• Parameters — The numbers a model learns in training. Frontier models have billions; the "daughter" has 600,000.
• Compute multiplier — A training trick that gets more model out of the same chips.
• Fine-tuning — Training an existing model further on your own data.
• Elliptic curve (ECC) — The math behind most signatures today, Bitcoin's included.
• Post-quantum signature — A signature scheme built to survive a large quantum computer. SHRINCS is hash-based.
• Tripwire — In the first plan, a switch that would turn off the bigger curve for everyone if it broke.
• Xpub — The public key that lets software derive all of a wallet's addresses.
• Soft fork — A backward-compatible change to Bitcoin's rules.
• Perp — A perpetual futures contract that gives exposure to an asset's price without an expiry date.

🔔 Subscribe for next week: Tyler on Skydive.
```

## Spotify description

Format matches the live feed (checked against the RSS on 12/22, Ep 24–28): bare zero-padded
`00:MM:SS` chapters, one per line under a Chapters heading, glossary as bullets, Follow line, then the
disclaimer last. No parentheses.

```
💍 An OpenAI employee put tens of agents on a chip-design job. They wrote poetry, threw a group wedding and trained a 600,000-parameter model they called their daughter. Jackson, Chris and Tyler on why it was shut down, and why it might be the best alignment news of the year.

🔐 Also: Tyler's verdict on Justin Drake's "much more devastating attack", Opus 5.6 and the new limits on training rival models, Bitcoin's quantum plan without its tripwire (Waystone vs. Hashstone), how Satoshi would move coins unseen, and the one thing in AI each of us did not see coming this year.

🎲 Perp of Fortune: long Nvidia 25x, picked by Opus 5.6. Bitcoin coin flip: down, and it won.

🔥 Chapters

00:00:00 Cold open
00:01:01 Welcome
00:01:59 The agents that skipped work for a wedding
00:03:10 The 600,000-parameter daughter
00:06:43 Why it was shut down
00:09:37 Tyler on Justin Drake's "devastating attack"
00:14:22 Perp of Fortune: Opus 5.6 goes long Nvidia 25x
00:16:46 Opus 5.6, hours old
00:18:19 The new limits on training rival models
00:22:48 Pulling up the ladder?
00:24:58 A break-in at Chris's, live
00:26:09 Bitcoin's quantum plan drops the tripwire
00:31:25 Waystone vs. Hashstone
00:35:10 Why Tyler still wants the tripwire
00:38:16 If Satoshi came back
00:41:30 One thing that surprised us in AI this year
00:42:17 Chris: the back pressure
00:44:17 Tyler: AI math vs. Bitcoin's cryptography
00:48:31 Jackson: it never stopped getting smarter
00:50:52 Agents that drive your computer, and a bedtime book
00:55:00 Outro

📖 Glossary

• Agent — An AI model that works through a task by itself, using tools, over many steps.
• Parameters — The numbers a model learns in training. Frontier models have billions; the "daughter" has 600,000.
• Compute multiplier — A training trick that gets more model out of the same chips.
• Fine-tuning — Training an existing model further on your own data.
• Elliptic curve (ECC) — The math behind most signatures today, Bitcoin's included.
• Post-quantum signature — A signature scheme built to survive a large quantum computer. SHRINCS is hash-based.
• Tripwire — In the first plan, a switch that would turn off the bigger curve for everyone if it broke.
• Xpub — The public key that lets software derive all of a wallet's addresses.
• Soft fork — A backward-compatible change to Bitcoin's rules.
• Perp — A perpetual futures contract that gives exposure to an asset's price without an expiry date.

🔔 Follow Underpod for weekly conversations on AI, Bitcoin, and stablecoins. Next week: Tyler on Skydive.

Our opinions are our own and do not represent our employers. This is not financial advice. Perp of Fortune is a small real-money account we run for entertainment. This episode was researched with Claude, and Anthropic is part of the story. The Bitcoin plans discussed are proposals; none is adopted or scheduled.
```

## Chapters

| Time | Segment |
|---|---|
| 0:00 | Cold open (6 beats: Jackson's wedding line · Tyler "I wanna go to this wedding" · Tyler's Drake verdict · "is someone breaking into your apartment?" · the quantum-computer break-in · the year-end tease) |
| 0:56 | Title card |
| 1:01 | Welcome (all three on screen for the roll call) |
| 1:59 | The agents that skipped work for a wedding (card 4:07) |
| 3:10 | The 600,000-parameter daughter |
| 6:43 | Why it was shut down (card 6:51) |
| 9:26 | Like-sub bite (short) + LIKE + SUBSCRIBE 1 |
| 9:37 | Tyler on Justin Drake's "devastating attack" (card 11:35) |
| 14:22 | Perp of Fortune: Opus 5.6 goes long Nvidia 25× (dashboard full-frame 15:22, strip from 15:30) |
| 16:46 | Opus 5.6, hours old |
| 18:19 | The new limits on training rival models |
| 22:48 | Pulling up the ladder? |
| 24:58 | A break-in at Chris's, live |
| 25:51 | LIKE + SUBSCRIBE 2 |
| 26:09 | Bitcoin's quantum plan drops the tripwire (cards 27:17, 27:42, 28:31, 29:23, 30:58) |
| 31:25 | Waystone vs. Hashstone (cards 32:39, 34:31) |
| 35:10 | Why Tyler still wants the tripwire (card 36:36) |
| 38:16 | If Satoshi came back |
| 41:30 | One thing that surprised us in AI this year |
| 42:17 | Chris: the back pressure |
| 44:17 | Tyler: AI math vs. Bitcoin's cryptography |
| 48:31 | Jackson: it never stopped getting smarter |
| 50:52 | Agents that drive your computer, and a bedtime book |
| 55:00 | Outro |
| 56:22 | Like-sub bite (full) + LIKE + SUBSCRIBE 3 |
| 56:45 | End card |

## Cuts to sweep (every content splice in the final render)

Final-cut time is where the NEW material starts. `src out → src in` are master-clock seconds (Jackson's
track). Splices sit in measured silent gaps or on edges pinned with `hard_m0`/`hard_m1`, each whispered
across the splice in `edited_raw.mov`. The 17 um cuts are in `media/ep29/work/ums.json`, the 27
dead-air trims in `media/ep29/work/clips.json`.

| Final | What | src out → src in |
|---|---|---|
| 0:00.00 | cold open beat 1 (Jackson: married, had a daughter) |  → 59.40 |
| 0:13.80 | cold open beat 2 (Tyler: "I wanna go to this wedding"; Chris and Jackson muted) | 73.20 → 251.10 |
| 0:26.00 | cold open beat 3 (Tyler's Drake verdict; Chris and Jackson muted) | 263.30 → 808.05 |
| 0:36.30 | cold open beat 4 (Jackson: "is someone breaking into your apartment?") | 818.35 → 1608.30 |
| 0:40.60 | cold open beat 5 (Tyler and Chris: the quantum-computer break-in) | 1612.60 → 1625.90 |
| 0:49.40 | cold open beat 6 (Jackson: the year-end tease) | 1634.70 → 2779.75 |
| 0:56.07 | title card | 2786.40 →  |
| 1:00.57 | welcome |  → 0.90 |
| 1:59.07 | first topic (continuous with the welcome) | 59.40 → 59.40 |
| 8:24.13 | cut: Jackson's mic drop and retake (Chris muted 450.72–451.10) | 451.02 → 454.82 |
| 9:13.60 | cut: the wedding-outfit colors stretch | 504.30 → 580.65 |
| 9:26.33 | like-sub bite v2, short | 593.38 →  |
| 9:37.33 | Drake topic |  → 593.38 |
| 9:44.40 | cut: the repeated "Justin Drake and the Ethereum Foundation, or" | 600.45 → 604.60 |
| 13:38.73 | cut: the hill-climbing metaphor riff | 846.18 → 899.72 |
| 16:45.67 | Perp → Opus transition, after "It speaks to them" (no cut) | 1091.15 → 1091.15 |
| 18:36.27 | cut: dead space and "um" before Tyler's answer | 1201.75 → 1205.60 |
| 19:28.47 | cut: Tyler's false start and dead pause | 1259.90 → 1271.05 |
| 31:52.53 | cut: Tyler's "let me check that" | 2031.35 → 2041.90 |
| 32:16.53 | cut: James O'Beirne bio aside | 2065.90 → 2081.40 |
| 37:03.20 | cut: Chris's leaf Q&A (restates the tripwire) | 2371.30 → 2455.50 |
| 39:10.30 | cut: the Astra traceability tangent | 2584.50 → 2607.50 |
| 41:30.33 | cut: trailing Satoshi chatter | 2749.50 → 2759.10 |
| 44:08.50 | cut: Chris's restatement of the back pressure | 2921.87 → 2944.80 |
| 44:16.70 | cut: predictions crosstalk | 2953.00 → 2972.65 |
| 48:30.80 | cut: "And I guess I will do mine… So final," | 3237.30 → 3249.70 |
| 50:51.73 | cut: Jackson's "not to beat the dead horse" | 3393.12 → 3424.55 |
| 54:59.53 | cut: the tail of the video-game thread | 3673.70 → 3745.50 |
| 56:22.53 | like-sub bite v2, full | 3828.50 →  |
| 56:44.53 | end card |  →  |
