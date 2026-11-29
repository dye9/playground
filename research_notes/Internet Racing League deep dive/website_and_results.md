# IRL website (internetracingleague.com) and race data: full inventory (crawled 29 Nov 2026)

Method: curl and Playwright (PT and EN, localStorage `irl-language`) on /, /thegame, /race-centre (all views/sessions/seasons), /faq.html, /registration, /privacy.html; JS bundles and JSON under /assets/; public APIs; the driver waiver PDF; Firecrawl for the broadcast library. /sitemap.xml and /robots.txt both return 404. Copies are in the scratchpad (`research-web/`). Abbreviations: H = https://internetracingleague.com/ ; RC = https://internetracingleague.com/race-centre ; J1 = https://internetracingleague.com/assets/race-centre/irl-001.json ; J2 = https://internetracingleague.com/assets/race-centre/irl-002.json ; EN = https://internetracingleague.com/assets/en.js ; PT = https://internetracingleague.com/assets/pt.js .

Important caveat: the home page loads one large copy dictionary (en.js/pt.js, about 34–36 KB each). Most of it is pre-event IRL 002 copy that the current "tribute/replay" homepage no longer shows (tribute-page.js also removes the `#format-prizes` block). Below, **[LIVE]** marks copy that renders now and **[LEGACY-in-bundle]** marks copy that is shipped but not currently shown, or shown only in modals.

## Q1. What is every rule of the format, and how did it change from IRL 001 to IRL 002?

### Takeaway
IRL 001 (1 May 2026, Interlagos, Senna Day) was an individual influencer event: 16 entrants did a short qualifying and then two 10-lap races. IRL 002 (3–4 Nov 2026, Aldeia da Serra) was a full team format. 50 local drivers were advertised for qualifying (49 actually raced). Then came a creator race and invited/local "Super Pole" sessions, a draft into 10 three-driver teams, Grid Coins, a card shop with 8 card types, and a 50-lap relay with three "Race Events". The sessions that actually ran on race day (Local Super Pole, Local Elimination A/B, Invited Super Pole) differ from the "Local GP"/"Invited Race" format the site still describes.

