#!/usr/bin/env python3
import argparse
import hashlib
import html
import io
import json
import re
import shutil
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from string import Template
from zoneinfo import ZoneInfo

from PIL import Image

SITE_DIR = Path(__file__).resolve().parent
REPO = SITE_DIR.parent
TEMPLATES = SITE_DIR / "templates"
STATIC = SITE_DIR / "static"
CACHE = SITE_DIR / ".cache" / "yt"
EPISODES_DIR = REPO / "episodes"
BRAND = REPO / "brand"
CHANNEL_DATA = REPO / "analytics" / "channel-data.json"
MEDIA_FACES = REPO / "media" / "brand" / "faces"

BASE_URL = "https://underpod.github.io"
YOUTUBE_CHANNEL = "https://www.youtube.com/channel/UCmZ_tUPnopsFJS615b-NtbA"
TIKTOK = "https://www.tiktok.com/@underpodpodcast"
SPOTIFY = "https://open.spotify.com/show/033ysVKHRxNZxpDoWtmM8D"
PERP_REPO = "https://github.com/underpod/perp-of-fortune"
BENCH_REPO = "https://github.com/underpod/underpod-bench"
PACIFIC = ZoneInfo("America/Los_Angeles")
THUMB_MAX_AGE_S = 7 * 24 * 3600
TOP_SHORTS = 6
RECENT_CARDS = 6
PRESERVE = {".git", "CNAME", "README.md", "LICENSE"}

EMPLOYERS = re.compile(r"\b(Block,? Inc\.?|Block|Square|Cash ?App|Bitkey|Amazon|Afterpay|TIDAL|Spiral)\b")
SURNAMES = re.compile(r"\b(Jackson|Chris|Tyler)\s+(Cook|Doran)\b")
PRIVATE_BITS = re.compile(r"jacksoncook|cdrn\.xyz|\bCook\b|\bDoran\b", re.I)
OLD_NAME = re.compile(r"\b(?:the\s+)?Permanent\s+Underpod\b", re.I)
TIMESTAMP_LINE = re.compile(r"^\(?(\d{1,2}(?::\d{2}){1,2})\)?\s+[-–—:]?\s*(.+)$")
SECTION_LABEL = re.compile(r"^\W*(on the agenda|chapters|glossary)\W*$", re.I)
GLOSSARY_LABEL = re.compile(r"^\W*glossary\W*$", re.I)
DROP_LINE = re.compile(r"^\s*(⏩|🔔|disclaimers?\b|recorded\b)", re.I)
URL = re.compile(r"https?://[^\s<>()]+[^\s<>().,!?;:'\"]")
LEADING_SYMBOLS = re.compile(r"^[^\w\"'“‘$(]+")
YT_ID = re.compile(r"youtu\.be/([A-Za-z0-9_-]{11})")

warnings = []


def warn(msg):
    warnings.append(msg)
    print(f"warning: {msg}", file=sys.stderr)


def esc(s):
    return html.escape(s, quote=True)


def tpl(name):
    return Template((TEMPLATES / name).read_text(encoding="utf-8"))


