---
name: cinema-promo-director
description: >-
  Direct and render movie-grade 60-90s 1080p promotional films from technical
  proposals, papers, or PPT decks by orchestrating Google Flow (Veo 3.1 1080p),
  multi-act royalty-free studio music scoring, synced transition SFX, and
  OpenFilm six-track deterministic compositing. Use when the user asks to create
  a cinematic promo video, trailer, or showcase film that avoids a "PPT slideshow"
  look, especially when combining AI video generation (Google Flow / Veo) with
  dynamic typography, animated data visuals, and distinct BGM tracks per act.
---

# Cinema Promo Director Workflow

An end-to-end filmmaking runbook that transforms technical projects, competition
decks, or product concepts into cohesive **60–90 second 1080p theatrical promo
films** using **Google Flow (Veo 3.1)**, **multi-act studio music**, and
**OpenFilm**.

## Core Craft Laws (Non-Negotiable)

1. **Zero-PPT Iron Law**: Never embed static UI screenshots, static isometric
   illustrations, bullet-point slides, header/footer chrome, or portrait resume
   cards. Every second must be live-motion footage (Veo 1080p / real B-roll) or
   real-time animated 3D/canvas visualization.
2. **Grounded Realism over Sci-Fi Clichés**: Avoid cartoonish neon lightning,
   oversized glowing zigzags, and overexposed whitewashed skylines. Direct Veo
   like an ARRI Alexa / DJI Inspire 3 documentary commercial with rich dark
   shadows and subtle physical optics.
3. **Audition Before Cutting**: Visually inspect every generated video clip via
   a 4-point contact sheet AND listen to every music track before locking the
   timeline. Trim out weak seconds, glitches, or jarring song outros.
4. **Separate Audio Buses for Act Transitions**: Use distinct songs per narrative
   act on alternating OpenFilm `<audio>` tracks so adjacent acts cross-fade
   cleanly over synced cinema risers and sub-bass impacts.

---

## Step-by-Step Production Pipeline

### Step 1: Storyboard a 4-Act Narrative (60–90 s)

Distill the user's PPT/proposal into **4 emotional acts** (10–12 shots, 4–7.5 s
per shot):

- **Act I · Tension & Bottleneck (12–15 s)**: Real-world failure mode + live 3D
  diagram breaking down the core technical challenge.
- **Act II · Breakthrough & Real Scenarios (20–24 s)**: Grounded hardware/method
  close-up + 2–3 live-action application worlds (avoid static diagrams).
- **Act III · Algorithmic Core & Hard Proof (16–20 s)**: Abstract volumetric
  mechanism + embodied/system synergy + animated live empirical data curves
  (real numbers from papers/benchmarks, never a static table).
- **Act IV · Engineering Loop & High-Contrast Finale (18–24 s)**: Real researcher
  at live 3D monitors + hands-on hardware/instrument lab validation + deep dark
  skyline finale with clean institutional title lockup in dark negative space.

Confirm duration target and music preference (royalty-free multi-act studio
tracks vs. user-provided local tracks) before spending video generation credits.

---

### Step 2: Direct Grounded 1080p Footage in Google Flow (Veo 3.1)

Read [veo_prompt_craft.md](./references/veo_prompt_craft.md) before writing
prompts.

1. Open `https://flow.google` in the browser agent. If sign-in is required,
   pause cleanly for the user to log in on the browser tab, then resume in the
   same tab.
2. Configure credit-saving cinema settings:
   - **Mode**: Text to Video (`16:9` Landscape, `8 s`)
   - **Outputs per prompt**: `1` (never 2 or 4)
   - **Model**: `Veo 3.1 - Lite` or `Veo 3.1 - Fast` (check user balance first)
   - **Download**: Upscale to **1080p** (0 extra credits) and download locally.
3. Copy downloaded MP4s into `<project>/assets/veo/` and run the contact-sheet
   quality audit script:
   ```bash
   python scripts/inspect_clips_contact_sheet.py \
     --input-dir <project>/assets/veo \
     --out <project>/scratch/veo_audit.jpg
   ```
4. Inspect `veo_audit.jpg`. Reject or re-shoot any clip that looks cartoonish,
   overexposed/whitewashed, or off-scenario. Note the exact golden `#t=in,out`
   window (e.g., where sparks fly, a spectrum peak rises, or beams lock on).

---

### Step 3: Curate Multi-Act Studio Music & Synthesize Synced SFX

Read [multi_act_audio_scoring.md](./references/multi_act_audio_scoring.md) for
cross-fade math and beat-drop alignment.

