#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inspect all video clips in a directory with ffprobe and build a visual QC contact sheet."""
import argparse
import os
import shutil
import subprocess
import tempfile
from PIL import Image, ImageDraw


def find_bin(name: str, override: str | None) -> str:
    if override and os.path.exists(override):
        return override
    found = shutil.which(name)
    if not found:
        raise FileNotFoundError(
            f"Could not locate '{name}' on PATH. Pass --{name} /path/to/{name}."
        )
    return found


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Probe MP4/MOV clips and generate a multi-timestamp QC contact sheet."
    )
    parser.add_argument("--input-dir", required=True, help="Directory containing video clips")
    parser.add_argument("--out", required=True, help="Output contact sheet image path (.jpg/.png)")
    parser.add_argument(
        "--times",
        default="0.5,2.6,5.0,7.3",
        help="Comma-separated timestamps in seconds (default: 0.5,2.6,5.0,7.3)",
    )
    parser.add_argument("--thumb-width", type=int, default=420)
    parser.add_argument("--thumb-height", type=int, default=236)
    parser.add_argument("--ffmpeg", default=None, help="Optional explicit path to ffmpeg")
    parser.add_argument("--ffprobe", default=None, help="Optional explicit path to ffprobe")
    args = parser.parse_args()

    ffmpeg = find_bin("ffmpeg", args.ffmpeg)
    ffprobe = find_bin("ffprobe", args.ffprobe)
    times = [float(x.strip()) for x in args.times.split(",") if x.strip()]

    exts = (".mp4", ".mov", ".mkv", ".webm")
    clips = sorted(
        f for f in os.listdir(args.input_dir) if f.lower().endswith(exts)
    )
    if not clips:
        raise RuntimeError(f"No video files found in {args.input_dir}")

    tw, th = args.thumb_width, args.thumb_height
    sheet = Image.new("RGB", (tw * len(times), th * len(clips)), (6, 12, 24))
    draw = ImageDraw.Draw(sheet)

    with tempfile.TemporaryDirectory() as tmpdir:
        for row, fn in enumerate(clips):
            clip_path = os.path.join(args.input_dir, fn)
            probe = subprocess.check_output(
                [
                    ffprobe,
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration,size:stream=codec_name,codec_type,width,height,r_frame_rate",
                    "-of",
                    "compact=p=0",
                    clip_path,
                ],
                text=True,
            ).strip()
            print(f"[{fn}]\n  {probe.replace(chr(10), ' | ')}")

            for col, ts in enumerate(times):
                frame_jpg = os.path.join(tmpdir, f"r{row}_c{col}.jpg")
                subprocess.run(
                    [
                        ffmpeg,
                        "-y",
                        "-ss",
                        f"{ts:.3f}",
                        "-i",
                        clip_path,
                        "-frames:v",
                        "1",
                        "-vf",
                        f"scale={tw}:{th}:force_original_aspect_ratio=decrease,pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2:color=#060c18",
                        "-q:v",
                        "3",
                        frame_jpg,
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    check=True,
                )
                sheet.paste(Image.open(frame_jpg), (col * tw, row * th))
                label = f"{os.path.splitext(fn)[0]} @ {ts:.1f}s"
                draw.rectangle(
                    [col * tw + 6, row * th + 6, col * tw + min(tw - 10, 290), row * th + 28],
                    fill=(0, 0, 0),
                )
                draw.text((col * tw + 12, row * th + 11), label, fill=(0, 229, 255))

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    sheet.save(args.out, quality=90)
    print(f"Saved QC contact sheet: {args.out}")


if __name__ == "__main__":
    main()