def load_channel():
    for _ in range(5):
        try:
            return json.loads(CHANNEL_DATA.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            time.sleep(2)
    raise SystemExit(f"could not parse {CHANNEL_DATA}")


def pacific_date(iso):
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(PACIFIC)
    return dt


def fmt_date(dt):
    return f"{dt.strftime('%b')} {dt.day}, {dt.year}"


def fmt_duration(s):
    h, rem = divmod(int(s), 3600)
    m = round(rem / 60)
    if m == 60:
        h, m = h + 1, 0
    if h:
        return f"{h} hr {m} min" if m else f"{h} hr"
    return f"{max(m, 1)} min"


def fmt_clock(s):
    h, rem = divmod(int(s), 3600)
    m, sec = divmod(rem, 60)
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"


def iso_duration(s):
    h, rem = divmod(int(s), 3600)
    m, sec = divmod(rem, 60)
    return f"PT{h}H{m}M{sec}S" if h else f"PT{m}M{sec}S"


def to_seconds(stamp):
    secs = 0
    for part in stamp.split(":"):
        secs = secs * 60 + int(part)
    return secs


def clean_text(s):
    s = OLD_NAME.sub("Underpod", s)
    s = SURNAMES.sub(r"\1", s)
    s = URL.sub(lambda m: "" if PRIVATE_BITS.search(m.group(0)) else m.group(0), s)
    sentences = re.split(r"(?<=[.!?])\s+", s.strip())
    kept = [x for x in sentences if x and not EMPLOYERS.search(x) and not PRIVATE_BITS.search(x)]
    out = " ".join(kept).strip()
    out = re.sub(r"\s{2,}", " ", out)
    out = re.sub(r":\s*$", "", out)
    return out


def blocked_title(title):
    return bool(EMPLOYERS.search(title) or PRIVATE_BITS.search(title))


def linkify(text):
    parts = []
    last = 0
    for m in URL.finditer(text):
        parts.append(esc(text[last:m.start()]))
        u = m.group(0)
        label = re.sub(r"^https?://(www\.)?", "", u).rstrip("/")
        parts.append(f'<a href="{esc(u)}" rel="noopener" target="_blank">{esc(label)}</a>')
        last = m.end()
    parts.append(esc(text[last:]))
    return "".join(parts)


def section(text, heading_re):
    m = re.search(heading_re + r"[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def youtube_block(sheet_text):
    sec = section(sheet_text, r"^## YouTube description")
    m = re.search(r"^```[^\n]*\n(.*?)^```", sec, re.S | re.M)
    return m.group(1) if m else ""


def parse_description(body):
    lines = [l.rstrip() for l in body.split("\n")]
    summary, chapters, glossary = [], [], []
    mode = "summary"
    for raw in lines:
        line = raw.strip()
        if not line:
            if mode == "glossary" and glossary:
                mode = "after"
            continue
        ts = TIMESTAMP_LINE.match(line)
        if ts:
            chapters.append((to_seconds(ts.group(1)), ts.group(2).strip()))
            mode = "after"
            continue
        if GLOSSARY_LABEL.match(line):
            mode = "glossary"
            continue
        if mode == "glossary":
            entry = re.sub(r"^[•\-*]\s*", "", line)
            m = re.match(r"^(.+?)\s+[—–-]\s+(.+)$", entry) or re.match(r"^([^:]{1,60}):\s+(.+)$", entry)
            if m:
                glossary.append((m.group(1).strip(), m.group(2).strip()))
            continue
        if mode == "summary":
            if SECTION_LABEL.match(line) or DROP_LINE.match(line):
                continue
            summary.append(line)
    summary = [p for p in (LEADING_SYMBOLS.sub("", clean_text(p)) for p in summary) if p]
    chapters = [(t, c) for t, c in ((t, clean_text(c)) for t, c in chapters) if c]
    glossary = [(clean_text(k), clean_text(v)) for k, v in glossary]
    glossary = [(k, v) for k, v in glossary if k and v]
    return summary, chapters, glossary


def episode_numbers():
    nums = []
    for p in EPISODES_DIR.iterdir():
        m = re.fullmatch(r"ep(\d+)", p.name)
        if m and (p / "segment-times.md").exists():
            nums.append(int(m.group(1)))
    return sorted(nums)


def load_episodes(videos):
    episodes = []
    for n in episode_numbers():
        sheet = (EPISODES_DIR / f"ep{n}" / "segment-times.md").read_text(encoding="utf-8")
        ids = YT_ID.findall(section(sheet, r"^## Episode video")) or YT_ID.findall(sheet)
        vid = next((i for i in ids if i in videos and not videos[i].get("is_short")), None)
        if not vid:
            warn(f"ep{n}: no long-form video id from segment-times.md is in channel-data.json ({ids[:3]})")
            continue
        v = videos[vid]
        if v.get("privacyStatus") != "public":
            warn(f"ep{n}: {vid} is {v.get('privacyStatus')}, skipped")
            continue
        if blocked_title(v["title"]):
            warn(f"ep{n}: live title names a blocked term, skipped: {v['title']}")
            continue
        desc_file = EPISODES_DIR / f"ep{n}" / "description.txt"
        body = desc_file.read_text(encoding="utf-8") if desc_file.exists() else youtube_block(sheet)
        summary, chapters, glossary = parse_description(body)
        if not summary:
            warn(f"ep{n}: no description prose found")
        if not chapters:
            warn(f"ep{n}: no chapters found")
        dt = pacific_date(v["publishedAt"])
        episodes.append({
            "num": n,
            "id": vid,
            "title": v["title"],
            "published": dt,
            "published_iso": v["publishedAt"],
            "duration_s": v.get("duration_s") or 0,
            "summary": summary,
            "chapters": chapters,
            "glossary": glossary,
        })
    episodes.sort(key=lambda e: e["num"], reverse=True)
    return episodes


def table_cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def load_explains(videos, episodes_by_num):
    copy = json.loads((EPISODES_DIR / "standalones-copy.json").read_text(encoding="utf-8"))
    copy_by_idx = {}
    for name, item in copy.items():
        m = re.match(r"(\d+)-", name)
        if m:
            copy_by_idx[int(m.group(1))] = item
    items = []
    for line in (EPISODES_DIR / "standalones.md").read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\|\s*\d{4}-\d{2}-\d{2}\s*\|", line):
            continue
        cells = table_cells(line)
        if len(cells) < 4 or not cells[1].isdigit():
            continue
        ids = YT_ID.findall(cells[3])
        if not ids:
            continue
        vid = ids[0]
        v = videos.get(vid)
        if not v or v.get("privacyStatus") != "public" or v.get("is_short"):
            continue
        if blocked_title(v["title"]):
            warn(f"explainer {vid} title names a blocked term, skipped")
            continue
        meta = copy_by_idx.get(int(cells[1]), {})
        parent = meta.get("ep")
        items.append({
            "idx": int(cells[1]),
            "id": vid,
            "title": v["title"],
            "published": pacific_date(v["publishedAt"]),
            "duration_s": v.get("duration_s") or 0,
            "blurb": clean_text(meta.get("answer", "")),
            "parent": parent if parent in episodes_by_num else None,
        })
    items.sort(key=lambda x: x["published"], reverse=True)
    return items


def load_shorts(videos, episodes_by_num):
    shorts = []
    for line in (EPISODES_DIR / "shorts-library.md").read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        cells = table_cells(line)
        ids = YT_ID.findall(line)
        if len(cells) < 7 or not ids:
            continue
        v = videos.get(ids[0])
        if not v or v.get("privacyStatus") != "public" or not v.get("is_short"):
            continue
        if blocked_title(v["title"]):
            continue
        ep = int(cells[2]) if cells[2].isdigit() else None
        shorts.append({"id": ids[0], "title": v["title"], "ep": ep if ep in episodes_by_num else None})
        if len(shorts) == TOP_SHORTS:
            break
    return shorts


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "underpod-site-build/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            if r.status == 200:
                return r.read()
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError):
        return None
    return None


def cached_thumb(vid, variants, refresh):
    CACHE.mkdir(parents=True, exist_ok=True)
    for variant in variants:
        path = CACHE / f"{vid}-{variant}"
        fresh = path.exists() and (time.time() - path.stat().st_mtime) < THUMB_MAX_AGE_S
        if fresh and not refresh:
            return path, variant
    for variant in variants:
        data = fetch(f"https://i.ytimg.com/vi/{vid}/{variant}")
        if data:
            for old in CACHE.glob(f"{vid}-*"):
                old.unlink()
            path = CACHE / f"{vid}-{variant}"
            path.write_bytes(data)
            return path, variant
    for variant in variants:
        path = CACHE / f"{vid}-{variant}"
        if path.exists():
            return path, variant
    return None, None


def crop_to(im, ratio):
    w, h = im.size
    if w / h > ratio:
        nw = round(h * ratio)
        x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    nh = round(w / ratio)
    y = (h - nh) // 2
    return im.crop((0, y, w, y + nh))


def jpeg(im, width, ratio=None, quality=80):
    im = im.convert("RGB")
    if ratio:
        im = crop_to(im, ratio)
    if im.width != width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True, progressive=True)
    return buf.getvalue()


