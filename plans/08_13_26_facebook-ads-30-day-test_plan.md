---
Date last edited: 08_13_26
Date created: 08_13_26
---

# Plan: 30-Day Facebook Ads Demand Test

## The one thing this answers

Same question as the landing site itself: will a Wilmington-area parent pay $700–$900 for this
party? This plan is just the "get real strangers to the site" half — paid Facebook/Instagram ads,
run inside a **~30 minutes/day** budget after a one-time setup push, spending **$300–500 over
2–3 weeks** per the existing threshold in `08_11_26_landing-site-demand-test_plan.md`.

## Decisions locked in (08/13/26)

- **Imagery ships as-is.** The AI-generated hero shots run in ads unmodified. James reviewed them
  and isn't worried about the sign artifact; no further imagery work planned before launch.
- **Ads send traffic to the built site**, not Meta's native Instant Form. A lead who reaches
  `/thanks` has already seen the $700–$900 price and picked a package — closer to "serious" by
  the site's own definition than a frictionless in-app form would produce.
- **Both channels run together:** paid Facebook/Instagram ads *and* free organic posts in local
  Wilmington/DE parent Facebook groups, the channel the market-research doc already flagged as
  proven for this customer.

## Already working in your favor

- The 3-page funnel is built and honest — no fake reviews, clear "nothing charged" language.
- The lead-reply protocol (`templates/lead-reply-emails.md`) is written. The only obligation left
  is doing it within 24 hours, every time.
- **The pixel is already wired to fire the right event at the right moment:** `PageView` on all
  three pages, `InitiateCheckout` on `book.html`, `Lead` on `thanks.html`. A Meta "Leads" campaign
  optimizes directly against `Lead` out of the box — this is exactly the setup Meta expects.
  Nothing to build here, just IDs to swap in.
- The green/ambiguous/red-light thresholds are already defined in
  `08_11_26_landing-site-demand-test_plan.md`. This plan doesn't redefine them — it just gets
  traffic to the instrument that measures against them.

---

## Phase 0 — One-time setup (the part that *won't* fit in 30 min/day)

Budget a couple of real sittings (roughly 2–3 hours total) before the ad-spend clock starts.
Everything after this fits the daily budget; this doesn't.

| # | Task | Where | ~Time | Why |
|---|------|-------|-------|-----|
| 1 | Register `digpartyco.com` | Cloudflare Registrar or Namecheap | 10 min | Blocking item from README |
| 2 | Create Formspree account, swap `YOUR_FORM_ID` in `book.html` | formspree.io | 5 min | Blocking item from README |
| 3 | Deploy to Vercel, connect domain | Vercel dashboard | 15 min | Site isn't live yet |
| 4 | Set up `hello@digpartyco.com` | Cloudflare Email Routing (free) → forward to your Gmail, then add it as a Gmail "Send As" alias | 20 min | `lead-reply-emails.md` assumes a real monitored address, not a no-reply — this doesn't exist yet |
| 5 | Create Meta Pixel, swap `YOUR_PIXEL_ID` in all 3 HTML files | Meta Events Manager | 10 min | Blocking item from README |
| 6 | Create a Facebook Page for Dig Party Co. | facebook.com/pages/create | 15 min | Required before any ad can run — and it's the first thing a skeptical parent clicks to check "is this real" |
| 7 | Meta Business Manager → Ad Account → add a payment method | business.facebook.com | 20 min | See note below on new-account limits |
| 8 | Find and join 3–5 local Wilmington/DE parent Facebook groups; read each one's rule on promotional posts before posting anything | Facebook search | 20 min | Some groups ban business posts outright or restrict them to a specific weekly thread — check first or risk a removal/ban |
| 9 | *(Recommended, optional)* One-paragraph privacy note on the site | `site/*.html` | 10 min | The form collects name, email, phone, address. A lead-gen page with zero privacy language is a more common trigger for Meta ad-review friction than most people expect. I can draft this in one message if you want it. |
| 10 | Crop existing images to ad ratios | Live inside Meta Ads Manager's own crop tool when you build the ad — no extra software needed | 10 min | Most Facebook/Instagram inventory today is vertical (Reels/Stories), not the square/landscape shape the site images are cropped to |
| 11 | Ad copy | — | — | I'll draft 3–4 variants when you're ready; costs you nothing |

