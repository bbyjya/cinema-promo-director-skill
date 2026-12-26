#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Scan an OpenFilm project's HTML files, subset CJK fonts for fast headless capture, and verify every asset path."""
import argparse
import glob
import os
import re
from fontTools.subset import main as subset_main


EXTRA_ASCII_PUNCT = (
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    " !@#$%^&*()-_=+[]{}|;:',.<>/?~`·—–…“”‘’《》【】（）×÷±≤≥≈°%¥²³"
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Subset CJK fonts for an OpenFilm project and verify all referenced local assets."
    )
    parser.add_argument("--project-dir", required=True, help="OpenFilm project root containing film.html")
    parser.add_argument("--bold-font", required=True, help="Source Bold .otf/.ttf font path")
    parser.add_argument("--medium-font", required=True, help="Source Medium/Regular .otf/.ttf font path")
    parser.add_argument("--bold-out", default="NotoSansSC-Bold.otf", help="Output filename under assets/fonts/")
    parser.add_argument("--medium-out", default="NotoSansSC-Medium.otf", help="Output filename under assets/fonts/")
    args = parser.parse_args()

    proj = os.path.abspath(args.project_dir)
    font_dir = os.path.join(proj, "assets", "fonts")
    os.makedirs(font_dir, exist_ok=True)

    html_files = sorted(glob.glob(os.path.join(proj, "*.html")) + glob.glob(os.path.join(proj, "shots", "*.html")))
    if not html_files:
        raise FileNotFoundError(f"No HTML files found in {proj}")

    texts = []
    refs = set()
    for hf in html_files:
        with open(hf, "r", encoding="utf-8") as f:
            content = f.read()
        texts.append(content)
        for m in re.findall(r"(?:src|url)\s*[=(]\s*['\"]?(\.\./assets/[^'\"#)?\s]+|assets/[^'\"#)?\s]+)", content):
            refs.add(m.replace("../", ""))

    chars = set("".join(texts))
    chars.update(EXTRA_ASCII_PUNCT)
    glyph_str = "".join(sorted(c for c in chars if ord(c) >= 32))
    print(f"Collected {len(glyph_str)} unique glyphs across {len(html_files)} HTML files.")

    for src_font, dst_name in ((args.bold_font, args.bold_out), (args.medium_font, args.medium_out)):
        if not os.path.exists(src_font):
            raise FileNotFoundError(f"Source font not found: {src_font}")
        dst = os.path.join(font_dir, dst_name)
        subset_main([src_font, f"--text={glyph_str}", f"--output-file={dst}", "--layout-features=*"])
        print(f"  [FONT] {dst_name}: {os.path.getsize(dst) / 1024:.1f} KB")

    missing = []
    for rel in sorted(refs):
        full = os.path.join(proj, rel.replace("/", os.sep))
        if not os.path.exists(full):
            missing.append(rel)
        else:
            print(f"  [OK] {rel} ({os.path.getsize(full) / 1024:.0f} KB)")

    if missing:
        raise FileNotFoundError(f"Missing referenced assets in project: {missing}")

    print("All fonts subsetted and all referenced OpenFilm assets verified!")


if __name__ == "__main__":
    main()
