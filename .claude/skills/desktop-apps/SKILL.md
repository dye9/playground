---
name: desktop-apps
description: Free local Windows apps for voice cloning and dubbing, layered motion graphics, timeline editing of real footage, and bot-free meeting notes. Use when a task needs one of these, or the user hits ElevenLabs, Adobe, CapCut or Otter costs.
---

# Desktop apps: which one, and when

Four open-source apps that replace paid ones. Nothing here is installed or connected by default.
Pick from the table, say which app and why in one line, then check whether it is installed.

| The job | Use | Not this when |
|---|---|---|
| Clone or design a voice, dub a video, narrate a lot without spending credits | **VoiceStudio** (ElevenLabs) | One short line: the ElevenLabs connector is quicker (ask before spending credits). Client work: check the model licence first |
| Layers, keyframes or compositing on a project the user will open and adjust by hand | **EffectCraft** (After Effects) | Titles, promos, trailers, kinetic type: use the `video` skill |
| Cut, grade, caption or mix real footage on a timeline | **FilmCraft** (CapCut) | Trim, crop, join, loudness: plain ffmpeg is enough |
| Record a call and get a transcript, summary and tasks, all on the computer | **Lynote NoteTaker** (Otter) | The user already has a transcript: just summarise it |

Default to what needs no install. Suggest an app only when it clearly beats the tools already here.

## Using one
1. **Where is this running?** These apps live on the user's Windows PC. In a cloud session you can't reach
   them: do the part you can (script, storyboard, captions, edit list) and hand over the step for the app.
2. **Installed?** If not, read that app's section in `${CLAUDE_SKILL_DIR}/reference/apps.md` and give the user
   the official link. Ask before downloading or installing anything, and compare the checksum.
3. **Connect only for the job.** All four have an MCP server. Ask before adding one, and remove it afterwards
   so its tools don't load in every session.
4. **Check the result** (ffprobe, a few frames, or the app's own export) before calling it done.

## Hard rules
- Clone a voice only if it's the user's own or the person has agreed. Never to pass as someone else.
- Before recording a call, remind the user to get everyone's OK. Many US states require it.
- EffectCraft and FilmCraft are alpha: keep originals, save versions, don't put a client deadline on them.
- Install only from the repos in `apps.md`. Lookalikes exist.
