# Toolkit registry

The ledger of every tool, skill, repo or tip evaluated by `tool-scout`, and the input to
`/toolkit-audit`. Nothing here is loaded into context unless a skill reads it.

## User profile (used to score Fit)
- Work: creative work: websites, UI/UX design, visual/brand assets.
- Priorities: keep Claude lean (low always-on tokens), only install what earns its place,
  automate the "should I use this?" question for tools seen on social media.
- Environment: Claude Code cloud sessions on `dye9/playground` (container is ephemeral; persist
  by committing). Many connectors are already attached (Figma, Canva, Adobe, Vercel, Lovable, v0,
  Krea, ElevenLabs, Firecrawl, Composio, Notion, Google Workspace, GitHub…).

Last audit: 2026-11-30 (quick). Skills lean (~166 tok/turn). Main cost is connectors (~1,400 tool names + server instructions). Proposed: fold line-art into web-effects; connector cleanup (user action).

## Entries
| date | tool | source | verdict | ROI | tier / location | note |
|---|---|---|---|---|---|---|
| 2026-11-29 | ln + vpype (3D → SVG line art) | IG @index.opensource | Install | 17/25 | C+D · `.claude/skills/line-art` | Hero art, generative backgrounds, draw-on animations. Tools lazy-install on first use. |
| 2026-11-29 | tool-scout | built in-house | Install | — | C · `.claude/skills/tool-scout` | Evaluates links from the feed. |
| 2026-11-29 | toolkit-audit | built in-house | Install | — | B · `.claude/skills/toolkit-audit` | Manual-only (`/toolkit-audit`), 0 tokens until used. |
| 2026-11-30 | Rune (anomalyco/rune), Rust native GPU UI framework | IG @ox8erlin | Bookmark | 12/25 | A · registry only | For native desktop/mobile apps in Rust. Pre-release (5 wks old, no releases, ~8.8k★, very active). Headless PNG self-checking is the only agent-relevant part, and Playwright already covers that for web. Nothing to install: the README says to just point the agent at the repo. Revisit only for a desktop app. |
| 2026-11-30 | Keyframes (getkeyframes.com), paid AI video-editing packs | IG @speedy_devv | Skip | 9/25 | — | Creator's own paid Shopify product (prompt/agent packs for Reels/TikTok edits), not open source. Comment-bait post ("comment FOLDER", 24k comments vs 10k likes). Overlaps connectors already attached (Krea motion, Canva video, Adobe video, ElevenLabs, Higgsfield) and Claude scripting ffmpeg/Remotion. Revisit only if short-form video becomes core work. |
| 2026-11-30 | invideo MCP (custom connector `https://mcp.invideo.io/mcp`) | IG @johnbucog (sponsored by @invideo.io) | Bookmark | 11/25 | — | Official, legit connector: Claude drives invideo's AI video editor (ads, product demos). Uses invideo account credits. Paid-campaign hype (same claim across many reels). Would be yet another video connector next to Canva, Adobe, Krea, Higgsfield and ElevenLabs, so more tool clutter. Add only when a real client video project needs it, and compare with Canva/Adobe first. |
| 2026-11-30 | 4 design repos: React Three Fiber, liquid-glass-js, ShaderGradient, liquid-logo | IG @cindiezhu | Install (as catalog) | 19/25 | C · `.claude/skills/web-effects` | One catalog skill instead of 4. Swapped liquid-logo (demo app, no license) for its engine Paper Shaders (Apache-2.0, very active, 30+ effects incl. LiquidMetal, FlutedGlass, MeshGradient). Skipped liquid-glass-js (stale since 2025); use CSS instead. Tested: 3 Paper components render in Chromium with no errors. Future effects libraries get added to this catalog. |
| 2026-11-30 | MRKD tools (markdo27.github.io), 22 free browser type/print tools by Mark Do | IG @mala_studio_group | Bookmark (manual use) | 15/25 | A · registry only | Name only in comments. GUI tools for a human, so nothing for Claude to install. Useful by hand: grid/liquid/dot font builders (export OTF), SVG pattern gen, font converter, free HTML→Figma plugin. **Commercial/client use needs written permission** (dtc email on site); free for personal work. No repo licenses. |
| 2026-11-30 | "Laws of UX" Claude skill (comment-gated file) | IG @charles.unemployed | Skip (already built in) | 13/25 | — | 20 standard UX laws (Jon Yablonski's lawsofux.com list: proximity, Hick/Tesler, Von Restorff, peak-end…). Claude already knows and applies all of them; the file would only add always-on tokens. Comment-gating hides contents. Instead, ask for a "UX laws review" on any design. lawsofux.com is a good free human reference. |
| 2026-11-30 | "Security" prompt for vibe-coded apps (DM-gated) | IG @arshan.adili | Skip (built-in exists) | 11/25 | — | Caption vague, no transcript, contents only sent by DM after commenting "Security" (engagement bait). Claude Code already ships `/security-review` (reviews pending changes). For static portfolio sites risk is low anyway; matters once a site has logins, forms, a database or API keys. |
