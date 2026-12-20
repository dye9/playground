# Taste library

The user's own taste: what they've said they like, with the reason. Read it when choosing a look or
motion for a UI, site or video, then bias toward it. It's a lean, not a rule: break it when the concept
calls for it. Add an entry when the user says "add to taste" or flags a reel/site as "I like this".

**Profile so far:** innovative, premium-feeling motion; smooth, no-fuss transitions over busy effects.
(Sharpen this as entries accumulate; don't invent preferences the user hasn't stated.)

## Entries
| date | reference | what they liked | how to get that feel on the web |
|---|---|---|---|
| 2026-12-20 | "Interference" wave-gradient transition (aescripts, After Effects plugin; IG reel Dg-7nalquTP) | one layer wipes into another through a flowing gradient wave, no keyframes, reads as premium UI motion | Don't buy the plugin (paid, AE-only). Rebuild: a full-screen gradient/noise mask driven by one progress value (CSS `mask`/`clip-path` or a small WebGL shader, see `reference/motion-stack.md` and the shader-gradient options above), eased with a long out-curve, ~0.8-1.2s. |