### Cited Findings
**Mission and positioning [LIVE]**
- Headline "The first motorsport league for everyone." / "A PRIMEIRA LIGA DE AUTOMOBILISMO PARA TODOS." Body: "IRL is an arrive-and-drive kart racing league. Creators, invited racers and local talent compete together for cash prizes." Also: "No driver entry fee. Kart and race gear provided." and "We bring creators and their audiences to kart tracks, putting local venues and local talent in the spotlight. IRL 002 brought that energy to Aldeia da Serra." — [H](https://internetracingleague.com/)
- Hero: "IRL 002 São Paulo — Creators. Racers. Local talent. One unforgettable grid." "R$50,000 Prize pool · 10 teams · 50 laps". Buttons: "Watch the race" and "Play video game". — [H](https://internetracingleague.com/)
- FAQ definition: "IRL brings creators, invited racers, local talent and fans together through kart racing, both at the track and online." — [FAQ](https://internetracingleague.com/faq.html)

**Team composition [LIVE]**
- Three drivers per kart, each with a value word. Invited driver ("EXCELLENCE"): 20 laps, starts. Local driver ("DETERMINATION"): 20 laps, takes over. Creator driver "(C)" ("COURAGE"): final 10 laps to the flag. Copy: "Creator drivers leave their comfort zone to lead their team to victory." — [H](https://internetracingleague.com/)
- Role definitions: the creator is "the team captain: chooses teammates and drives the final stint". The invited driver is "selected by the creator in the first draft round". The local driver is "a local racer who qualifies and is selected in the second draft round." — [EN](https://internetracingleague.com/assets/en.js)

**IRL 002 two-day pathway [LIVE]**
- 3 Nov: local qualifying. "50 Brazilian drivers. 20 advance." 4 Nov: race day. The homepage sequence is: 20 qualified locals → Creator race ("Ten creators. Ten laps. Results set the grid and draft order.") → Invited driver race ("creators scout their picks") → Local GP ("All remain eligible for ten team seats") → Draft ("Each creator picks one local and one invited driver. Teams buy their grid cards.") → Championship finale ("50 laps: invited 20, local 20, creator 10"). — [H](https://internetracingleague.com/)
- [LEGACY-in-bundle] Qualifying structure "10 × 20 races · Top 4 per race qualify". Day 1 afternoon/evening: "media with creators and the 20 local qualifiers, plus open practice". "The Local GP is a showcase: its top ten do not automatically receive team seats." — [EN](https://internetracingleague.com/assets/en.js)

**Draft [LIVE in rules modal]**
- "The Creator Race winner picks an invited driver first and a local driver last. The creator in tenth picks a local driver first." Round 1 covers invited drivers (10) and Round 2 covers local drivers (20 candidates, 10 picked; reverse order). A widget lets users pick P1–P10 to see grid slot, invited pick #, local pick # and Grid Coins. Labelled "Stage concept". — [H](https://internetracingleague.com/)
- "Ten of the 20 local candidates are drafted; a Local GP finish does not guarantee selection." — [EN](https://internetracingleague.com/assets/en.js)

**Grid Coins [LIVE in rules modal]**
- Creator Race pays 4 × finishing position (P1=4, P5=20, P10=40). Invited Race pays 3 × position (P1=3 … P10=30). Local qualifying pays 3 × position. "Team budget = creator coins + invited coins + local coins." "Local coins come from qualifying. The Local GP adds no coins. Coins are earned on track, not bought with cash." — [H](https://internetracingleague.com/)
- Worked examples: a "Pace-first team" has 13 GC (creator P1 4 + invited P1 3 + local P2 6). A "Bigger-budget team" has 82 GC (creator P10 40 + invited P4 12 + local P10 30). — [H](https://internetracingleague.com/)
- FAQ (bundle): "Can teams buy Grid Coins? No…" — [EN](https://internetracingleague.com/assets/en.js)

**Card shop [LIVE in rules modal]**
- Teams enter in Creator Race finishing order. Each team has "1 minute 16.392 seconds" (1:16.392), the whole team goes in together, the limit is 3 different cards, and there is a shared stock of 26. "When a card sells out, it is gone. Unspent coins expire when the team leaves." "You see every purchase on the broadcast. Rival teams do not." — [H](https://internetracingleague.com/)
- The eight cards (category · price · stock · window):
  1. Grid Jump (GRID, 10 GC, ×3). Move one place forward; the passed team drops one. Play before lights out.
  2. Grid Swap (GRID, 15 GC, ×3). Swap two rival teams up to two grid places apart, not your own. Play before lights out.
  3. Joker Lap (ATTACK, 15 GC, ×5). Send one rival down the longer Joker route once. Laps 15–50.
  4. Red Pit Stop (ATTACK, 20 GC, ×4). The kart directly ahead is held 10 extra seconds at its next stop. Laps 15–40.
  5. Blue Pit Stop (ATTACK, 25 GC, ×2). The race leader is held 10 extra seconds at its next stop. Laps 15–40.
  6. Chug Slug (ATTACK, 30 GC, ×3). At a rival's final stop (lap 40), its creator must drink 500 ml before release. Laps 15–40.
  7. Weighted Vest (ATTACK, 35 GC, ×2). 10 kg ballast on a rival at its final stop. One per kart. Laps 15–40.
  8. Shield (DEFENSE, 25 GC, ×4). Declare openly to block the next attack card, not a Race Event. Declare from lap 15, before the final driver change.
  — [H](https://internetracingleague.com/)
- Card rules: "Only one of each card type per team. At most three cards total." "Two cards cannot hit the same kart in the same lap." "A card played with no valid target is wasted. No refund." "Shield blocks Red, Blue, Chug Slug, Weighted Vest and Joker. It never blocks Race Events." Cards go via the pit wall to a "Card Marshal"; race control applies them. — [H](https://internetracingleague.com/)

**Finale / relay [LIVE in rules modal]**
- The Creator Race sets the starting order and grid cards can change it. Non-driving teammates run the cards from the pit wall. Driver changes happen at laps 20 and 40 ("about 50 seconds each, before any card penalties"). Card windows: laps 1–14 "Racing only", 15–40 "Cards are live", 41–50 "Joker only". — [H](https://internetracingleague.com/)

**Race Events / scenarios [LIVE in rules modal]**
- "Three track-wide events… happen once each at unannounced moments… No card can cancel them." Each is themed on a Senna race:
  - Donington 1993: "Everyone takes the shortcut" (each team must use the shortcut once within five laps).
  - Spa 1992: "The field regroups" (a safety kart wipes out gaps).
  - Estoril 1985: "A wet section to the finish" (a firehose soaks one section for the rest of the race).
  — [H](https://internetracingleague.com/)
- "Watch the 3D race · 50-lap finale · adjustable speed": a simulated race visualisation linked from the rules. — [H](https://internetracingleague.com/)

**How IRL 001 differed (data only)**
- J1 has three sessions on 2026-05-01: Qualifying (16 rows, 0–3 laps), Race 1 (16 rows, 10 laps) and Race 2 (13 rows, 10 laps). Every entrant has class "Influencer". There are no teams, invited or local drivers. Source: "LapTime · Senna Karting Day", "User-provided timing PDFs" (QUALIFICACAO_INFLUENCERS.pdf, CORRIDA1_INFLUENCERS.pdf, CORRIDA2_INFLUENCERS.pdf). — [J1](https://internetracingleague.com/assets/race-centre/irl-001.json)
- Homepage line on 001: "IRL 001. Senna Day. Our first ever event brought creators and racers together on the same grid." — [H](https://internetracingleague.com/)

**What actually ran at IRL 002 (data)**
- J2 has seven sessions: Qualifying (3 Nov, 49 entries in groups Q1–Q5, top 4 per group "Advanced to race day" = 20); Local Super Pole (groups A/B, 10 each); Local Elim A (6 "Advanced to the Finale"); Local Elim B (5 advanced); Invited Driver Super Pole (10); Creator Driver Race (10); Finale (relay, 50 laps, 3 drivers per team, best-lap attribution "team"). Source: "IRL 002 São Paulo: post-race report", generated 2026-11-19, "User-provided report". — [J2](https://internetracingleague.com/assets/race-centre/irl-002.json)

### Inferences
- The format grew from an influencer sprint (IRL 001) into a three-tier draft and relay "game show" (IRL 002). Senna heritage carried over into the Race Events and a Senna Day suit in the game.
- The site's rules (Local GP, Invited Race, coins for invited race position) were written before the event. The race-day reality (Super Pole and elimination rounds) is only visible in the race centre. Neither page explains the change.

### Gaps
- No published Grid Coin totals per team, draft pick order, shop purchase order or timed card plays for IRL 002. Only one "power-up card" per team is listed (see Q2).
- No full rulebook. The waiver refers to "the prizes set out in the Rules", but no Rules document is linked. — [Waiver PDF](https://internetracingleague.com/documents/IRL-Driver-Release-PT-EN.pdf)
- No timing data exists for when Race Events happened.

## Q2. Who took part in each event, and what were the results?

### Takeaway
IRL 001 had 17 influencer names across its sessions. Jon Vlogs won Race 2, Stereo won Race 1, and Cameron Das set a 53.983 best lap. IRL 002 had 49 local qualifiers, 10 invited drivers and 10 creators in 10 teams. Team Buxexa (Buxexa / Matheus Morgatto / Rafael Piranda) won the 50-lap finale in 42:18.236, 6.281 s ahead of Team Gien Liu. The race centre does not show per-team kart numbers or penalties, and shows only one card per team.

### Cited Findings — IRL 001 (Kartódromo de Interlagos, "Senna Karting Day · São Paulo", 1 May 2026) — [J1](https://internetracingleague.com/assets/race-centre/irl-001.json); [RC 001](https://internetracingleague.com/race-centre?event=001)
- **Qualifying** (pos · kart # · name · laps · best · gap): 1 #15 Jon Vlogs 3 58.864 — · 2 #34 Nathan 59.089 +0.225 · 3 #38 Stereo 59.631 +0.767 · 4 #45 "Guilhreme Henrique Raya" (spelling as shown) 62.192 · 5 #31 Thiago sem T 64.505 · 6 #14 Ayrton Sienna 64.566 · 7 #13 Rafael Cezar 64.629 · 8 #32 Marco Vergana 66.689 · 9 #1 Lucca 66.961 · 10 #19 Vinicius 67.520 · 11 #2 Peixinho 69.215 · 12 #25 Luis 75.100 · 13 #26 Diego Gelio 78.349 · 14 #11 Lara 128.881 (1 lap) · 15 #20 Bruno Souza 179.837 (1 lap) · 16 #16 Sofia Espanha (0 laps, no time).
- **Race 1** (10 laps; total time; best): 1 Stereo 10:22.582, best 58.411 · 2 Jon Vlogs +17.797, best 58.631 · 3 Ayrton Sienna +46.838 · 4 Guilhreme Henrique Raya +51.851 · 5 Marco Vergana +54.063 · 6 Lucca (1 lap down) · 7 Thiago sem T · 8 Luis · 9 Peixinho · 10 Rafael Cezar (2 laps) · 11 Bruno Souza · 12 Vinicius (4 laps done) · 13 Lara (4) · 14 Nathan (2) · 15 Diego Gelio (0) · 16 Sofia Espanha (0).
- **Race 2** (10 laps): 1 Jon Vlogs 11:15.368 (best 57.822 L9) · 2 Stereo +0.256 (57.782) · 3 #35 Cameron Das +1.332 (best 53.983 L10, the session's fastest lap; he appears only in this session) · 4 Thiago sem T (4 laps) · 5 Guilhreme Henrique Raya (3) · 6 Lucca (3) · 7 Lara (2) · 8 Ayrton Sienna (2) · 9 Rafael Cezar (1) · 10 Bruno Souza (1) · 11 Marco Vergana (1) · 12 Luis (0) · 13 Peixinho (0). The "Teams & drivers" tab counts 17 entries.
- The RC page shows "Official circuit map pending" for Interlagos. Some names have portraits (e.g. Cameron Das, Ayrton Sienna, Thiago sem T, Diego Gelio). — [RC JS](https://internetracingleague.com/assets/race-centre/race-centre.js)

### Cited Findings — IRL 002 (Aldeia da Serra, São Paulo, 3–4 Nov 2026) — [J2](https://internetracingleague.com/assets/race-centre/irl-002.json); [RC 002](https://internetracingleague.com/race-centre?event=002)
- **Finale (50-lap relay) classification.** Each line gives pos, team (creator / invited / local), laps, total, gap, team best lap (lap number) and the "power-up card" listed:
  1. Buxexa / Matheus Morgatto / Rafael Piranda — 50, 42:18.236, leader, 47.777 (L14), **Grid Swap**. Note: "Prize R$50,000: R$25,000 to Buxexa, R$12,500 each to Matheus Morgatto and Rafael Piranda".
  2. Gien Liu / Arthur Gama / Yuri Dessbesell — 50, 42:24.517, +6.281, 47.766 (L16), **Shield**.
  3. Albbino / Jeff Giassi / Gabriel de Alencar Ferrara Ribeiro — 50, 42:29.108, +10.872, 47.749 (L16), **Red Pit Stop**.
  4. Jon Vlogs / Felipe Baptista / Gabriel Candeira Gonçalves — 50, 42:30.472, +12.236, 48.177 (L11), **Grid Jump**.
  5. Dona / Pedro Mancini / Wevertton Marques — 50, 42:40.103, +21.867, **47.699 (L34), fastest lap of the race**, **Black Pit Stop**. The RC shows "Set by a teammate, not Dona."
  6. Sofia Espanha / Allam Khodair / Andherson Abreu — 50, 42:48.333, +30.097, 47.875 (L10), **Weighted Vest**.
  7. Mau Mau / André Nicastro / Gabriel Araújo — 50, 42:59.860, +41.624, 47.735 (L18), **Chug Slug**.
  8. Luqueta / Enzo Bedani / Gustavo Guimarães — 49, 42:31.197, 1 lap, 48.039 (L14), **Blue Pit Stop**.
  9. Tylil James / Dante Dhillon / Gabriel Pereira — 49, 43:02.187, 1 lap, 48.565 (L10), **Joker Lap**.
  10. Laranjeiras / Stereo / Paulo Costa Marani — 48, 42:34.276, 2 laps, 48.268 (L27), **Red Pit Stop**.
- RC caveats as printed: "Lap history, sectors and driver changes have not been supplied." "Individual lap setter not identified in the supplied results." Track map: "Circuit artwork · recorded positions unavailable". — [RC 002](https://internetracingleague.com/race-centre?event=002)
- **Creator Driver Race** (pos · creator · best · gap as recorded): 1 Buxexa 49.715 · 2 Jon Vlogs 49.685 +2.108 (fastest lap) · 3 Gien Liu 51.882 +27.138 · 4 Albbino 51.710 +6.860 · 5 Tylil James 52.040 +0.791 · 6 Mau Mau 53.244 +4.741 · 7 Sofia Espanha 53.126 +1 lap · 8 Laranjeiras 53.593 +1.046 · 9 Luqueta 55.215 +11.194 · 10 Dona 54.004 +1 lap. Kart numbers and laps are null.
- **Invited Driver Super Pole** (pos · kart # · name · best · gap): 1 #2 Felipe Baptista 47.668 (fastest lap recorded all weekend) · 2 #5 Matheus Morgatto 47.704 · 3 #7 Jeff Giassi 48.036 · 4 #1 Dante Dhillon 48.092 · 5 #4 Arthur Gama 48.198 · 6 #3 Enzo Bedani 48.345 · 7 #9 Rafaela Ferreira 48.815, note "Replaced in the Finale by Pedro Mancini (left for a brand shoot)" · 8 #10 Stereo 48.851 · 9 #8 André Nicastro 48.882 · 10 #6 Allam Khodair 48.990.
- **Local qualifying, 3 Nov** (group · pos · kart # · name · level · laps · best; ★ = "Advanced to race day"):
  - Q1: 1 #1 Andherson Abreu PRO 18 48.376★ · 2 #10 Yuri Dessbesell NOVICE 48.530★ · 3 #9 Vinícius Gama NOVICE 49.371★ · 4 #7 Lucas Limoli AMATEUR 49.681★ · 5 #8 Rafael Lira PRO 49.701 · 6 #4 Gustavo Laureano AM 49.851 · 7 #5 Gustavo Maciel NOV 49.974 · 8 #2 Bruno Horst dos Santos AM 50.237 · 9 #6 Henrique Felix dos Santos NOV 51.446 · 10 #3 Felipe Yuji Aita Fontes NOV 51.462.
  - Q2 (9 entries, #19 absent): 1 #13 Wevertton Marques PRO 47.816★ (fastest qualifier) · 2 #14 Pedro Mancini AM 48.412★ · 3 #16 Paulo Costa Marani PRO 48.770★ · 4 #18 Alberto Brod PRO 49.142★ · 5 #20 Davi Sardenberg NOV 49.270 · 6 #17 Otavio Augusto Brito AM 49.484 · 7 #12 Douglas Jordão Alves de Lucena AM 49.705 · 8 #15 Gustavo Costa NOV 50.801 · 9 #11 Emanuel Felix Pinto Ribas NOV 51.120.
  - Q3: 1 #23 Gabriel de Alencar Ferrara Ribeiro PRO 48.320★ · 2 #21 Gabriel Araújo NOV 48.477★ · 3 #24 Gabriel Pereira PRO 48.661★ · 4 #22 Gabriel Candeira Gonçalves PRO 48.735★ · 5 #30 Renan Guilherme AM 48.825 · 6 #26 Lucas Bensi AM 49.975 · 7 #29 Pedro Bio PRO 50.004 · 8 #27 Lucas Solera AM 50.204 · 9 #25 Gabriel Silva de Camargo NOV 51.616 · 10 #28 Thiago Rodriguez AM 52.016.
  - Q4: 1 #32 Enrico Messano AM 49.545★ · 2 #31 Kauã Mattos AM 49.590★ · 3 #40 Isaque Silva Santos AM 49.806★ · 4 #36 Guilherme Ventura NOV 50.247★ · 5 #35 Kaio César NOV 50.248 · 6 #34 Lucas Frazão AM 50.253 · 7 #39 Henrique Abduch NOV 50.321 · 8 #38 Davi Sposito NOV 51.039 · 9 #33 Lucas Dias AM 51.157 · 10 #37 Flavio Henrique Mota Ribeiro NOV 51.354.
  - Q5: 1 #43 Heitor Duperron AM 48.773★ · 2 #41 Tales Cirino Michelini AM 49.077★ · 3 #42 Gustavo Guimarães AM 49.155★ · 4 #50 Rafael Piranda PRO 49.360★ · 5 #48 Marco Antonio Stang Carletto NOV 49.725 · 6 #44 Íris de Souza Borborema AM 50.101 · 7 #49 Barbara Luz PRO 50.781 · 8 #47 Rodrigo Morais NOV 51.579 · 9 #46 Fabrizio Lorencon NOV 51.596 · 10 #45 Matheus Leves Pontes NOV 53.062.
  - Session laps ran 14–18 per driver.
- **Local Super Pole, 4 Nov** (pos · name · best):
  - Group A: Wevertton Marques 48.119 · Gabriel Pereira 48.597 · Paulo Costa Marani 49.055 · Gabriel Araújo 49.091 · Andherson Abreu 49.296 · Vinícius Gama 49.480 · Isaque Silva Santos 49.656 · Gustavo Guimarães 50.361 · Kauã Mattos 50.422 · Tales Cirino Michelini 50.702.
  - Group B: Gabriel Candeira Gonçalves 48.342 · Gabriel de Alencar Ferrara Ribeiro 48.392 · Pedro Mancini 48.543 · Yuri Dessbesell 48.628 · Heitor Duperron 48.695 · Alberto Brod 49.002 · Lucas Limoli 49.041 · Guilherme Ventura 49.536 · Enrico Messano 49.695 · Rafael Piranda 50.509.
- **Local Elimination A** ("Advanced to the Finale"): Wevertton Marques, Gabriel Pereira, Paulo Costa Marani, Gabriel Araújo, Andherson Abreu, Gustavo Guimarães. **Local Elim B**: Gabriel Candeira Gonçalves, Gabriel de Alencar Ferrara Ribeiro, Pedro Mancini, Yuri Dessbesell, Rafael Piranda. No positions or times are given.
- **Colours.** The RC colours each row from a fixed 10-colour palette by position: #c5aece, #adc8dc, #d3b292, #bed295, #b7b0e4, #e6b2bf, #a7d5c7, #e3ce9b, #bbd3b9, #b3c9d9. — [RC JS](https://internetracingleague.com/assets/race-centre/race-centre.js)
- **Game liveries.** The game credits say `livery.js` maps "ten supplied IRL 002 hex palettes" to kart fleet numbers 1–10, and the player kart is "No. 8, Turquoise". — [CREDITS](https://internetracingleague.com/assets/kart-sim/CREDITS.md)
- **Season view** summary: "Events 02 · Sessions 10 · IRL 002 Winning team Team Buxexa 50 Laps · 42:18.236 · Team best lap 0:47.699 Team Dona / L34". — [RC season](https://internetracingleague.com/race-centre?view=season)

### Inferences
- Pedro Mancini stood in for invited driver Rafaela Ferreira. Team Dona therefore raced with two local qualifiers, and 11 locals went to the finale (6 + 5).
- Dona's team set the race's fastest lap but finished P5. Laranjeiras's team was 2 laps down while posting a mid-pack best lap. Both are stories that penalties and cards could explain, but the data does not show them.
- Jon Vlogs, Stereo and Sofia Espanha appear at both events. Stereo was an influencer entrant at 001 and an invited driver at 002. This continuity is a storytelling hook.
- The "Black Pit Stop" card shown for Team Dona is not among the 8 published cards.
- The creator race "gap" column mixes gaps to the leader and intervals (P3 +27.138, P4 +6.860), so it reads inconsistently.

### Gaps
- No kart numbers for finale teams or creators, no penalties, no lap-by-lap data, no driver-change times. No record of which cards were played, on whom, or when, beyond one "power-up card" per team. No Grid Coin balances. No Race Event timings.
- No local driver cities are shown in the RC, although the registration copy says the public leaderboard shows first name and city.

## Q3. What does the site say about prizes, sponsors, partners, broadcast and IRL 003?

### Takeaway
The site publishes only the R$50,000 total. One race-centre note shows it was paid entirely to the winning team: R$25k to the creator and R$12.5k to each teammate. Sponsors and partners are absent from the visible site; they appear only inside game textures and dev credits. The broadcast is one English YouTube replay, plus follow links for Twitch and YouTube; Kick is linked only as a social icon. IRL 003 is "To be announced" everywhere visible. However, the homepage meta description says the next chapter is in **Miami**, and the game includes an "Unannounced circuit" built on Miami-Dade imagery. Los Angeles / K1 Speed appears nowhere on the site.

### Cited Findings
- **Prize total.** "R$50,000 Prize pool". The bundle also has "R$50,000 championship prize pool" and "Cash prizes for the 50-lap team championship. Individual races determine positioning and draft selection, with no separate cash prizes." — [H](https://internetracingleague.com/); [EN](https://internetracingleague.com/assets/en.js)
- **Prize distribution.** Only the P1 finale row has `prizeBRL: 50000`, with the note "R$25,000 to Buxexa, R$12,500 each to Matheus Morgatto and Rafael Piranda". — [J2](https://internetracingleague.com/assets/race-centre/irl-002.json)
- **Conflicting legacy prize copy.** The bundle still contains "prizesEqualShare: Shared equally between all three", labels for 1st–5th place, separate "Creator Race / Invited Driver Race / Local Driver Race" prize labels, and "Prize amounts and distribution will be published after the event rules are confirmed." — [EN](https://internetracingleague.com/assets/en.js)
- **Stale API prize text.** /api/config still returns "The fastest valid lap wins one guaranteed spot in the November 3, 2026 tryout." (from the game's lap leaderboard promo). — [api/config](https://internetracingleague.com/api/config)
- **Broadcast.** The homepage embeds YouTube video `mDeTAdqzas0` ("IRL 002: São Paulo — English broadcast replay", starting at 21,372 s ≈ 5h56m), labelled "English commentary · Full replay", with a "Watch on YouTube ↗" link. Footer: "IRL 003. Venue and date to be announced. Follow the next chapter: Twitch · YouTube". — [H](https://internetracingleague.com/); [tribute-page.js](https://internetracingleague.com/assets/tribute-page.js)
- **Socials** (footer and RC): X @RACEIRL, Twitch / YouTube / Instagram / Kick / TikTok @internetracingleague. Snapchat and Discord icons are downloaded but not linked, and the bundle has "Facebook coming soon". Contact: mailto Info@internetracingleague.com. — [H](https://internetracingleague.com/); [RC](https://internetracingleague.com/race-centre)
- **Legacy broadcast FAQ.** "Broadcast links and participating creator channels will be announced here before the event." — [EN](https://internetracingleague.com/assets/en.js)
- **Sponsors.** The site has no sponsor or partner section. Mentions are indirect:
  - Game trackside boards use "TMG, Watchparty, SPARQ, LYNV and IRL artwork". The broadcast kit includes a "Logitech G" asset. The Senna Day suit carries a "Nacional patch". — [CREDITS](https://internetracingleague.com/assets/kart-sim/CREDITS.md)
  - The game reward is "White Knuckle Gloves" ("with IRL and sponsor logos"). — [thegame](https://internetracingleague.com/thegame)
  - The waiver's "Released Parties" include sponsors, commercial partners, broadcasters and streaming platforms. — [Waiver](https://internetracingleague.com/documents/IRL-Driver-Release-PT-EN.pdf)
- **Organiser.** "Future Studios" appears nowhere on the site, in the JS or in the privacy notice. The waiver leaves the organiser blank: "[IRL LEGAL ENTITY NAME], registered under CNPJ/EIN No. [________]… [ADDRESS]" (Version 2.2, 12 pages). — [Waiver](https://internetracingleague.com/documents/IRL-Driver-Release-PT-EN.pdf)
- **IRL 003 on the home page.** "NEXT EVENT / TO BE ANNOUNCED · A new circuit. The next IRL grid. Venue and date to be announced · Explore IRL 003". — [H](https://internetracingleague.com/)
- **IRL 003 in the race centre.** "IRL 003 is coming. The venue will be announced soon. IRL 002 results remain in the archive. Dates and sessions to be announced." The 2027 season tab shows only this. The Guide says "Live timing for IRL 003 will occupy this same page." — [RC next](https://internetracingleague.com/race-centre?view=next); [RC 2027](https://internetracingleague.com/race-centre?season=2027)
- **Miami signal (contradicts the brief's LA plan).** `<meta name="description">` reads: "Reviva a IRL 002 em São Paulo, explore os resultados e acompanhe o próximo capítulo em Miami." — [H source](https://internetracingleague.com/)
- **Game "Unannounced circuit".** Its logo is "The Concours Club" (concours-selection.png). Ground imagery is credited to "Miami-Dade County", with the disclaimer "The game is not a survey or an announcement of a future event venue." — [tracks.js](https://internetracingleague.com/assets/kart-sim/tracks.js); [preview CREDITS](https://internetracingleague.com/assets/kart-sim/tracks/preview/CREDITS.txt)
- **No US West Coast content.** A grep of all fetched pages and bundles finds no "Los Angeles" or "K1 Speed". The game's US circuit is "T-Mobile Arena, Las Vegas", described as an "original event concept… designed, not an existing… circuit". — [T-Mobile CREDITS](https://internetracingleague.com/assets/kart-sim/tracks/t-mobile-arena/CREDITS.txt)

### Inferences
- The public next-event signal (Miami) conflicts with the internal plan (LA / K1 Speed, 2027). This should be resolved before any IRL 003 campaign.
- Prize-split transparency only exists in the race-centre data. The winners' payout (50/25/25) could anchor future recruitment copy.

### Gaps
- No published sponsor list, partner logos or broadcast partners. Twitch and Kick replay availability is not shown. No viewership figures appear on the site.

## Q4. What JSON/API data does the site load, and what does it contain?

### Takeaway
The race centre is a static client app. It reads two versioned JSON files built from "user-provided" timing PDFs and a post-race report. The game uses live APIs on the same domain and a WebSocket race server hosted on Render.

### Cited Findings
- **/race-centre HTML** is a shell that loads `/assets/race-centre/race-centre.js?v=20261120-clear-navigation` and `i18n.js` in 7 languages (EN, PT-BR, ES, IT, DE, FR, NL).
  - URL state: `event=001|002`, `season=2026|2027`, `view=timing|teams|analysis|weekend|season|next`, `session=<id>`, `lang=`.
  - UI: tabs "Timing & results / Teams & drivers / Lap comparison / Race weekend", a "Guide" overlay and a "Layout: Comfortable/Compact" toggle.
  - Portraits come from `/assets/race-centre/portraits/` (e.g. rafael-piranda.png, matheus-morgatto.jpg, rafaela-ferreira.jpg). Aldeia uses a circuit reveal video (`circuit/aldeia-reveal.webm`).
  — [RC JS](https://internetracingleague.com/assets/race-centre/race-centre.js)
- **Data files.** `irl-001.json?v=20261120-driver-portraits` (22 KB: fields position, number, name, sourceName, class, laps, best, bestLap, gap, interval, total, averageSpeedKmh, secondBest, last, sourcePage). `irl-002.json` (41 KB: fields group, notes, sourceRange (spreadsheet cell ranges), roster, powerUp, prizeBRL; finale meta `format: relay`, `raceLaps: 50`, `driversPerTeam: 3`, `bestLapAttribution: team`). — [J1](https://internetracingleague.com/assets/race-centre/irl-001.json); [J2](https://internetracingleague.com/assets/race-centre/irl-002.json)
- **Site APIs.**
  - `/api/config` returns {prize text, close_at null, preview false}.
  - `/api/me` returns {"registered":false}.
  - `/api/registration-status` returns 401 without a session.
  - `/api/sim-profile` and `/api/sim-race-state` return a public race room every 5 minutes, `laps_total: 3`, `xp_multiplier: 2`, realtime `wss://irl-race-server.onrender.com/race`, version string "aldeia-rental-2026-11-25-v9".
  — [api/sim-race-state](https://internetracingleague.com/api/sim-race-state)
- **Registration windows** (code): driver registration opened 2026-10-25 17:00 and closed 2026-10-29 00:00 (UTC-3); spectator registration ran until 2026-11-05. — [registration-opening.js](https://internetracingleague.com/assets/registration-opening.js)
- **Infrastructure** per the privacy notice: Vercel hosting, a Neon database, private Vercel Blob for ID files, optional Google Sheets sync, and Vercel Web Analytics (no analytics cookies). — [Privacy](https://internetracingleague.com/privacy.html)

### Inferences
- Results are hand-transcribed (the json keeps "sourceName" corrections such as "John" → "Jon Vlogs" and sheet cell ranges), so a richer data pipeline would be needed for live timing at IRL 003.

### Gaps
- No lap-by-lap JSON, sector data or card-event log exists in either file.

## Q5. Page-by-page inventory: registration, spectators, FAQ, privacy, the game, linked sub-sites

### Takeaway
The live site is a post-event "replay" homepage with rules modals, an evergreen FAQ, a driver portal, a draft privacy notice and a sophisticated 3D game. Hidden IRL 002 registration and spectator forms are still shipped in the page.

### Cited Findings
- **Home navigation:** About IRL · How it works · Teams · Video game · Live & results · FAQs · PT/EN. The default language is PT. The footer reads "Internet Racing League · 2026 · Contact · Your registration · FAQs · Privacy". Title: "IRL | Internet Racing League". The og:image is only the 512 px icon. — [H](https://internetracingleague.com/)
- **Driver application** (modal still in DOM, three steps):
  1. Details: first/last name, email, phone with country code, country, city/state, date of birth, racing level (Amateur/Novice/Pro), gender (including Non-binary / Self-describe / Prefer not to say), height (cm), weight (kg), emergency contact.
  2. Driver and guardian.
  3. Review and submit.
  - Eligibility: "Brazilian citizen"; "turn 15 by December 31, 2026"; guardian co-signature required under 18; must "arrive by 8:00 a.m. on November 3, 2026, and, if I qualify, return by 8:00 a.m. on November 4" at own cost.
  - Selection: "50 Brazilian drivers selected in signup order from eligible, approved applications, plus up to 15 standby"; verify email and upload a government photo ID within 48 h; "Signing up does not guarantee a driving place"; ID "Files are deleted 90 days after the event". The driver waiver is signed on-screen.
  — [H](https://internetracingleague.com/)
- **Spectators** (modal): "Free general admission · 300 people maximum per day · Requests reviewed in registration order". Under-18s must attend with a guardian, and each attendee needs a place. Tickets were emailed by Fri 30 Oct, and attendees print the ticket or show the PDF. Admission "does not include driving or access to the track or restricted pit areas". — [H](https://internetracingleague.com/)
- **/registration ("Driver portal").** Email magic link valid 30 minutes, ID upload, status labels (pending / standby / "Vaga para pilotar confirmada"). Fallback: "Email delivery is not connected yet. Please contact info@…". The page is `noindex,nofollow` and the header still says "IRL 002 · NOV 3–4 / ALDEIA DA SERRA". — [Registration](https://internetracingleague.com/registration); [registration-portal.js](https://internetracingleague.com/assets/registration-portal.js)
- **Venue.** "Kartódromo Internacional Aldeia da Serra". Access: "Exit 32 · Rodovia Castello Branco… Follow Estrada Dr. Yojiro Takaoka for about 900 m; entrance on your right". There is a Google Maps directions link. The waiver locates it in Barueri/SP. — [EN](https://internetracingleague.com/assets/en.js); [Waiver](https://internetracingleague.com/documents/IRL-Driver-Release-PT-EN.pdf)
- **FAQ** (12 evergreen Q&As, PT/EN, "20261120-evergreen"). Every answer defers to "each event", e.g. "Age requirements… are confirmed in the information for each event", "Registration and attendance details, including any costs, are confirmed for each event." It has no concrete facts, no links to rules, and no IRL 003 info. — [FAQ](https://internetracingleague.com/faq.html)
- **Privacy notice** (updated 13 Oct 2026). It still opens with "Draft for the website preview. This notice describes the current test site. The legal organizer, legal bases… retention periods… and procedures for minors must be finalized before public registration and free ticket distribution."
  - Data collected: the driver and spectator fields above, waiver IDs, CPF/RG, address, emergency contact, typed signatures and the ID file.
  - Game: the public leaderboard may show first name, city, registration number and best lap. A session cookie lasts up to 1 year. Language is kept in localStorage.
  - Retention: ID access expires 3 Feb 2027 03:00 UTC; registrations, waivers and game results "do not yet have scheduled automatic deletion".
  - No automated WhatsApp messages. Rights requests go to Info@; LGPD is referenced.
  — [Privacy](https://internetracingleague.com/privacy.html)
- **Waiver v2.2.** Image rights last 5 years for some purposes and are indefinite for event content/archive. "No additional fee is owed"; Brazilian law; São Paulo courts. — [Waiver](https://internetracingleague.com/documents/IRL-Driver-Release-PT-EN.pdf)
- **/thegame** ("IRL — Play the track"), a Three.js 3D kart game:
  - Modes: Practice, Public Race "2× XP", Private Race (lobby code, "FRIENDS / 3 LAPS"), Leaderboard, Garage, Trophy Cabinet, account (username/email/password with 6-digit email code), levels/XP, keys, and loot "CASE 001 Club Gloves" ("Common 80% · Uncommon 20%… every pair has its own serial").
  - First-race reward "White Knuckle Gloves". Garage cosmetics (suits, helmet, gloves, shoes, seats, wheel, kart, tires, accessories) are "Same performance. Your choice of style."
  - Six circuits: Aldeia da Serra (online), Silverstone GPK, Unannounced circuit (Miami), Fun Kart (Le Bar-sur-Loup, France), Interlagos Kartódromo, T-Mobile Arena (Las Vegas). Practice-only tracks save times locally.
  - Trophy: "Senna Day — Complete a clean lap at Aldeia da Serra in under 55 seconds wearing the red Senna Day suit."
  - Controls: keyboard, gamepad and touch.
  - Demo broadcast grid names (Jon Vlogs, Tylil, Sofia Espanha, Coringa, Gaules, Luquet4, Paulinho o Loko, Tota) are "for this simulation only".
  — [thegame](https://internetracingleague.com/thegame); [tracks.js](https://internetracingleague.com/assets/kart-sim/tracks.js); [trophies.js](https://internetracingleague.com/assets/kart-sim/trophies.js); [CREDITS](https://internetracingleague.com/assets/kart-sim/CREDITS.md)
- **Public CREDITS.md** contains internal production notes:
  - "This file does not assert that the remaining prototype assets are cleared for public release."
  - Meshy credit spend, failed Tripo/Meshy attempts.
  - "exact sponsor retexturing remains outstanding".
  - Alpinestars/Arai-derived props described as "not… manufacturer-verified".
  — [CREDITS](https://internetracingleague.com/assets/kart-sim/CREDITS.md)
- **Linked sub-site: IRL creative library** (irl-broadcast-library.vercel.app). It covers the kart sticker kit ("Bone-white Flow kit"), track signage, "154 designs" of overlays (EN/PT), commentator booth (3 desk options), merchandise (tee, long sleeve, zip hoodie, hat), race suit ("10 black creator suits · invited drivers bring their own · local venue red + patches"), crew ("3 creatives · 2 films · 20 photographs"), and social assets ("Social artwork pending"). It links to "irl-private-preview.vercel.app". — [Broadcast library](https://irl-broadcast-library.vercel.app/)

### Inferences
- The game is the site's most developed asset and offers retention tools (accounts, XP, cosmetics, loot), but the homepage only links it as "Play video game".

### Gaps
- The private preview site was not inspected (it is private). The Silverstone/Fun Kart credits were not opened.

## Q6. UX, design and storytelling: what is unclear, inconsistent or underused?

### Takeaway
The site is visually polished and rules-rich, but it is stuck between "IRL 002 replay" and "IRL 003 next". It has no conversion path for IRL 003, contradicts itself on the next venue and on format and prize details, shows draft legal text, and hides its best story data (cards, draft, prize split, cross-event characters).

### Cited Findings (observations, with the page they come from)
- **No IRL 003 capture.** "Explore IRL 003" leads to a race-centre page with only "To be announced". There is no email or newsletter sign-up, no waitlist, and no city tease, while the meta description says Miami. — [H](https://internetracingleague.com/); [RC next](https://internetracingleague.com/race-centre?view=next)
- **Language glitches.**
  - The home page defaults to PT for EN browsers.
  - The PT footer shows the English "Contact".
  - EN spectator modal text contains "Abrir ingresso / PDF".
  - The rendered footer prints a literal "null".
  - The race centre says "ENG" and "Live & results" in EN by default, while the home page defaults to PT.
  — rendered DOM of [H](https://internetracingleague.com/) and [RC](https://internetracingleague.com/race-centre)
- **Wrong Guide text for IRL 001.** The RC Guide on IRL 001 still says "50-lap team relay. Three drivers share each kart", although 001 was individual. — [RC 001](https://internetracingleague.com/race-centre?event=001&view=teams)
- **Format copy vs reality.** The home page describes a "Local GP" and "Invited driver race", but the results show "Local Super Pole / Local elimination A & B / Invited Super Pole". "50 Brazilian drivers" were advertised, but there were 49 qualifying entries. — [H](https://internetracingleague.com/) vs [J2](https://internetracingleague.com/assets/race-centre/irl-002.json)
- **Card list mismatch.** "Black Pit Stop" in the results is not one of the 8 published cards. — [J2](https://internetracingleague.com/assets/race-centre/irl-002.json) vs [H](https://internetracingleague.com/)
- **Draft legal and trust signals.**
  - The privacy page is labelled "Draft for the website preview".
  - The waiver PDF has unfilled legal-entity placeholders.
  - CREDITS.md exposes internal notes.
  - No organiser identity (Future Studios) appears on the site.
  — [Privacy](https://internetracingleague.com/privacy.html); [Waiver](https://internetracingleague.com/documents/IRL-Driver-Release-PT-EN.pdf); [CREDITS](https://internetracingleague.com/assets/kart-sim/CREDITS.md)
- **Generic FAQ.** It gives no facts about IRL 002 outcomes, IRL 003 or how to become a creator, invited driver or sponsor. — [FAQ](https://internetracingleague.com/faq.html)
- **Missing audiences.** There is no sponsor or partner page, no press kit, no creator roster or bios, no "about the team", and no metrics (views, attendance). — site-wide crawl of [H](https://internetracingleague.com/)
- **Results storytelling gaps.**
  - Race centre: no lap charts, penalties, card targets or driver-change data ("not been supplied").
  - The Interlagos map is "pending".
  - Typos persist in IRL 001 names ("Guilhreme").
  - The prize split is buried in a notes field.
  — [RC 002](https://internetracingleague.com/race-centre?event=002); [J1](https://internetracingleague.com/assets/race-centre/irl-001.json)
- **Visual system.**
  - Light "paper" theme (#f3f4f0 theme colour; dark #101213 alternative in the RC).
  - Adobe Typekit kit mwb2xgs plus a custom "IRL Marker" handwriting font and Courier/mono for timing.
  - Pastel 10-colour team palette.
  - Large uppercase editorial headlines ("FROM THE SCREEN. TO THE STARTING GRID.", "EVERY LAP. EVERY MOMENT.").
  - Photography from IRL 001 and 002.
  - The copy tone is short, declarative and bilingual.
  — [H](https://internetracingleague.com/); [RC](https://internetracingleague.com/race-centre); [site.css](https://internetracingleague.com/assets/site.css)
- **Calls to action.** Current CTAs are "Watch the race", "Play video game", "Live & results", "View results", "Venue & directions" and "Explore IRL 003". Registration CTAs are disabled outside the registration window (code). — [H](https://internetracingleague.com/); [registration-opening.js](https://internetracingleague.com/assets/registration-opening.js)
- **Stale/legacy residue.**
  - The ~34 KB copy bundle is mostly pre-event text, including the illustrative-lineup disclaimer "The creator lineup shown below is illustrative".
  - The /api/config tryout prize text is out of date.
  - The /registration header still targets IRL 002.
  — [EN](https://internetracingleague.com/assets/en.js); [api/config](https://internetracingleague.com/api/config); [Registration](https://internetracingleague.com/registration)
- **No SEO basics.** No sitemap or robots.txt (404). The og:image is just the icon. — [sitemap.xml](https://internetracingleague.com/sitemap.xml)

### Inferences
- Quick wins:
  - Settle the IRL 003 message (Miami vs LA) and add an email/waitlist capture.
  - Fix the language defaults and glitches.
  - Finalise the privacy text and waiver entity.
  - Move CREDITS.md out of public view.
  - Align the rules page with the format that actually ran (Super Pole/elimination), and add "Black Pit Stop" or correct it.
  - Publish the prize split and card-play story.
  - Add creator and driver profile pages that connect IRL 001 → 002 characters (Jon Vlogs, Stereo, Sofia Espanha).
  - Add a sponsor/partner page.
- The game (accounts, XP, cosmetics) could serve as a funnel into IRL 003 registration and sponsor activations. Today it is under-promoted.

### Gaps
- No analytics or traffic data was available. Mobile layout was not screenshot-audited in detail (desktop full-page screenshots are saved in scratchpad `research-web/rendered/home_*.png`).
