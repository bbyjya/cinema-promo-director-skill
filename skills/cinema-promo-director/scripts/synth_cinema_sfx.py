#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Synthesize a synced 48 kHz stereo cinema SFX track (booms, risers, whooshes, shimmers) from a JSON cue sheet."""
import argparse
import json
import math
import os
import wave
import numpy as np


def bandpass_fft(x: np.ndarray, sr: int, f_lo: float, f_hi: float) -> np.ndarray:
    spectrum = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), 1.0 / sr)
    mask = ((freqs >= f_lo) & (freqs <= f_hi)).astype(np.float64)
    return np.fft.irfft(spectrum * mask, n=len(x))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Synthesize synced stereo cinema transition SFX WAV from JSON cues."
    )
    parser.add_argument("--cues", required=True, help="Path to JSON cue list")
    parser.add_argument("--duration", type=float, required=True, help="Total film duration in seconds")
    parser.add_argument("--out", required=True, help="Output WAV file path")
    parser.add_argument("--sample-rate", type=int, default=48000, help="Sample rate (default: 48000)")
    parser.add_argument("--seed", type=int, default=2027, help="Deterministic RNG seed")
    parser.add_argument("--headroom-db", type=float, default=-2.5, help="Peak headroom dBFS (default: -2.5)")
    args = parser.parse_args()

    with open(args.cues, "r", encoding="utf-8") as f:
        cues = json.load(f)

    sr = args.sample_rate
    n = int(round(sr * args.duration))
    t = np.linspace(0.0, args.duration, n, endpoint=False)
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)

    rng = np.random.default_rng(args.seed)
    air_l = bandpass_fft(rng.standard_normal(n), sr, 950.0, 6200.0)
    air_r = bandpass_fft(rng.standard_normal(n), sr, 950.0, 6200.0)
    low_l = bandpass_fft(rng.standard_normal(n), sr, 55.0, 380.0)
    low_r = bandpass_fft(rng.standard_normal(n), sr, 55.0, 380.0)

    for cue in cues:
        kind = cue["type"]
        t0 = float(cue["at"])
        amp = float(cue.get("amp", 0.45))

        if kind == "boom":
            decay = float(cue.get("decay", 0.65))
            f_start = float(cue.get("f_start", 122.0))
            f_end = float(cue.get("f_end", 34.0))
            dt = t - t0
            m = (dt >= 0) & (dt < decay * 5.0)
            u = dt[m]
            f = f_start * np.exp(-u * 8.5) + f_end
            ph = 2.0 * np.pi * np.cumsum(f) / sr
            sig = (np.sin(ph) + 0.24 * np.sin(2.0 * ph)) * np.exp(-u / decay) * np.minimum(u / 0.008, 1.0)
            left[m] += sig * amp
            right[m] += sig * amp

        elif kind == "whoosh":
            width = float(cue.get("width", 0.20))
            pan_dir = float(cue.get("pan_dir", 1.0))
            m = np.abs(t - t0) < width * 3.8
            dt = (t[m] - t0) / width
            env = np.exp(-0.5 * dt * dt)
            pan = np.clip(0.5 + 0.45 * pan_dir * np.tanh(dt), 0.05, 0.95)
            left[m] += (air_l[m] * (1.0 - pan) + low_l[m] * 0.52) * env * amp
            right[m] += (air_r[m] * pan + low_r[m] * 0.52) * env * amp

        elif kind == "riser":
            length = float(cue.get("length", 1.0))
            t_start = t0 - length
            m = (t >= t_start) & (t <= t0)
            u = (t[m] - t_start) / max(length, 1e-4)
            env = (u ** 2.3) * np.clip((t0 - t[m]) / 0.025, 0.0, 1.0)
            f = 150.0 + 920.0 * (u ** 2.1)
            ph = 2.0 * np.pi * np.cumsum(f) / sr
            tone = (0.58 * np.sin(ph) + 0.28 * np.sin(2.0 * ph)) * env
            left[m] += (tone + air_l[m] * env * 0.68) * amp
            right[m] += (tone + air_r[m] * env * 0.68) * amp

        elif kind == "shimmer":
            freqs = cue.get("freqs", [440.0, 587.33, 880.0])
            decay = float(cue.get("decay", 1.1))
            dt = t - t0
            m = (dt >= 0) & (dt < decay * 4.5)
            u = dt[m]
            env = np.minimum(u / 0.04, 1.0) * np.exp(-u / decay)
            sl = np.zeros_like(u)
            sr_arr = np.zeros_like(u)
            for idx, f0 in enumerate(freqs):
                sl += np.sin(2.0 * np.pi * float(f0) * u) * (0.6 if idx % 2 == 0 else 0.4)
                sr_arr += np.sin(2.0 * np.pi * float(f0) * 1.002 * u) * (0.4 if idx % 2 == 0 else 0.6)
            sc = amp / math.sqrt(max(len(freqs), 1))
            left[m] += sl * env * sc
            right[m] += sr_arr * env * sc

        else:
            raise ValueError(f"Unknown SFX cue type: {kind}")

    # Soft tanh saturation + target headroom normalization
    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-6)
    left = np.tanh((left / peak) * 1.1)
    right = np.tanh((right / peak) * 1.1)
    peak2 = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-6)
    target = 10.0 ** (args.headroom_db / 20.0)
    left = left / peak2 * target
    right = right / peak2 * target

    # Micro fade-out on final 50ms to prevent end-of-file click
    fade_n = min(int(sr * 0.05), n)
    ramp = np.linspace(1.0, 0.0, fade_n)
    left[-fade_n:] *= ramp
    right[-fade_n:] *= ramp

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    interleaved = np.empty(n * 2, dtype=np.int16)
    interleaved[0::2] = np.clip(left * 32767.0, -32768, 32767).astype(np.int16)
    interleaved[1::2] = np.clip(right * 32767.0, -32768, 32767).astype(np.int16)

    with wave.open(args.out, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(interleaved.tobytes())

    print(
        f"Synthesized {len(cues)} SFX cues -> {args.out} "
        f"({args.duration:.1f}s, {sr}Hz stereo, {os.path.getsize(args.out)/1024:.0f} KB)"
    )


if __name__ == "__main__":
    main()
