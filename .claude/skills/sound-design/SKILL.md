---
name: sound-design
description: Plan and make sound effects (UI, game, motion/video, ambience) with earshot and check their levels. Use when building a site, app, game or video that should have sound.
---

# Sound design (earshot)

You cannot hear. earshot makes sounds from words and measures them; quote its numbers ("-15 LUFS, clean"),
never say how something sounds without them. Full guide (how to ask, reading answers, building missing sounds,
listening loops, film kits): `reference/earshot-guide.md` (read only the section you need).

## Setup (once per container, first time sound is needed)
`EARSHOT=$(bash .claude/skills/sound-design/scripts/setup.sh)` installs the pinned, reviewed v1.0.0 into
`~/.cache/earshot-venv` (base: makes sounds, no AI models). `--listen` adds the listening models (~2 GB, CPU):
only when choosing between candidates or reviewing a mix. Never `pip install earshot` (PyPI name is another project).

## Plan before making (most moments get no sound)
Write a 3-line sound plan with the build: what makes a sound, when, and the set/theme. Rules of thumb:
- **Site/app:** sounds only for deliberate actions and their results (toggle, send, success, error, message in).
  None for load, scroll, hover-on-links, ambient animation. A landing page needs 3 to 6 sounds, not 17.
- **Game:** every repeated action gets a short sound in several takes (`n`); rewards and level end get longer
  figures; menus get one move + one choose sound. Prefer learned (recorded) designs over invented ones.
- **Video/motion:** 2 to 5 effects under music (hits under titles, whooshes on moves); `earshot sfx`/`kit` for films.

## Make
- One sound: `$EARSHOT make "a soft success sound for a finance app" -o public/sounds/success.ogg`
- A family (one call, never a loop): `$EARSHOT make --set ui|game|arcade|film -o public/sounds --format webm,mp3 --sprite sprite`
  (`--theme soft|glass|wood|felt|tine|metal|electric|digital|retro` for tonal UI). Own list: a JSON spec + `--spec FILE`.
- Read the first answer line: design, length, peak time, LUFS, `clean` or the problem. If it says
  "earshot makes no X", use `earshot build` (guide: "When earshot does not have the sound").

## Ship it on the web
- Play through Web Audio (decode once, `AudioBufferSourceNode` per play) or the sprite map; start the
  `AudioContext` only after the first tap; always a visible **Sound on/off** toggle (default off on sites,
  on in games), and honour `prefers-reduced-motion` as a hint to stay quiet.
- Keep UI sounds short (< 0.4 s) and level-matched (about -18 to -14 LUFS); webm + mp3 fallback for Safari.
- Bencho's code-made UI sounds (`web-effects/bencho/`) stay the zero-dependency option for tiny sites.

Licence: everything earshot renders is free for any use, commercial too, no credit needed. Code MIT
(`reference/EARSHOT-LICENSE`).