def png(im, size):
    im = im.convert("RGBA").resize((size, size), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def wide_thumbs(vid, files, refresh):
    path, variant = cached_thumb(vid, ["maxresdefault.jpg", "sddefault.jpg", "hqdefault.jpg"], refresh)
    if not path:
        warn(f"no thumbnail for {vid}")
        return None
    im = Image.open(path)
    files[f"assets/thumbs/{vid}-480.jpg"] = jpeg(im, 480, 16 / 9, quality=80)
    files[f"assets/thumbs/{vid}-1280.jpg"] = jpeg(im, 1280, 16 / 9, quality=74)
    if variant != "maxresdefault.jpg":
        warn(f"{vid}: used {variant} (no maxresdefault)")
    return {"480": f"/assets/thumbs/{vid}-480.jpg", "1280": f"/assets/thumbs/{vid}-1280.jpg"}


def tall_thumb(vid, files, refresh):
    path, variant = cached_thumb(vid, ["oar2.jpg", "maxresdefault.jpg", "hqdefault.jpg"], refresh)
    if not path:
        warn(f"no thumbnail for short {vid}")
        return None
    files[f"assets/shorts/{vid}.jpg"] = jpeg(Image.open(path), 360, 9 / 16, quality=78)
    return f"/assets/shorts/{vid}.jpg"


def hosts_image(files):
    cream = (255, 231, 158)
    cluster = MEDIA_FACES / "cluster_cut.png"
    if cluster.exists():
        im = Image.open(cluster).convert("RGBA")
        flat = Image.new("RGB", im.size, cream)
        flat.paste(im, (0, 0), im)
    else:
        warn(f"{cluster} missing, hosts photo falls back to the banner crop")
        flat = Image.open(BRAND / "banner-2560.png").convert("RGB").crop((1476, 560, 2150, 923))
    width = min(flat.width, 1280)
    data = jpeg(flat, width, quality=86)
    files["assets/brand/hosts.jpg"] = data
    return Image.open(io.BytesIO(data)).size


def brand_assets(files):
    logo = Image.open(BRAND / "logo-480.png")
    files["assets/brand/logo-240.png"] = png(logo, 240)
    files["assets/brand/logo-96.png"] = png(logo, 96)
    profile = Image.open(BRAND / "profile-1024.png")
    files["assets/brand/favicon-32.png"] = png(logo, 32)
    files["assets/brand/apple-touch-icon.png"] = png(profile, 180)
    buf = io.BytesIO()
    logo.convert("RGBA").save(buf, "ICO", sizes=[(16, 16), (32, 32), (48, 48)])
    files["favicon.ico"] = buf.getvalue()
    banner = Image.open(BRAND / "banner-2560.png").convert("RGB")
    files["assets/brand/og.jpg"] = jpeg(banner.crop((430, 330, 2238, 1279)), 1200, 1200 / 630, quality=84)
    return hosts_image(files)


def static_assets(files):
    for p in sorted(STATIC.rglob("*")):
        if p.is_file():
            files[f"assets/{p.relative_to(STATIC).as_posix()}"] = p.read_bytes()


def asset_version():
    h = hashlib.sha256()
    for p in sorted(STATIC.rglob("*")):
        if p.is_file():
            h.update(p.read_bytes())
    return h.hexdigest()[:10]


def wordmark_svg():
    return (
        '<svg class="wordmark-svg" viewBox="0 -2 628 78" aria-hidden="true" focusable="false">'
        '<text x="0" y="74" textLength="627" lengthAdjust="spacingAndGlyphs">UNDERPOD</text></svg>'
    )


def link_items(links, indent="          "):
    return "\n".join(f'{indent}<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in links)


def listen_links(rss):
    links = [("YouTube", YOUTUBE_CHANNEL), ("Spotify", SPOTIFY), ("TikTok", TIKTOK)]
    if rss:
        links.append(("Podcast RSS", rss))
    return links


def find_rss():
    pat = re.compile(r"https://anchor\.fm/s/[A-Za-z0-9]+/podcast/rss")
    for p in [REPO / ".claude" / "skills" / "podcast-video-edit" / "SKILL.md", REPO / "README.md", REPO / "CLAUDE.md"]:
        if p.exists():
            m = pat.search(p.read_text(encoding="utf-8"))
            if m:
                return m.group(0)
    return None


def yt_watch(vid, t=None):
    return f"https://www.youtube.com/watch?v={vid}" + (f"&t={t}s" if t else "")


def page(base, ctx, *, title, description, path, body, og_image=None, og_type="website", body_class="", nav=None):
    og_image = og_image or ("/assets/brand/og.jpg", 1200, 630)
    return base.substitute(
        ctx,
        title=esc(title),
        og_title=esc(title),
        description=esc(description),
        canonical=esc(BASE_URL + path),
        og_image=esc(BASE_URL + og_image[0]),
        og_image_w=og_image[1],
        og_image_h=og_image[2],
        og_type=og_type,
        body=body,
        body_class=body_class,
        nav_episodes=' aria-current="page"' if nav == "episodes" else "",
        nav_explains=' aria-current="page"' if nav == "explains" else "",
    )


def ep_href(ep):
    return f"/episodes/{ep['num']}/"


def ep_meta(ep):
    return f"{fmt_date(ep['published'])} · {fmt_duration(ep['duration_s'])}"


def first_sentences(paras, limit=260):
    text = " ".join(paras)
    if len(text) <= limit:
        return text
    cut = text[:limit]
    stop = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    if stop > 80:
        return cut[:stop + 1]
    return cut[:cut.rfind(" ")].rstrip(",;:") + "…"


def stats_html(ep, indent="          "):
    stats = [(fmt_clock(ep["duration_s"]), "Runtime")]
    if ep["chapters"]:
        stats.append((str(len(ep["chapters"])), "Chapters"))
    stats.append((ep["published"].strftime("%m.%d.%y"), "Aired"))
    return "\n".join(
        f'{indent}<span class="stat"><span class="stat-v">{esc(v)}</span><span class="stat-k">{esc(k)}</span></span>' for v, k in stats
    )


def player_html(ep, thumbs, eager=False):
    return tpl("partials/player.html").substitute(
        id=ep["id"],
        yt=esc(yt_watch(ep["id"])),
        title_attr=esc(ep["title"]),
        thumb_480=thumbs["480"],
        thumb_1280=thumbs["1280"],
        loading='fetchpriority="high"' if eager else 'loading="lazy"',
    ).rstrip("\n")


def card_html(ep, thumbs):
    return tpl("partials/card.html").substitute(
        href=ep_href(ep),
        thumb_480=thumbs["480"],
        thumb_1280=thumbs["1280"],
        num=ep["num"],
        duration=fmt_clock(ep["duration_s"]),
        title=esc(ep["title"]),
        meta=esc(fmt_date(ep["published"])),
    ).rstrip("\n")


def bits_html(episodes_by_num, explains):
    clone_eps = [n for n in (4, 5, 6) if n in episodes_by_num]
    perp_rows = [
        ("Picked by", "An AI"),
        ("Reads", "Our show notes"),
        ("Money", "Ours. Not much"),
        ("Leverage", "Too much"),
        ("Settles", "Before the outro"),
    ]
    rows = "\n".join(
        f'          <div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in perp_rows
    )
    out = [
        '      <article class="bit bit-perp">\n'
        '        <p class="lt"><span class="lt-k">Live, every episode</span><span class="lt-t">Perp of Fortune</span></p>\n'
        f'        <dl class="dash">\n{rows}\n        </dl>\n'
        f'        <p class="bit-link"><a href="{PERP_REPO}" rel="noopener" target="_blank">Read the code</a></p>\n'
        "      </article>",
        '      <article class="bit">\n'
        '        <p class="lt"><span class="lt-k">Evergreen</span><span class="lt-t">Underpod Explains</span></p>\n'
        "        <p>One question. One answer. About ten minutes, cut from the show so you can skip the banter.</p>\n"
        f'        <p class="bit-count"><span class="stat"><span class="stat-v">{len(explains)}</span><span class="stat-k">Explainers</span></span></p>\n'
        '        <p class="bit-link"><a href="/explains/">Browse them</a></p>\n'
        "      </article>",
    ]
    if clone_eps:
        links = " ".join(f'<a class="chip" href="/episodes/{n}/">Ep {n}</a>' for n in clone_eps)
        out.append(
            '      <article class="bit">\n'
            '        <p class="lt"><span class="lt-k">Synthetic</span><span class="lt-t">The AI clones</span></p>\n'
            "        <p>We fed the show to an AI and cloned ourselves. The clones hosted a segment. They sounded more confident than we do.</p>\n"
            f'        <p class="bit-link">{links}</p>\n'
            "      </article>"
        )
    return "\n".join(out)


def hosts_html():
    hosts = [
        ("Jackson", "Emcee. Builds with AI. The Korea markets expert, on this podcast."),
        ("Chris", "Stablecoins and DEXs. Follows the liquidity. More of a spot guy."),
        ("Tyler", "Bitcoin and Lightning. Amateur Bitcoin appreciator. Resident hater."),
    ]
    return "\n".join(
        f'        <li class="lt host"><span class="lt-k">Host</span><span class="lt-t">{esc(n)}</span><span class="lt-d">{esc(b)}</span></li>'
        for n, b in hosts
    )


def chapters_html(ep):
    if not ep["chapters"]:
        return ""
    items = []
    for t, label in ep["chapters"]:
        items.append(
            f'            <li><a href="{esc(yt_watch(ep["id"], t))}" data-seek="{t}" rel="noopener" target="_blank">'
            f'<span class="ts">{fmt_clock(t)}</span><span class="ch">{esc(label)}</span></a></li>'
        )
    return (
        '        <section class="chapters" aria-labelledby="chapters-h">\n'
        '          <h2 class="lt" id="chapters-h"><span class="lt-k">Jump to</span><span class="lt-t">Chapters</span></h2>\n'
        '          <ol>\n' + "\n".join(items) + "\n          </ol>\n        </section>"
    )


def glossary_html(ep):
    if not ep["glossary"]:
        return ""
    rows = "\n".join(
        f"            <div><dt>{esc(k)}</dt><dd>{linkify(v)}</dd></div>" for k, v in ep["glossary"]
    )
    return (
        '        <section class="glossary" aria-labelledby="glossary-h">\n'
        '          <h2 class="lt" id="glossary-h"><span class="lt-k">In case you asked</span><span class="lt-t">Glossary</span></h2>\n'
        f"          <dl>\n{rows}\n          </dl>\n        </section>"
    )


def pager_html(ep, episodes_by_num):
    nums = sorted(episodes_by_num)
    i = nums.index(ep["num"])
    parts = []
    if i > 0:
        p = episodes_by_num[nums[i - 1]]
        parts.append(
            f'      <a class="pager-link pager-prev" href="{ep_href(p)}"><span class="pager-num" aria-hidden="true">{p["num"]}</span>'
            f'<span class="pager-text"><span class="lt-k">Previous</span><span class="pager-title">{esc(p["title"])}</span></span></a>'
        )
    else:
        parts.append('      <span class="pager-empty"></span>')
    if i < len(nums) - 1:
        n = episodes_by_num[nums[i + 1]]
        parts.append(
            f'      <a class="pager-link pager-next" href="{ep_href(n)}"><span class="pager-num" aria-hidden="true">{n["num"]}</span>'
            f'<span class="pager-text"><span class="lt-k">Next</span><span class="pager-title">{esc(n["title"])}</span></span></a>'
        )
    return "\n".join(parts)


def ep_description(ep):
    text = first_sentences(ep["summary"], 155) if ep["summary"] else ""
    return f"Underpod Ep {ep['num']}. {text}".strip()


def build(out_dir, refresh):
    channel = load_channel()
    videos = {v["id"]: v for v in channel["videos"]}
    episodes = load_episodes(videos)
    if not episodes:
        raise SystemExit("no episodes found")
    by_num = {e["num"]: e for e in episodes}
    explains = load_explains(videos, by_num)
    shorts = load_shorts(videos, by_num)
    rss = find_rss()
    files = {}
    hosts_w, hosts_h = brand_assets(files)
    static_assets(files)
    thumbs = {}
    for e in episodes:
        thumbs[e["id"]] = wide_thumbs(e["id"], files, refresh)
    for x in explains:
        thumbs[x["id"]] = wide_thumbs(x["id"], files, refresh)
    placeholder = {"480": "/assets/brand/og.jpg", "1280": "/assets/brand/og.jpg"}
    for k, v in thumbs.items():
        if not v:
            thumbs[k] = placeholder
    short_thumbs = {s["id"]: tall_thumb(s["id"], files, refresh) for s in shorts}
    shorts = [s for s in shorts if short_thumbs[s["id"]]]

    base = tpl("base.html")
    ctx = {
        "asset_version": asset_version(),
        "youtube_channel": YOUTUBE_CHANNEL,
        "listen_links": link_items(listen_links(rss)),
        "code_links": link_items([("perp-of-fortune", PERP_REPO), ("underpod-bench", BENCH_REPO)]),
        "rss_url": esc(rss or YOUTUBE_CHANNEL),
    }
    latest = episodes[0]
    site_desc = "Underpod is a weekly podcast on AI, Bitcoin and stablecoins with Jackson, Chris and Tyler. Full episodes, chapters and shorts."

    hero_buttons = [("btn btn-gold", "YouTube", YOUTUBE_CHANNEL), ("btn btn-line", "Spotify", SPOTIFY), ("btn btn-line", "TikTok", TIKTOK)]
    if rss:
        hero_buttons.append(("btn btn-line", "RSS", rss))
    hero_html = "\n".join(
        f'          <a class="{c}" href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a>' for c, t, u in hero_buttons
    )
    ticker_words = [
        "AI", "Bitcoin", "Stablecoins", "An AI picks the perp", "Not financial advice",
        "New episodes weekly", "Lightning", "Agents", "Self-custody", "Open models",
    ]
    ticker = "".join(f"<span>{esc(w)}</span>" for w in ticker_words * 2)
    shorts_html = "\n".join(
        tpl("partials/short.html").substitute(
            href=esc(f"https://www.youtube.com/shorts/{s['id']}"),
            thumb=short_thumbs[s["id"]],
            title=esc(s["title"]),
            ep_line=f'<span class="short-ep">Ep {s["ep"]}</span>' if s["ep"] else "",
        ).rstrip("\n")
        for s in shorts
    )
    home_body = tpl("home.html").substitute(
        wordmark=wordmark_svg(),
        hero_buttons=hero_html,
        ticker=ticker,
        latest_player=player_html(latest, thumbs[latest["id"]], eager=True),
        latest_num=latest["num"],
        latest_date=esc(fmt_date(latest["published"])),
        latest_href=ep_href(latest),
        latest_title=esc(latest["title"]),
        latest_stats=stats_html(latest),
        latest_summary=esc(first_sentences(latest["summary"], 300)),
        latest_yt=esc(yt_watch(latest["id"])),
        episode_count=len(episodes),
        recent_cards="\n".join(card_html(e, thumbs[e["id"]]) for e in episodes[1:1 + RECENT_CARDS]),
        bits=bits_html(by_num, explains),
        hosts=hosts_html(),
        hosts_w=hosts_w,
        hosts_h=hosts_h,
        tiktok=TIKTOK,
        shorts=shorts_html,
    )
    pages = {}
    pages["index.html"] = page(base, ctx, title="Underpod: AI, Bitcoin and Stablecoins podcast", description=site_desc,
                               path="/", body=home_body, body_class="home")

    rows = []
    for e in episodes:
        rows.append(tpl("partials/row.html").substitute(
            search=esc(" ".join([str(e["num"]), e["title"], " ".join(c for _, c in e["chapters"])]).lower()),
            href=ep_href(e),
            num=e["num"],
            thumb_480=thumbs[e["id"]]["480"],
            title=esc(e["title"]),
            meta=esc(ep_meta(e)),
            summary=esc(first_sentences(e["summary"], 180)),
        ).rstrip("\n"))
    pages["episodes/index.html"] = page(
        base, ctx, title="All episodes | Underpod", path="/episodes/",
        description=f"All {len(episodes)} Underpod episodes on AI, Bitcoin and stablecoins, newest first.",
        body=tpl("episodes.html").substitute(count=len(episodes), rows="\n".join(rows)), nav="episodes")

    for e in episodes:
        summary = "\n".join(f"          <p>{linkify(p)}</p>" for p in e["summary"]) or "          <p>Full episode on YouTube.</p>"
        body = tpl("episode.html").substitute(
            num=e["num"],
            date=esc(fmt_date(e["published"])),
            title=esc(e["title"]),
            stats=stats_html(e),
            player=player_html(e, thumbs[e["id"]], eager=True),
            yt=esc(yt_watch(e["id"])),
            summary=summary,
            glossary=glossary_html(e),
            chapters=chapters_html(e),
            pager=pager_html(e, by_num),
        )
        pages[f"episodes/{e['num']}/index.html"] = page(
            base, ctx, title=f"Ep {e['num']}: {e['title']} | Underpod", path=ep_href(e),
            description=ep_description(e), body=body, og_type="video.episode", nav="episodes",
            og_image=(thumbs[e["id"]]["1280"], 1280, 720))

    explain_cards = []
    for x in explains:
        parent = ""
        if x["parent"]:
            p = by_num[x["parent"]]
            parent = f'<a class="card-parent" href="{ep_href(p)}">Cut from Ep {p["num"]}</a>'
        explain_cards.append(tpl("partials/explain.html").substitute(
            yt=esc(yt_watch(x["id"])),
            thumb_480=thumbs[x["id"]]["480"],
            thumb_1280=thumbs[x["id"]]["1280"],
            duration=fmt_clock(x["duration_s"]),
            title=esc(x["title"]),
            blurb=esc(x["blurb"]),
            parent=parent,
        ).rstrip("\n"))
    pages["explains/index.html"] = page(
        base, ctx, title="Underpod Explains", path="/explains/",
        description="Evergreen Underpod explainers on Bitcoin, AI and stablecoins. One question per video.",
        body=tpl("explains.html").substitute(cards="\n".join(explain_cards)), nav="explains")

    pages["404.html"] = page(
        base, ctx, title="Page not found | Underpod", path="/404.html",
        description="That page does not exist.",
        body=tpl("404.html").substitute(latest_href=ep_href(latest)), body_class="notfound-page")

    for path, text in pages.items():
        files[path] = text.encode("utf-8")

    urls = [("/", latest["published_iso"][:10]), ("/episodes/", latest["published_iso"][:10])]
    if explains:
        urls.append(("/explains/", max(x["published"] for x in explains).astimezone(timezone.utc).strftime("%Y-%m-%d")))
    urls += [(ep_href(e), e["published_iso"][:10]) for e in sorted(episodes, key=lambda e: e["num"])]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{BASE_URL}{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls]
    sitemap.append("</urlset>")
    files["sitemap.xml"] = ("\n".join(sitemap) + "\n").encode("utf-8")
    files["robots.txt"] = f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n".encode("utf-8")
    files[".nojekyll"] = b""

    write_tree(out_dir, files)
    total = sum(len(b) for b in files.values())
    print(f"episodes: {len(episodes)}  explainers: {len(explains)}  shorts: {len(shorts)}")
    print(f"pages: {len(pages)}  files: {len(files)}  size: {total / 1e6:.2f} MB  -> {out_dir}")
    if warnings:
        print(f"{len(warnings)} warning(s)")


def write_tree(out_dir, files):
    out_dir.mkdir(parents=True, exist_ok=True)
    wanted = {out_dir / p for p in files}
    for p in sorted(out_dir.rglob("*"), reverse=True):
        rel = p.relative_to(out_dir)
        if rel.parts[0] in PRESERVE:
            continue
        if p.is_file() and p not in wanted:
            p.unlink()
        elif p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    for rel, data in files.items():
        p = out_dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_bytes() != data:
            p.write_bytes(data)


def main():
    ap = argparse.ArgumentParser(description="Build the Underpod static site.")
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--refresh-thumbs", action="store_true", help="re-download every YouTube thumbnail")
    args = ap.parse_args()
    out = args.out_dir.resolve()
    if out == REPO or REPO in out.parents:
        raise SystemExit("output dir must be outside the pod repo")
    build(out, args.refresh_thumbs)


if __name__ == "__main__":
    main()
