# Google Flow (Veo 3.1) Photorealistic Prompt Craft

Use this guide when generating live-action/CGI 1080p footage in Google Flow
(`https://flow.google`) so every shot feels like a grounded high-budget tech
documentary or Apple/Huawei keynote film rather than cartoonish AI art.

## 1. Credit & Quality Configuration

Before submitting prompts in Google Flow:
- **Mode**: `Text to Video` (`16:9` Landscape, `8s`)
- **Outputs per prompt**: Set to **`1`** (default is often 2–4; setting 1 saves
  50–75% of the user's credits).
- **Model**: `Veo 3.1 - Lite` or `Veo 3.1 - Fast` (~10 credits per 8s clip).
- **Export**: Always use **1080p Upscale** (typically 0 extra credits) before
  downloading MP4 files.

## 2. Grounded Realism Guardrails (What Makes AI Video Look Real vs. Fake)

| Common Failure Mode | Root Cause in Prompt | Cinematic Fix |
| :--- | :--- | :--- |
| **Cartoonish lightning / giant thick zigzags** | Asking for "glowing energy bolts", "electric waves", or "laser explosion" | Specify `"subtle delicate micro-LED phase indicators"`, `"fine thin translucent dispersion barely shimmering in misty air"`, `"zero cartoon lightning"` |
| **Overexposed whitewashed city finale** | Asking for "countless bright neon trails filling the sky" | Specify `"rich deep midnight-navy sky with plenty of clean dark contrast"`, `"only delicate subtle hair-thin golden and cyan fiber-optic arcs"`, `"zero overexposure, zero blinding white glare"` |
| **Static PPT / UI feel** | Using static screenshots or isometric diagrams | Shoot a **real researcher over-the-shoulder** at curved monitors displaying a live rotating 3D map, or **engineer's hands** connecting real brass SMA hardware with a live rising spectrum analyzer peak behind |
| **Random garbled AI text** | Mentioning signs, labels, or HUD text | Always end prompts with `"no text, no text overlays, no watermarks"`; composite razor-sharp vector typography in OpenFilm Track 2 instead |

## 3. Unified Color & Camera DNA

Keep all clips from one film cohesive by anchoring every prompt in the same lens
and lighting grammar:
- **Camera anchors**: `ARRI Alexa 65 anamorphic lens`, `DJI Inspire 3 cinema camera`, `macro documentary cinematography`, `shallow depth of field`
- **Palette anchors**: `twilight blue hour`, `deep midnight-navy shadows`, `moody sapphire key light`, `warm amber/tungsten practical rim lighting`

## 4. Battle-Tested Prompt Templates (6 Core Archetypes)

### A. Urban Pain Point / Aerial Canyon
> `"Cinematic anamorphic aerial drone tracking shot flying rapidly through a dense futuristic modern skyscraper canyon at twilight blue hour, sleek autonomous quadcopter drone weaving between tall glass high-rise towers, subtle red signal interference warning shimmer in the misty air, dramatic dark sapphire and steel-blue lighting, shallow depth of field, IMAX movie trailer cinematography, photorealistic, no text, no watermarks"`

### B. Grounded Hardware/Metasurface Engineering Close-Up
> `"Photorealistic architectural engineering cinematography, slow cinematic push-in shot on a sleek real-world active metasurface antenna panel mounted flush on the rooftop parapet of a modern dark glass high-rise tower at dusk blue hour, brushed anodized dark-metallic grid of precision micro-patch antenna tiles with subtle delicate cyan and warm amber micro-LED indicators pulsing gently across the surface, realistic fine thin translucent cyan RF beam dispersion barely shimmering in the misty night air toward a real commercial quadcopter drone hovering nearby, ARRI Alexa 65 anamorphic lens, grounded documentary realism, rich dark shadows, zero cartoon lightning, no text, no watermarks"`

### C. Live Aerial Scenario Tracking (Replaces Static Isometric Maps)
> `"Photorealistic cinematic aerial tracking shot following two sleek dark carbon-fiber autonomous inspection drones flying smoothly along a modern smart city eco-corridor at twilight, wide sleek glass architectural buildings, illuminated elevated roads with moving car tail-lights below, realistic subtle volumetric mist, delicate thin translucent cyan wireless telemetry links connecting rooftop antenna panels to the drones' gimbal cameras, shot on DJI Inspire 3 cinema camera, natural moody blue-hour lighting, hyper-realistic, no text, no watermarks"`

### D. Live Research Command Center (Replaces Static Dashboard Screenshots)
> `"Photorealistic dark documentary over-the-shoulder slow dolly shot inside a modern university research laboratory at night, a young engineering researcher seated before curved ultra-wide monitors displaying a live rotating dark-blue 3D digital twin city map with moving drone trajectories and real-time cyan telemetry graphs, cool screen glow illuminating the keyboard and glasses, shallow depth of field, moody cinematic sapphire and tungsten lighting, documentary commercial style, photorealistic, no text overlays"`

### E. Hands-On Hardware & Live Lab Instrument Lock
> `"Photorealistic macro documentary cinematography in a dark university electronics laboratory, close-up of an engineer's hands carefully tightening a precision brass SMA coaxial RF connector onto a real dark-green embedded microcontroller circuit board on an anti-static mat, glowing tiny cyan and amber SMD LEDs on the PCB, out-of-focus real spectrum analyzer screen in the background displaying a sharp rising green-cyan signal peak, warm desk lamp rim lighting, deep dark shadows, authentic hardware engineering film style, no text"`

### F. High-Contrast Deep Night Finale Skyline (Title-Safe Dark Sky)
> `"Breathtaking photorealistic aerial cinema pull-back wide shot soaring high above a tranquil modern smart city riverfront skyline at deep twilight night, sleek modern glass towers and an illuminated arch bridge reflecting softly on dark calm river water, rich deep midnight-navy sky with plenty of clean dark contrast, only delicate subtle hair-thin golden and cyan fiber-optic light arcs pulsing gracefully between rooftop towers and two distant flying drones, zero overexposure, zero blinding white glare, ARRI Alexa 65 IMAX finale cinematography, rich deep shadows, photorealistic, no text"`

## 5. Mandatory Post-Download Audit

Always run `scripts/inspect_clips_contact_sheet.py` (`0.5s`, `2.6s`, `5.0s`, `7.3s`)
before touching `film.html`:
- Pick exact `#t=in,out` sub-ranges where motion is cleanest (e.g., trim out the
  first 0.3s if the camera is still accelerating, or start right before an
  instrument peak rises).
- Mute Veo's embedded audio (`muted` attribute on `<video>`) unless an explicit
  diegetic sound is desired, preventing AI audio artifacts from clashing with
  studio music.