1. **Source 4 distinct royalty-free studio tracks** (unless the user supplies
   local MP3/WAV files):
   ```bash
   python scripts/fetch_mixkit_bgm.py --out-dir <project>/assets/music/candidates
   ```
2. **Audition candidates by ear** across the 4 act moods:
   - Act I: Dark sci-fi suspense drone / accelerating strings
   - Act II: High-energy cyberpunk / synthwave breakbeat drop
   - Act III: Crisp modern keynote future-tech electronic groove
   - Act IV: Hollywood epic orchestral brass & war drums climax
   Record exact drop/climax timestamps and cut BEFORE any dissonant outro.
   Promote the 4 chosen MP3s into `<project>/assets/music/` and delete the
   temporary `candidates/` folder so Studio stays clean.
3. **Define transition SFX cues** in JSON (see
   [sfx_cues_example.json](./resources/sfx_cues_example.json)) matching every
   act cut, drop, and finale lockup, then synthesize a 48 kHz stereo SFX bus:
   ```bash
   python scripts/synth_cinema_sfx.py \
     --cues <project>/sfx_cues.json \
     --duration 78.0 \
     --out <project>/assets/audio/cinema_sfx.wav
   ```

---

### Step 4: Assemble the OpenFilm Six-Track Project

Read [openfilm_architecture.md](./references/openfilm_architecture.md) for
strict `film.html` parser constraints and deterministic `window.film` rules.

Start from the modular templates in `resources/`:
- [film_template.html](./resources/film_template.html) — Six-track timeline:
  - **Track 1**: `shots/cinema_scope.html` (`2.35:1` theatrical matte bars)
  - **Track 2**: Transparent typography & minimal HUD overlays over video clips
  - **Track 3**: Main visual sequence (`<video muted>` + live 3D/data `<iframe>`,
    continuous `0..T` with `--of-grain` and `--of-vignette`)
  - **Track 4**: Music Bus A (Acts I & III — strictly non-overlapping)
  - **Track 5**: Music Bus B (Acts II & IV — cross-fades cleanly with Bus A)
  - **Track 6**: Synced cinema SFX bus
- [cinema_scope.html](./resources/cinema_scope.html)
- [overlay_template.html](./resources/overlay_template.html)
- [finale_lockup_template.html](./resources/finale_lockup_template.html)

---

### Step 5: Subset CJK Fonts & Verify All Referenced Assets

Full Chinese `.otf`/`.ttf` fonts (8–15 MB) slow down headless browser frame
captures. Always subset them to the exact glyphs used across `film.html` and
`shots/*.html` (~120–160 KB):

```bash
python scripts/subset_cjk_fonts.py \
  --project-dir <project> \
  --bold-font "/path/to/NotoSansSC-Bold.otf" \
  --medium-font "/path/to/NotoSansSC-Medium.otf"
```

This script also parses every `src`/`url(...)` reference and fails fast if any
media file is missing.

---

### Step 6: Pre-Flight Contact Sheet & Audio Mix Check (`openfilm film look`)

Run `openfilm film look` from `<project>` across 12–16 timestamps covering every
shot, text phase, and act boundary:

```bash
openfilm film look 1.5 4.5 10.5 16.0 19.2 24.0 31.5 38.0 41.2 46.0 52.8 58.2 64.5 68.5 71.8 75.2
```

Inspect the generated contact sheet PNG + bottom audio waveform:
- Confirm `same t, same picture` determinism check passes.
- Verify no text collides with bright skyline highlights, bottom letterbox bars,
  or wraps an orphan single character onto a new line.
- Check relative loudness across all 4 songs; adjust individual `<audio volume>`
  attributes in `film.html` if Act I is too quiet or any peak clips `0.0 dBTP`.

---

### Step 7: Render Master 1080p MP4 & Full A/V Audit

Render with loudness normalization (`-14 LUFS` online video standard):

```bash
openfilm film render --fps 30 --loudness=-14 --out "<output_dir>/<title>_78s.mp4"
```

Never deliver without completing BOTH final verifications:
1. **`ffprobe` container check**: Confirm `1920x1080`, `30 fps`, exact target
   duration, `H.264` + `AAC 48 kHz` stereo, and healthy bitrate (`6–10 Mbps`).
2. **Full-timeline A/V audit**: Decode frames + mixed audio across the entire
   exported MP4 (`0..duration`) to verify zero black flashes, zero frozen
   frames, zero clipping/dissonant audio tails, crisp typography, and smooth
   multi-act music handoffs.
