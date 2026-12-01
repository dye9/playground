# Launch checklist (legal, trust, accessibility)

Source: "vibe-coded legal checklist" reel (19 items), regrouped by **when it applies**. A guide, not legal advice.
For paid products, client contracts or anything handling money, health or kids' data, have a lawyer check it.
Laws differ by region; the big ones are EU/UK GDPR + ePrivacy (cookies), US state privacy laws (e.g. California),
the European Accessibility Act (applies to many EU-facing consumer sites and apps since June 2025), and
consumer-protection rules on reviews and claims (e.g. the US FTC rule banning fake reviews).

## Every site (portfolio included)
- **Accessibility** (also the right thing to do): color contrast (WCAG AA 4.5:1 text), keyboard-usable forms and
  menus, visible focus, image **alt text**, clear button labels ("Send message", not "Submit"),
  `prefers-reduced-motion` respected. See `ui-craft.md`.
- **Image and font rights:** only use assets you made, licensed or that are properly free (check the license:
  CC BY needs credit; "free for personal use" is not commercial). Includes AI-generated images: check the tool's terms.
- **No unproven claims, no fake reviews or testimonials.** Quote real clients only, with permission.
- **Contact / business details:** who runs the site and how to reach you (required for businesses in the EU/UK).

## As soon as you collect or track anything
- **Only necessary data.** Don't ask for fields you don't need.
- **Privacy policy:** what you collect, why, who processes it (hosting, analytics, form tools), how to get it deleted.
- **Analytics:** prefer cookieless, privacy-friendly analytics (e.g. Vercel Web Analytics, Plausible), which often
  avoids a cookie banner. Google Analytics and ad pixels usually need consent in the EU/UK.
- **Cookie policy + consent banner** only if you set non-essential cookies: reject must be as easy as accept, with
  nothing loaded before consent.
- **Third-party embeds** (YouTube, maps, social widgets) set cookies too. Use privacy modes
  (`youtube-nocookie.com`) or click-to-load placeholders.

## Selling anything (shop, game, paid app, client work)
- **Terms and conditions**, **refund/cancellation policy** (EU consumers usually get 14 days for many purchases;
  digital content has specific consent rules), clear prices incl. tax, business details.
- **Games:** platform rules (Steam, App Store, Google Play), age ratings (IARC), and extra care if children may play
  (COPPA in the US, age-appropriate design codes in the UK/EU).

## Before launch, quick pass
Run a Lighthouse accessibility audit + keyboard-only walkthrough · `/security-review` if there are forms, logins or keys ·
check every asset's license · read the privacy policy against what the site really does · "Other risks": anything
regulated (health, finance, kids) gets a professional review.
