# Bencho block index (43 blocks, MIT)

Generated from the vendored files on 2026-12-02. Copy a block's folder and import its component and CSS; add `tokens.css` once.
Every prop is optional (see each block's `README.md` for ranges). Extra packages are listed per block; versions are in `SOURCE.md`.
Blocks are demos without callbacks, so wire app logic or sounds around them (see `../reference/motion-stack.md`, Bencho section).
Fixed-size blocks need the fit wrapper on phones (see `starter/app.tsx`, `Fit`).

| Block | Component | Packages | Props | What it does |
|---|---|---|---|---|
| `action-node` | `ActionNode` from `action-node/ActionNode.tsx` | lucide-react | bounce, stagger, count, corner | An automation step card with its controls folded into the corner. |
| `ascii-wake` | `AsciiWake` from `ascii-wake/AsciiWake.tsx` | none beyond react | glyphs, reach, trail, pull, size | A cube drawn in ink dots: the pointer drags a wake of characters through it that thicken under the hand and cool back to dots behind it, and a press s |
| `aspect` | `Aspect` from `aspect/Aspect.tsx` | none beyond react | morph, corner | Switch the crop between 4:3, 1:1 and 3:4, keeping the same area each time. |
| `asset-swap` | `Swap` from `asset-swap/Swap.tsx` | framer-motion, lucide-react | assets, bounce, corner | Flip the arrow to reverse the swap; tap a coin to pick another. |
| `card-swap` | `CardSwap` from `card-swap/CardSwap.tsx` | none beyond react | auto, every | A stack of photo cards in depth: press the front card or fling it and it goes straight to the back while the rest step forward, or switch Auto on to h |
| `carousel` | `Carousel` from `carousel/Carousel.tsx` | none beyond react | orbit, depth, corner, float, sink, settle | Cards on a turntable that drift, lean under your pointer and swipe round. |
| `checklist` | `Checklist` from `checklist/Checklist.tsx` | framer-motion | corner, box, bounce | Tick a task and the box fills, the tick draws in and the words strike out. |
| `context-meter` | `ContextMeter` from `context-meter/ContextMeter.tsx` | framer-motion | style, colour | A context window as one stacked bar, or a field of dots. Point at a kind to light it; Compact squeezes the chat down with a sound to match. |
| `dock` | `GlassDock` from `dock/GlassDock.tsx` | lucide-react | magnify, lift, spread | A dock whose icons swell toward your cursor, the nearest growing most. |
| `drag-ball` | `Ball` from `drag-ball/Ball.tsx` | framer-motion, liquid-gooey | stretch, give, grip, size | A ball you grab: it swells under the pointer and squeezes as you hold it. |
| `emoji-reactions` | `Reactions` from `emoji-reactions/Reactions.tsx` | framer-motion, lucide-react | magnify, bounce, set, corner | Press the button and the message turns into a pill of emoji; pick one and it flies down to its reaction chip as the count rolls up. |
| `eye-tracker` | `Watcher` from `eye-tracker/Watcher.tsx` | none beyond react | follow, bounce, shape, eyes, size | Two eyes on a soft cube that turn to follow your cursor around the block. |
| `folding-bill` | `FoldingBill` from `folding-bill/FoldingBill.tsx` | none beyond react | print, stiffness, settle | A bill you can grab, drag and fold; plain or with the dollar print. |
| `generate` | `Generate` from `generate/Generate.tsx` | none beyond react | pace, ripple, corner | Press Generate and an image resolves under glass, broad shapes first. |
| `glass-bubble` | `LiquidGlass` from `glass-bubble/LiquidGlass.tsx` | none beyond react | size, bend, fringe, corner | Drag a ball of glass over a photo and watch it bend the picture beneath. |
| `heat-word` | `HeatWord` from `heat-word/HeatWord.tsx` | none beyond react | shape, colors, heat, area, soft | Dots that melt into a heat map under your cursor; press for the next shape. |
| `huddle` | `Huddle` from `huddle/Huddle.tsx` | @outpacelabs/avatars, @phosphor-icons/react, framer-motion |  | A voice room with two people in it. Join and your blue orb pops in while the others shuffle up, and a sound wave plays over whoever is talking. |
| `image-accordion` | `Accordion` from `image-accordion/Accordion.tsx` | none beyond react | open, reach, bounce, gap | Hover a photo and it opens while its neighbours give way around it. |
| `image-compare` | `Compare` from `image-compare/Compare.tsx` | none beyond react | labels, corner | Drag the line to compare two pictures; flick it and it glides to the edge. |
| `label-input` | `LabelInput` from `label-input/LabelInput.tsx` | lucide-react | field, corner | A field whose label lifts into the top edge as you focus it. |
| `like` | `Like` from `like/Like.tsx` | framer-motion, lucide-react | color, effect, burst, corner | Press the heart and it pops with a burst while the count rolls up a digit. |
| `liq-create` | `Create` from `liq-create/Create.tsx` | framer-motion, lucide-react | corner | Press the pill and it spreads into the create menu it was all along. |
| `liq-toggle` | `Toggle` from `liq-toggle/Toggle.tsx` | framer-motion | speed, stretch | A switch whose droplet stretches as it slides across the track. |
| `magnet-select` | `MagneticSelect` from `magnet-select/MagneticSelect.tsx` | framer-motion | pull, bounce, give, size | Press an option and it swells as the rest are pushed out of its way. |
| `one-time-code` | `Otp` from `one-time-code/Otp.tsx` | lucide-react | answer, length, corner | Six boxes that are one field: paste, autofill and backspace all just work. |
| `palette` | `Palette` from `palette/Palette.tsx` | lucide-react | count, corner, morph | A set of colours that go together; press for a new palette. |
| `particles` | `Particles` from `particles/Particles.tsx` | none beyond react | shape, reach, force, grain | Dots scatter from your pointer and spring home; press for a shockwave. (canvas 480x400) |
| `picker` | `Picker` from `picker/Picker.tsx` | framer-motion, lucide-react | corner, stack, overlap | Assign people from a list and their faces stack up in the pill. |
| `pull` | `Balance` from `pull/Balance.tsx` | none beyond react | corner, spin, dots | Pull the card down and it stretches; let go past the line to refresh. |
| `rolling-counter` | `Counter` from `rolling-counter/Counter.tsx` | lucide-react | bounce, stagger, blur, corner | A number between a minus and a plus whose digits roll like an odometer, carrying column by column: tap, hold to speed up, or drag the number and fling |
| `seek` | `Seek` from `seek/Seek.tsx` | none beyond react | corner, give, spring, width | Press the search icon and it opens into the field as one object. |
| `signature` | `Signature` from `signature/Signature.tsx` | lucide-react | pen, ink, smooth, rewind, corner | Sign it; the ink thins with speed, and Clear rewinds it stroke by stroke. |
| `slide-confirm` | `SlideConfirm` from `slide-confirm/SlideConfirm.tsx` | framer-motion, lucide-react | width, corner, speed | Push the handle across; past the mark it takes over and finishes itself. |
| `slingshot` | `Slingshot` from `slingshot/Slingshot.tsx` | lucide-react | power, bounce | Pull the ball back and the band stretches, clicks and trembles at its limit; let go and it flies, bounces off the walls and comes home. (360 wide) |
| `sound` | `Sound` from `sound/Sound.tsx` | lucide-react | corner, morph | A now-playing bar that opens into a full player and folds back as one. |
| `stacked-bars` | `StackedBars` from `stacked-bars/StackedBars.tsx` | framer-motion | colour, bars, gap | A month of visits as stacked bars; run along them and one day is ringed while a tooltip glides beside it, and Day / Week regrows the bars. |
| `step-player` | `StepPlayer` from `step-player/StepPlayer.tsx` | none beyond react | wake, pace, steps | Press play and each step fills as a bar, then eases on to the next dot. |
| `tilt` | `Tilt` from `tilt/Tilt.tsx` | none beyond react | tilt, shade, corner | A photo card that sinks under your pointer instead of rising to meet it. |
| `time-scrubber` | `Scrub` from `time-scrubber/Scrub.tsx` | none beyond react | step, momentum, format, corner | Drag the ruler to set a time; fling it and it coasts to the nearest step. |
| `toast-stack` | `ToastStack` from `toast-stack/ToastStack.tsx` | framer-motion, lucide-react | peek, gap, corner | Three toasts stacked at the edge, the two behind peeking out above the front one; point at them and they spring apart into a list. |
| `todo-tower` | `Tower` from `todo-tower/Tower.tsx` | lucide-react | gravity, count, slip | A to-do list stacked like bricks; take one out and the rest come down. |
| `voice-note` | `VoiceNote` from `voice-note/VoiceNote.tsx` | lucide-react | bars, gain, bounce, corner | Hold to record a waveform, slide left to bin it, let go to play it back. |
| `wake-slider` | `WakeSlider` from `wake-slider/WakeSlider.tsx` | none beyond react | bars, wake | A range made of thin bars with no thumb; drag fast and the bars you sweep past spring up in a wake behind the hand. |

## Sounds (30, Web Audio, no files)
`import { play } from './sounds/sounds'; play('glint', { volume: 0.8, pitch: 1.1 })`. Must run from a user gesture. Names and families: `sounds/README.md`.
Picks: selection `glint`/`clack`, progress `dial`, success `paid`/`till`, throw `toss`, notify `beacon`/`perk`, soft nav `whisk`/`glide`, pop `plop`.
