# OpenFilm Six-Track Architecture & Engineering Notes

Reference for authoring deterministic, fast-rendering OpenFilm projects with
mixed Veo 1080p `<video>` footage, live HTML5 `<canvas>` shots, transparent
typography overlays, and CJK fonts.

## 1. Strict `film.html` Rules

OpenFilm parses `film.html` declaratively:
- **No `<script>` tags** inside `film.html`.
- **Top `<section>` renders on top** (Track 1 = letterbox/frame, Track 2 =
  transparent typography overlays, Track 3 = main video/canvas picture, Tracks
  4–6 = audio buses).
- **No overlapping clips on the same `<section>`**: end-to-end shots belong on
  one track; cross-faded music tracks alternate across two `<section>` buses.
- **Native cinema finish** via CSS custom properties on clip classes:
  ```css
  .cinema-video {
    object-fit: cover;
    filter: contrast(1.06) saturate(1.06);
    --of-grain: 0.06;
    --of-vignette: 0.22;
  }
  .cinema-finale {
    object-fit: cover;
    filter: contrast(1.08) brightness(0.92) saturate(1.04);
    --of-grain: 0.06;
    --of-vignette: 0.26;
  }
  ```

## 2. Deterministic `window.film` Shot & Overlay Protocol

Every `<iframe>` page (`shots/*.html`) must satisfy **pure time determinism**:
`frame(t)` must always draw the exact same pixels for a given `t` regardless of
what frame was drawn previously.

- Never use `requestAnimationFrame`, `setInterval`, `Date.now()`, `Math.random()`,
  or CSS keyframe animations that self-advance. Use deterministic seeded arrays
  and pure functions of `t`.
- Always provide `ready` waiting on **both** images and fonts so frame 0 never
  renders fallback system fonts or triggers double-draw warnings:
  ```js
  const imgReady = (el) =>
    el.complete ? Promise.resolve() : new Promise((r) => { el.onload = r; el.onerror = r; });

  window.film = {
    duration: 7.5,
    ready: Promise.all([
      imgReady(logoEl),
      document.fonts.ready,
      document.fonts.load('700 80px "NotoSC"'),
      document.fonts.load('500 30px "NotoSC"'),
    ]),
    frame(t) { drawFrame(t); },
  };
  ```
- For transparent overlays on Track 2, explicitly set `background: transparent;`
  on `html, body` and place a subtle bottom gradient `.scrim` above the `56px`
  letterbox bar so white headlines remain razor-sharp over bright live footage.

## 3. Finale Framing Above Dark Negative Space

When placing an institutional crest, hero title, subtitle, and badge over a
night-skyline video (`finale_lockup_template.html`):
- Position the text container in the **upper dark-sky band** (`top: 72px; bottom: 330px;`)
  so the bright horizon skyline, bridges, and river reflections remain visible
  and uncluttered underneath.
- Use a top-weighted translucent curtain gradient (`0.82` at top → `0.28` near
  horizon) rather than a uniform dark box.

## 4. Platform & CLI Execution Tips (Windows / macOS / Linux)

- **Suppress auto-opening Studio browser during headless CLI runs**:
  Set environment variable `OPENFILM_NO_BROWSER=1`.
- **FFmpeg / FFprobe discovery**: Ensure both `ffmpeg` and `ffprobe` binaries
  are on `PATH` before invoking `openfilm film look` or `openfilm film render`.
- **Windows PowerShell 5.1**:
  - Use `npx.cmd` / `npm.cmd` (or invoke the cached `openfilm.mjs` directly via
    `node`) to avoid `.ps1` execution policy blocks.
  - Headless Chromium requires running outside restrictive AppContainer
    sandboxes on Windows to avoid Crashpad launch failures (`4294930433`).
  - Always put non-ASCII Chinese text inside UTF-8 `.py` / `.html` files rather
    than inline PowerShell `-c` strings.
- **Performance**: Subset CJK `.otf`/`.ttf` fonts with `scripts/subset_cjk_fonts.py`
  (~140 KB instead of 8–15 MB) so every browser worker loads fonts instantly.
