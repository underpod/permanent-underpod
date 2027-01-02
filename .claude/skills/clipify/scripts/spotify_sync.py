#!/usr/bin/env python3
"""Conform Spotify episodes to the live YouTube copy: title, description, video
thumbnail and square episode art.

YouTube is the source of truth. For each episode this reads the live YouTube title,
description and thumbnail, rewrites the description in Spotify's format (hook
paragraphs, perp line, `00:MM:SS` chapters, bulleted glossary, follow line,
disclaimer last), builds a 3000x3000 episode art from the thumbnail, and saves all
four through the Spotify for Creators episode form with Playwright.

usage:
  ~/.config/clipify-tiktok/.venv/bin/python spotify_sync.py plan 30 [29 ...]
      writes media/spotify-art/epN.jpg and media/spotify-art/plan.json; no browser
  ~/.config/clipify-tiktok/.venv/bin/python spotify_sync.py apply 30 [29 ...]
      opens the cloned Chrome profile headful and saves each episode
  ~/.config/clipify-tiktok/.venv/bin/python spotify_sync.py login
      opens the profile on the Creators login page and waits for a human to sign in

Episode -> YouTube id comes from analytics/episode-daily.json, so run the
channel-analytics pull first. YouTube reads use the analytics token. The Spotify
session lives in the same cloned profile as TikTok (~/.config/clipify-tiktok/chrome-profile).
The public RSS feed lags the dashboard by hours; verify in the dashboard.
"""
import html
import json
import os
import random
import re
import sys
import time
import urllib.request

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
SHOW = "033ysVKHRxNZxpDoWtmM8D"
PROFILE = os.path.expanduser("~/.config/clipify-tiktok/chrome-profile")
ART_DIR = os.path.join(REPO, "media", "spotify-art")
PLAN = os.path.join(ART_DIR, "plan.json")
DASHBOARD = "https://creators.spotify.com/pod/dashboard/episodes"
FOLLOW = "🔔 Follow Underpod for weekly conversations on AI, Bitcoin, and stablecoins."
DEFAULT_DISCLAIMER = ("Disclaimers: Our opinions are our own and do not represent our employers. "
                      "This is not financial advice.")
DESCRIPTION_LIMIT = 3950
TIMESTAMP = re.compile(r"^(?:(\d+):)?(\d{1,2}):(\d{2})\s+(.*)$")
BG, GOLD, WHITE, SIDE = (14, 14, 19), (255, 210, 74), (255, 255, 255), 3000
FONT_DIR = "/System/Library/Fonts/Supplemental"


def episode_video_ids():
    daily = json.load(open(os.path.join(REPO, "analytics", "episode-daily.json")))
    return {int(k[2:]): v["id"] for k, v in daily.items()}


def youtube_snippets(video_ids):
    sys.path.insert(0, os.path.join(REPO, ".claude", "skills", "channel-analytics", "scripts"))
    import yt_pull
    from googleapiclient.discovery import build
    yt = build("youtube", "v3", credentials=yt_pull.get_creds())
    items = yt.videos().list(part="snippet", id=",".join(video_ids), maxResults=50).execute()["items"]
    return {i["id"]: i["snippet"] for i in items}


def spotify_description(youtube_description):
    hooks, chapters, glossary, perp, disclaimers = [], [], [], [], []
    next_week, mode = "", "hook"
    for raw in youtube_description.replace("\r", "").replace("×", "x").split("\n"):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        low = line.lower()
        stamp = TIMESTAMP.match(line)
        if stamp:
            h, m, s, label = stamp.groups()
            total = int(h or 0) * 3600 + int(m) * 60 + int(s)
            chapters.append(f"{total // 3600:02d}:{total % 3600 // 60:02d}:{total % 60:02d} {label}")
            mode = "chapters"
        elif "on the agenda" in low or (len(line) < 24 and ("chapters" in low or "timestamps" in low)):
            mode = "chapters"
        elif line.startswith("📌"):
            hooks.append(line)
        elif low.startswith("glossary") or low.startswith("📖") or ("glossary" in low and len(line) < 40):
            mode = "glossary"
            inline = re.sub(r"^(📖\s*)?glossary\s*[—:-]?\s*", "", line, flags=re.I)
            if inline and len(line) >= 40:
                glossary.append("• " + inline)
        elif line.startswith("🎲"):
            perp.append(line)
        elif low.startswith("disclaimer") or "our employers" in low:
            disclaimers.append(line)
        elif line.startswith("🔔"):
            found = re.search(r"next week:?\s*(.*)$", line, re.I)
            next_week = f" Next week: {found.group(1)}" if found and found.group(1) else ""
        elif mode == "glossary" and (line[0] in "•-*" or "—" in line or ":" in line):
            glossary.append("• " + line.lstrip("•-* ").strip())
        elif mode == "hook":
            hooks.append(line)

    def render(with_glossary):
        blocks = [[h] for h in hooks] + ([perp] if perp else [])
        if chapters:
            blocks += [["🔥 Chapters"], chapters]
        if glossary and with_glossary:
            blocks += [["📖 Glossary"], glossary]
        blocks += [[FOLLOW + next_week], disclaimers or [DEFAULT_DISCLAIMER]]
        return "\n\n".join("\n".join(b) for b in blocks)

    text = render(True)
    return text if len(text) <= DESCRIPTION_LIMIT else render(False)


