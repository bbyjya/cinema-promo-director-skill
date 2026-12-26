# Multi-Act Studio Music & Synced Cinema SFX Guide

A single flat background loop makes a 60–90 second promo feel repetitive.
Structure the soundtrack as **four distinct studio tracks** bridged by synced
sound-design transitions so the viewer feels unmistakable narrative escalation.

## 1. Four-Act Musical Arc

| Act | Typical Window | Mood & Viral Reference Vibe | Recommended Mixkit Category |
| :--- | :--- | :--- | :--- |
| **Act I · Bottleneck** | `00:00 – 00:14` | Dark atmospheric sci-fi drone, rising harmonic tension (*Interstellar / Dune* suspense) | `/free-stock-music/sci-fi/` |
| **Act II · Breakthrough** | `00:13 – 00:36` | High-energy cyberpunk breakbeat / dark synthwave drop (*Cyberpunk / Bilibili tech edit*) | `/free-stock-music/futuristic/` or `/mood/aggressive/` |
| **Act III · Core & Proof** | `00:35 – 00:56` | Crisp modern electronic groove / keynote future-tech pulse (*Apple / Huawei product launch*) | `/free-stock-music/tag/technology/` |
| **Act IV · Lab & Finale** | `00:55 – 01:18` | Hollywood epic orchestral brass, strings & war drums culminating in a massive final impact (*Hans Zimmer / Two Steps From Hell*) | `/free-stock-music/cinematic/` or `/mood/epic/` |

## 2. Auditioning & Beat-Drop Alignment (Never Blind-Cut)

1. Run `scripts/fetch_mixkit_bgm.py` to download 2–3 high-bitrate royalty-free
   candidates per act.
2. **Listen directly** to each candidate (e.g. `0:00–0:40`, `0:15–0:55`, and the
   climax/ending) before picking the final 4 tracks:
   - Identify the **exact second of the beat drop** in Track 2 (`t_drop`). Place
     Track 2 on the timeline at `at = T_act2 - 0.4` with `#t=(t_drop - 0.4),...`
     and `fade=[0.45, 1.10]` so the drop lands **dead on the visual cut** into
     Act II!
   - Identify the **final orchestral impact** (`t_hit`) in Track 4 and check the
     seconds right after it—many stock tracks contain an atmospheric synth tail
     or eerie whistle after the climax. Set `#t=...,t_end` cleanly `1.2–1.5s`
     after `t_hit` with a smooth fade-out so the film ends on a pure heroic boom.
3. Delete all unused candidate MP3s before finalizing the project so OpenFilm
   Studio only sees clean media assets.

## 3. Dual-Bus Non-Overlapping Cross-Fade Pattern in `film.html`

OpenFilm forbids overlapping clips on the **same** `<section>`. Always alternate
odd and even acts across two dedicated music buses:

```html
<!-- Music Bus A: Odd Acts (Act I & Act III) -->
<section>
  <audio id="m1" src="assets/music/act1_suspense.mp3#t=0,14.2"      at="0"    volume="1.20" overrides='[{"fade":[0.40,1.10]}]'></audio>
  <audio id="m3" src="assets/music/act3_futuretech.mp3#t=15.0,35.8" at="35.4" volume="0.74" overrides='[{"fade":[0.85,1.20]}]'></audio>
</section>

<!-- Music Bus B: Even Acts (Act II & Act IV) -->
<section>
  <audio id="m2" src="assets/music/act2_cyberpunk.mp3#t=14.8,38.1"  at="13.1" volume="0.72" overrides='[{"fade":[0.45,1.10]}]'></audio>
  <audio id="m4" src="assets/music/act4_epic.mp3#t=70.3,93.3"       at="55.0" volume="0.82" overrides='[{"fade":[1.00,1.35]}]'></audio>
</section>

<!-- SFX Bus: Synced Risers, Sub-Booms, Whooshes & Finale Resolve -->
<section>
  <audio id="sfx" src="assets/audio/cinema_sfx.wav#t=0,78"          at="0"    volume="0.54"></audio>
</section>
```

## 4. Balancing Loudness & Preventing Clipping

- Dark suspense drones (Act I) often peak `-8 dB` to `-6 dB` lower than dense
  EDM/orchestral tracks. Inspect the per-clip peak levels printed by
  `openfilm film look` and boost Act I (`volume="1.15–1.25"`) while slightly
  attenuating dense acts (`volume="0.72–0.84"`) so energy rises naturally without
  sudden harsh volume jumps.
- Always render with `--loudness=-14` so OpenFilm masters the final AAC stereo
  track to `-14.0 LUFS` integrated with `-1.5` to `-2.5 dBTP` clean headroom.
