# App details (checked 2026-12-15)

From each project's README, docs and release page. **Not yet installed or run by us**: after the first real use,
replace this line with what worked. If a version below is old, open the release page and use its checksum.
Windows check: `Get-FileHash <file> -Algorithm SHA256`.

## VoiceStudio (voice cloning, dubbing, narration, dictation)
- Repo: https://github.com/debpalash/VoiceStudio · AGPL-3.0 · Windows, Mac, Linux
- v0.6.1: https://github.com/debpalash/VoiceStudio/releases/download/v0.6.1/VoiceStudio-0.6.1-win-x64.exe
- SHA-256: `2c56871905b4a163a348ed244fc6dd0c3ba5fb8bdefc588f66d4260ae145ae8b`
- Needs about 10 GB free; the first run downloads Python and the models. NVIDIA GPU or CPU.
- The installer is unsigned, so SmartScreen warns. Check the hash before continuing.
- Licence trap: the default OmniVoice weights are **non-commercial** (CC-BY-NC). For paid or client work pick
  another engine in the Model Manager and read its licence.
- Claude: while the app is open, MCP is at `http://localhost:3900/mcp/` (`generate_speech`, `clone_voice`,
  `transcribe`, `start_dub_prep`…). Translating and rendering a dub still happen in the app.
  Set `OMNIVOICE_MCP_OUTPUT_MODE=files` and `OMNIVOICE_MCP_BASE_PATH` so audio goes to disk, not into context.

## EffectCraft (motion graphics, compositing)
- Repo: https://github.com/storytold/effectcraft · MIT or Apache-2.0 · Windows, Mac, Linux, browser
- v0.26.0: https://github.com/storytold/effectcraft/releases/download/v0.26.0/effectcraft-0.26.0-windows-x64.msi
- SHA-256: `719f99df027970209265d625e45229799187b5370bf77e1274bb5bbca911c6b7`
- Alpha. The project puts itself at about 45% of production-ready, and tests Windows less than Mac.
  It can't open After Effects projects or plug-ins. Projects are `.ecproj` (readable JSON).
- Claude: `effectcraft-cli` (`exec`, `get`, `set`, `render`) works without a window;
  `effectcraft-cli mcp` is the MCP server.
- Chosen over Powermove, the app in the original post, which only runs on Apple silicon Macs.

## FilmCraft (timeline video editing)
- Repo: https://github.com/storytold/filmcraft · Windows, Mac, Linux, browser
- v0.21.1: https://github.com/storytold/filmcraft/releases/download/v0.21.1/filmcraft-0.21.1-windows-x64.msi
- SHA-256: `a20b6717396d9cac5393b099df5d7d8067358a57dfed77cbbc69edc7eff36f67`
- Alpha. The project puts itself at about 56% ready for real work. A general editor, not a CapCut lookalike:
  no template library. Software export is H.264; colour grading and export rendering run on the CPU.
- Claude: `filmcraft-cli mcp` drives the open window once the user turns on Settings > AI Integrations >
  Let AI agents use this window. `mcp --headless` needs no window but is **not limited to a folder**, so prefer
  the window.
- Chosen over CapCraft, the app in the original post, which is Android only.

## Lynote NoteTaker (meeting notes)
- Repo: https://github.com/lynote-ai/local-ai-note-taker · MIT · Windows, Linux
- v0.4.0: https://github.com/lynote-ai/local-ai-note-taker/releases/download/v0.4.0/Lynote-NoteTaker-windows-x64.exe
- The release publishes SHA-512 (base64), in its `latest.yml`:
  `ihc1Qs8XLyEGe7sz6ApJ1wqs/lxZQW8ywTSy0UZCzmHgVF2/c6Zo3yNQ4ia8p6LgYwUjB5I7KMA+gLrxlpyn8A==`
- Needs 8 GB of memory. About 425 MB, then models on the first run. Unsigned installer.
- Small project: try it on one unimportant call first.
- Recordings stay on the computer. Cloud AI and AI-app access are both off by default; turning on AI apps lets
  Claude read (not change) meetings, and what it reads then leaves the computer.