def description_html(text):
    out = []
    for block in text.split("\n\n"):
        out += [f"<p>{html.escape(line, quote=False)}</p>" for line in block.split("\n")] + ["<p><br></p>"]
    return "".join(out[:-1])


def thumbnail_path(video_id):
    path = os.path.join(ART_DIR, f"{video_id}-thumb.jpg")
    if not os.path.exists(path):
        for name in ("maxresdefault", "hqdefault"):
            try:
                urllib.request.urlretrieve(f"https://i.ytimg.com/vi/{video_id}/{name}.jpg", path)
                break
            except Exception:
                continue
    return path


def build_art(number, video_id):
    from PIL import Image, ImageDraw, ImageFont
    black = lambda size: ImageFont.truetype(f"{FONT_DIR}/Arial Black.ttf", size)
    bold = lambda size: ImageFont.truetype(f"{FONT_DIR}/Arial Bold.ttf", size)
    thumb = Image.open(thumbnail_path(video_id)).convert("RGB")
    height = round(SIDE * thumb.height / thumb.width)
    thumb = thumb.resize((SIDE, height), Image.LANCZOS)
    art = Image.new("RGB", (SIDE, SIDE), BG)
    top = (SIDE - height) // 2
    art.paste(thumb, (0, top))
    draw = ImageDraw.Draw(art)
    draw.rectangle([0, top - 24, SIDE, top], fill=GOLD)
    draw.rectangle([0, top + height, SIDE, top + height + 24], fill=GOLD)
    logo = Image.open(os.path.join(REPO, "brand", "logo-480.png")).convert("RGBA").resize((300, 300), Image.LANCZOS)
    art.paste(logo, (150, (top - 24 - 300) // 2), logo)
    draw.text((510, (top - 24) // 2), "UNDERPOD", font=black(230), fill=GOLD, anchor="lm")
    band = top + height + 24 + (SIDE - top - height - 24) // 2
    draw.text((150, band), f"EP {number}", font=black(330), fill=GOLD, anchor="lm")
    draw.text((SIDE - 150, band), "AI · BITCOIN · STABLECOINS", font=bold(96), fill=WHITE, anchor="rm")
    path = os.path.join(ART_DIR, f"ep{number}.jpg")
    art.save(path, quality=90)
    return path


def write_plan(numbers):
    os.makedirs(ART_DIR, exist_ok=True)
    video_ids = episode_video_ids()
    snippets = youtube_snippets([video_ids[n] for n in numbers])
    plan = json.load(open(PLAN)) if os.path.exists(PLAN) else {}
    for n in numbers:
        snippet = snippets[video_ids[n]]
        plan[str(n)] = {
            "video_id": video_ids[n],
            "title": snippet["title"],
            "description": spotify_description(snippet["description"]),
            "thumbnail": thumbnail_path(video_ids[n]),
            "art": build_art(n, video_ids[n]),
        }
        print(f"ep {n}: {snippet['title']} ({len(plan[str(n)]['description'])} chars)")
    json.dump(plan, open(PLAN, "w"), indent=1, ensure_ascii=False)
    return plan


def open_context(pw):
    return pw.chromium.launch_persistent_context(
        PROFILE, channel="chrome", headless=False,
        args=["--disable-blink-features=AutomationControlled"],
        ignore_default_args=["--use-mock-keychain"],
        viewport={"width": 1400, "height": 1000})


def dismiss_cookies(page):
    try:
        page.click("#onetrust-reject-all-handler", timeout=1500)
    except Exception:
        pass


def spotify_episode_ids(page):
    page.goto(DASHBOARD, wait_until="domcontentloaded")
    page.wait_for_selector("a[href*='/details']", timeout=40000)
    time.sleep(3)
    dismiss_cookies(page)
    found = {}
    while True:
        rows = page.eval_on_selector_all(
            "a[href*='/details']",
            "els => els.map(e => [e.getAttribute('href').split('/episode/')[1].split('/')[0], e.innerText.trim()])")
        before = len(found)
        for episode_id, title in rows:
            found.setdefault(episode_id, title)
        more = page.locator("button[aria-label='Load the next page of episodes']")
        if len(found) == before or not more.count() or not more.is_enabled():
            return found
        more.click()
        time.sleep(5)


def save_episode(page, number, episode_id, entry):
    page.goto(f"https://creators.spotify.com/pod/show/{SHOW}/episode/{episode_id}/details",
              wait_until="domcontentloaded")
    page.wait_for_selector("#title-input", timeout=45000)
    time.sleep(5)
    dismiss_cookies(page)
    if page.input_value("#episode-number") not in ("", str(number)):
        raise RuntimeError(f"ep {number}: form shows episode {page.input_value('#episode-number')}")
    page.fill("#title-input", entry["title"])
    page.fill("#episode-number", str(number))

    html_label = page.get_by_text("HTML", exact=True).first
    html_label.scroll_into_view_if_needed()
    box = html_label.bounding_box()
    page.mouse.click(box["x"] - 26, box["y"] + box["height"] / 2)
    time.sleep(2)
    page.locator("textarea").first.fill(description_html(entry["description"]))

    delete = page.locator("#thumbnail-list button[aria-label='Delete']")
    if delete.count():
        delete.scroll_into_view_if_needed()
        delete.click(force=True)
        time.sleep(1.5)
        page.locator("[role=dialog] button:has-text('Delete')").last.click()
        time.sleep(3)
    page.locator("#uploadAreaInput").set_input_files(entry["thumbnail"])
    time.sleep(5)
    confirm = page.locator("[role=dialog] button:has-text('Save')")
    if confirm.count():
        confirm.first.click()
        time.sleep(4)
    if not page.locator("#thumbnail-list img[alt='Uploaded thumbnail']").count():
        raise RuntimeError(f"ep {number}: thumbnail upload did not land")

    page.locator("text=Episode art").first.scroll_into_view_if_needed()
    image_inputs = page.locator("input[type=file][accept*='image']")
    image_inputs.nth(image_inputs.count() - 1).set_input_files(entry["art"])
    confirm.wait_for(timeout=20000)
    time.sleep(1.5)
    confirm.click()
    time.sleep(5)

    updates = []
    listener = lambda r: updates.append(r.url) if r.method == "POST" and "/update" in r.url else None
    page.on("request", listener)
    save = page.locator("button:has-text('Save')").first
    save.scroll_into_view_if_needed()
    for _ in range(40):
        if save.is_enabled():
            break
        time.sleep(1)
    save.click()
    time.sleep(12)
    page.remove_listener("request", listener)
    if not updates:
        raise RuntimeError(f"ep {number}: Save sent no update request")


def apply(numbers):
    from playwright.sync_api import sync_playwright
    plan = json.load(open(PLAN))
    missing = [n for n in numbers if str(n) not in plan]
    if missing:
        sys.exit(f"no plan for {missing}; run `plan` first")
    with sync_playwright() as pw:
        ctx = open_context(pw)
        page = ctx.new_page()
        page.on("dialog", lambda d: d.accept())
        ids = list(spotify_episode_ids(page))
        failed = []
        for n in numbers:
            episode_id = ids[len(ids) - n]
            try:
                save_episode(page, n, episode_id, plan[str(n)])
                print(f"ep {n}: saved", flush=True)
            except Exception as e:
                failed.append(n)
                print(f"ep {n}: FAILED {str(e)[:200]}", flush=True)
            time.sleep(random.uniform(15, 30))
        ctx.close()
    if failed:
        sys.exit(f"failed: {failed}")


def login():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        ctx = open_context(pw)
        page = ctx.new_page()
        page.goto(DASHBOARD, wait_until="domcontentloaded")
        deadline = time.time() + 1800
        while time.time() < deadline:
            time.sleep(5)
            if page.locator("a[href*='/details']").count():
                print("logged in")
                break
        else:
            print("timed out")
        ctx.close()


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("plan", "apply", "login"):
        sys.exit(__doc__)
    numbers = [int(a) for a in sys.argv[2:]]
    if sys.argv[1] == "login":
        login()
    elif sys.argv[1] == "plan":
        write_plan(numbers)
    else:
        apply(numbers)


if __name__ == "__main__":
    main()