**New-ad-account note:** Meta commonly caps a brand-new ad account's daily spend (sometimes as
low as $50/day) and may ask for a one-time ID check the first time you add a card. This is
routine, not a sign anything's wrong — just don't be surprised by it, and don't try to launch at
full daily budget on day one.

---

## Phase 1 — Campaign setup

- **Objective: Leads**, destination = your website, conversion event = `Lead` (already firing on
  `/thanks.html`). Nothing else to configure here — the pixel work is done.
- **One campaign, one ad set** to start. Don't build more structure than a $300–500 test needs.
- **Budget pacing:** $500 over 21 days is about $24/day, but start lower — **$15–20/day for the
  first 4–5 days.** That gives you room to kill a bad creative before most of the budget is spent,
  and matches the new-account ramp above.
- **Targeting:** the 25-mile Wilmington radius (or the DE/PA/NJ/MD logic already baked into your
  "serious lead" definition), ages roughly 28–45. At this budget, use Meta's **Advantage+
  audience** with those two guardrails rather than hand-stacking interests — narrow interest
  targeting tends to underperform broad + Meta's own targeting once budgets get this small.
- **Placements: Automatic.** Don't restrict to just Feed — you'll lose reach and pay more per lead
  for no real benefit at this budget.
- **Creative:** run 2–3 versions at once, in vertical crops (4:5 and 9:16) alongside the original
  square/landscape. Let the worse performers get less delivery naturally rather than manually
  picking a "winner" on day one.

---

## Phase 2 — The daily 30 minutes (roughly Days 1–21)

1. Check Formspree — reply to every lead within 24 hours using `templates/lead-reply-emails.md`,
   log serious/curious in the tracking sheet the template already describes.
2. Skim ad comments — reply to genuine questions, hide spam. See "the scam question" below.
3. Glance at cost-per-lead in Ads Manager. **Don't touch anything for the first 4–5 days** even if
   it looks expensive — the algorithm needs a run-in period, and reacting early just resets it.
4. Check and reply to comments on the organic group posts — same 24-hour discipline applies there.
5. Once a week: look at package mix ($700 vs $800 vs $900) and ZIP clustering — both already
   captured by the form, no extra tooling needed.

## Phase 3 — Read the result (roughly Day 21–30)

- Stop spend at $500 or 3 weeks, whichever comes first.
- Tally serious vs. curious leads against the existing thresholds: **≥15 serious leads per $500
  → green light. 5–15 → ambiguous, retest. <5 → red light, don't buy the trailer.**
- Also look at `/book.html` views vs. `/thanks.html` views — that ratio is what tells you whether
  the *price* or the *concept* is the problem, per the original plan.

---

## What you're not thinking about yet

- **New ad accounts have a trust ramp.** Covered above — expect a lower spend cap and possibly an
  ID check early on. It resolves itself with a bit of clean billing history.
- **iPhone conversions will undercount.** Apple's privacy changes mean the pixel misses some
  iOS-based conversions — your real numbers are probably a bit better than what Ads Manager shows.
  Fixing this properly means adding Meta's server-side Conversions API, which is real engineering
  work — not worth it for a one-time $500 test. Just know the dashboard number is a floor, not the
  exact truth.
- **Facebook group rules vary a lot.** Some ban promotional posts outright, some require a
  specific weekly thread, some are fine with it if it's framed as "we're testing something local,
  would love feedback" rather than a hard sales pitch. Check each group's rules before posting —
  addressed in Phase 0, task 8.
- **Ad review can bounce your first submission.** This is common and usually fixable in minutes
  (a missing landing-page link, unclear text), but it eats a day if you're not expecting it. Leave
  a 24–48 hour buffer between "ads submitted" and "ads need to actually be live."
- **The "is this a scam" comment.** You're collecting real names, emails, and phone numbers for a
  business that doesn't have a trailer yet. Expect at least one skeptical comment. The honest
  answer — "we're testing real demand before we spend on the trailer, no payment is ever taken
  here" — is actually a good look and matches the site's own copy. Don't get defensive if it comes
  up; a calm, direct reply reads better than silence or an argument.
- **This isn't a Meta "Special Ad Category."** Housing, employment, credit, and social-issue ads
  carry extra restrictions (no age/location narrowing, for example). A kids' party rental doesn't
  fall into any of those, so you get Meta's normal full targeting toolkit — one less thing to
  worry about.

---

## Next step

Say the word and I'll draft the ad copy (3–4 headline/primary-text variants) and the privacy note
from Phase 0, task 9 — both are quick and unblock the rest of this plan.
