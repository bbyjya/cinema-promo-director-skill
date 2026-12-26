#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fetch royalty-free studio music candidates from Mixkit across 4 cinematic act moods."""
import argparse
import json
import os
import re
import urllib.request

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    ),
}

DEFAULT_CATEGORIES = {
    "act1_suspense_scifi": "https://mixkit.co/free-stock-music/sci-fi/",
    "act2_cyberpunk_futuristic": "https://mixkit.co/free-stock-music/futuristic/",
    "act2_aggressive": "https://mixkit.co/free-stock-music/mood/aggressive/",
    "act3_tech_electronic": "https://mixkit.co/free-stock-music/tag/technology/",
    "act4_epic_cinematic": "https://mixkit.co/free-stock-music/cinematic/",
}


def fetch_text(url: str, timeout: int = 25) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def parse_mixkit_tracks(url: str) -> list[dict]:
    html = fetch_text(url)
    tracks = []
    seen = set()
    for match in re.finditer(r"https://assets\.mixkit\.co/music/(\d+)/\1\.mp3", html):
        tid = match.group(1)
        if tid in seen:
            continue
        seen.add(tid)
        start = max(0, match.start() - 1200)
        end = min(len(html), match.end() + 1200)
        chunk = html[start:end]
        tm = re.search(r"item-grid-card__title[^>]*>\s*([^<]+?)\s*<", chunk)
        title = tm.group(1).strip() if tm else f"Track {tid}"
        tracks.append({"id": tid, "title": title, "url": match.group(0)})
    return tracks


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Download royalty-free Mixkit studio track candidates for 4-act film scoring."
    )
    parser.add_argument("--out-dir", required=True, help="Directory to save candidate MP3s")
    parser.add_argument(
        "--per-category",
        type=int,
        default=3,
        help="Number of tracks to download per category (default: 3)",
    )
    parser.add_argument(
        "--list-only",
        action="store_true",
        help="Only scrape and save catalog JSON without downloading MP3 files",
    )
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    catalog = {}
    to_download = {}

    for cat, url in DEFAULT_CATEGORIES.items():
        try:
            tracks = parse_mixkit_tracks(url)
            catalog[cat] = tracks[:12]
            print(f"=== {cat} ({len(tracks)} found) ===")
            for tr in tracks[: args.per_category]:
                print(f"  [{tr['id']}] {tr['title']} -> {tr['url']}")
                to_download[tr["id"]] = tr
        except Exception as exc:
            print(f"[{cat}] ERROR: {exc}")

    meta_path = os.path.join(args.out_dir, "mixkit_candidates.json")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)
    print(f"Saved catalog: {meta_path}")

    if args.list_only:
        return

    print(f"\nDownloading {len(to_download)} candidate tracks...")
    for tid, info in to_download.items():
        dst = os.path.join(args.out_dir, f"mixkit_{tid}.mp3")
        if not os.path.exists(dst) or os.path.getsize(dst) < 10000:
            req = urllib.request.Request(info["url"], headers=HEADERS)
            with urllib.request.urlopen(req, timeout=35) as resp:
                data = resp.read()
            with open(dst, "wb") as f:
                f.write(data)
        print(f"  [OK] {os.path.basename(dst)} ({os.path.getsize(dst) / 1024:.0f} KB) - {info['title']}")


if __name__ == "__main__":
    main()
