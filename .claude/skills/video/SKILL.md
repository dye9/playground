---
name: video
description: Make or edit videos (promos, portfolio reels, game trailers, motion graphics, captions) as HTML rendered to MP4 with HyperFrames and ffmpeg. Use when the user wants a video made or edited.
argument-hint: "[what to make: promo | reel | trailer | captions | edit <file>]"
---

# Video (HTML → MP4)

One stack, chosen on purpose: **HyperFrames** (heygen-com/hyperframes, Apache-2.0, ~93k★). You write a
video as an HTML page (GSAP, CSS, three.js, canvas, Lottie all work), and it seeks every frame in headless
Chrome and encodes it with ffmpeg. It reuses everything in this repo: web-effects (Paper Shaders),
line-art, the qr-anamorph voxel tree, threejs-ref. Picked over Remotion (React-only, paid licence for
companies over 3 people) and over the many "video skill" packs (one stack beats ten overlapping ones).

## Setup (lazy, pinned, approved)
- Needs Node ≥ 22.19 and ffmpeg (both present in cloud sessions).
- **Pinned version: `hyperframes@0.9.55`** (published 2026-11-15). Never `@latest` and never `npx -y`.
  Ask the user before the first run in a session (it downloads and runs the package). Bump the pin
  deliberately: check the changelog, keep it at least 2 weeks old.
- Commands: `npx hyperframes@0.9.55 init <name>` · `… preview` · `… render`.
  Render with the preinstalled browser if it tries to download Chrome
  (`/opt/pw-browsers/chromium`; see the CLI's `--help` for the browser flag or env).
- The official skill docs (~1 MB, 9 skills) are **not** vendored. When writing a composition, fetch only the core
  guide on demand: `git clone --depth 1 --filter=blob:none --sparse https://github.com/heygen-com/hyperframes ~/.cache/hf && (cd ~/.cache/hf && git sparse-checkout set skills/hyperframes)`
  then read `skills/hyperframes/SKILL.md`. Its scripts are security-conscious (npm runs from home, not the
  project); the scanner's "DO_NOT_INSTALL" on it was false alarms (doc comments, npm-hygiene notes).

## Workflow
1. Brief: purpose, length (6s / 15s / 30s), aspect (9:16 reels, 16:9 trailers, 1:1), mood, music.
2. Storyboard as timed scenes (`data-start`, `data-duration`); one idea per scene; type ≥ 6% of frame height for phones.
3. Build the composition with house assets; keep motion physical (springs, ease-out; see portfolio-inspo).
   For openers, promos, bumpers and kinetic type, borrow a direction from **Bang Motion** (bangtutorial/bang-motion,
   MIT, HTML + GSAP: 10 style directions, 19 opener concepts, 6 explainer styles). Fetch on demand with a
   sparse clone and read its style notes. It's the same stack, so its ideas drop into a HyperFrames composition.
4. Preview → render → **verify**: ffprobe duration/size; grab 3–4 frames with
   `ffmpeg -ss <t> -i out.mp4 -frames:v 1 f.png` and look at them before handing over.
5. Quick edits without HyperFrames: plain ffmpeg (trim `-ss/-to`, concat, scale/crop to 9:16, loudness `loudnorm`).

## Captions, audio, references
- Captions: transcribe with the ElevenLabs connector (`creative_transcribe_audio`) or OpenAI Whisper locally,
  then animate the words in HTML.
- SFX: `sound-design` skill (earshot `make --set film`, `sfx`/`kit` for code-made films, loudness checks). Music: ACE-Step 1.5 on your own computer (bookmarked), or licensed tracks.
- Reference clips: yt-dlp works on your own computer (Instagram is blocked in cloud sessions). Only for
  study or with rights to reuse.
- Real footage on a timeline, or a layered project the user will adjust by hand: see the `desktop-apps` skill.
