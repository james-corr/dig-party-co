---
Date last edited: 08_13_26
Date created: 08_11_26
---

# Dig Party Co. — demand-test landing site

A three-page site built to answer one question: **will a Wilmington-area parent pay $700 for a
two-hour construction-themed party in their driveway?**

Not a marketing site with a form on it. A form, with a marketing site around it.

## What's here

```
site/
├── index.html    # the long landing page (hero → how → included → pricing → FAQ → CTA)
├── book.html     # the form + live price calculator — this is the experiment
├── thanks.html   # confirmation; the Meta conversion event fires here
├── styles.css    # one stylesheet
├── calc.js       # keeps summary card, button, and hidden email fields in sync
├── vercel.json   # cache + security headers
├── robots.txt    # home indexable, form pages not
├── sitemap.xml
└── assets/       # WebP renders of the trailer interior
templates/
└── lead-reply-emails.md   # send one within 24h of EVERY submission
plans/
└── 08_11_26_landing-site-demand-test_plan.md
```

## Before it goes live — 2 things only you can do

Domain registration is deferred for now — the site runs on the Vercel-issued URL below until
a real domain is added.

### 1. Create a Formspree account (free, 5 min, no card)
1. Sign up at [formspree.io](https://formspree.io), create a new form.
2. Copy the endpoint — it looks like `https://formspree.io/f/xyzabcde`.
3. In `site/book.html`, replace `YOUR_FORM_ID`:
   ```html
   <form id="bookingForm" action="https://formspree.io/f/YOUR_FORM_ID" method="POST">
   ```
   Free tier is 50 submissions/month, which is well above the green-light threshold.

### 2. Create a Meta Pixel
1. Meta Events Manager → create a pixel → copy the ID (a long number).
2. Replace `YOUR_PIXEL_ID` in **all three** HTML files (it appears once per page).

Without step 2 the site still works — you just can't measure cost per lead, which is the
number the whole test turns on.

## Deploy

**Live now:** https://dig-party-co.vercel.app — deployed via the Vercel CLI to the
`james-corrs-projects/dig-party-co` project. Source is at
[github.com/james-corr/dig-party-co](https://github.com/james-corr/dig-party-co) (public).

To ship a change:

```bash
cd site
vercel                 # preview URL
vercel --prod          # live at dig-party-co.vercel.app
```

When the real domain is registered, add it in the Vercel dashboard: **Settings → Domains →
add `digpartyco.com`** and follow the DNS instructions. Also flip on **Analytics** (free)
while you're in there.

## Run it locally

```bash
cd site
python3 -m http.server 4321
# open http://localhost:4321
```

## Pricing (change it in two places if it moves)

Rate card: **$300/hr for the first two hours (minimum) + a $100 delivery & cleaning fee.**
Extra hours after that are $100. All day is a flat $900.

| Package | Price | Note |
|---|---|---|
| The Short Shift | $700 | 2 hrs × $300 + $100 delivery — our minimum |
| The Full Shift | $800 | 3 hrs · ★ featured |
| All Day | $900 | up to 10 hrs |

**There is deliberately no 4-hour card.** On the rate card, 4 hours works out to
$600 + $100 + $200 = $900 — exactly the All Day price. Selling both would make the 4-hour
option strictly worse for the customer, so the ladder stops at 3 hours and hands anyone who
wants longer straight to All Day. The pricing note on the page says this out loud.

Every package includes delivery, setup, a safety walkthrough at drop-off, teardown, cleanup,
**six child-size and two adult-size hard hat & vest sets, 20+ construction toys, a kid-size
tool bench, a Lego wall**, and **two 6-foot rectangle tables, 10 chairs and a 10×10 tent**.

Delivery is a single flat $100 anywhere inside the 25-mile radius. There is no
out-of-area surcharge anywhere in the copy — don't reintroduce one.

**No host stays for the party.** We deliver, build the site, walk you through it, and come back
to tear down. The copy across the site reflects this — don't reintroduce "host included" language.

Prices live in **`index.html`** (the pricing cards) and **`book.html`** (the `data-price`
attributes on the package radios). `calc.js` reads `data-price`, so `book.html` is the source
of truth for anything the visitor is actually quoted — but the two must be kept in step.

## Reading the result

Set the bar before spending. Anchored to the Stage 1 threshold in the validation doc:

- **Spend:** $300–500 on Meta over 2–3 weeks, parents of 3–8 year olds, 25 mi around Wilmington.
- **Green light:** ≥15 *serious* leads per $500 (≈$33/lead) → build the trailer.
- **Ambiguous:** 5–15 → retest with better photos or a different price.
- **Red light:** <5 → no-go, don't buy the trailer.

*Serious* = real date within 8 weeks + valid DE/PA/NJ/MD ZIP + working phone.

Also track: package mix ($700 vs $800 vs $900), ZIP clustering, and `/book.html` views vs
`/thanks.html` views. That last ratio separates "the price is wrong" from "the concept is wrong."

## Honesty guardrails already built in

The site does not claim a track record — no fabricated testimonials, review counts, or years
in business. The footer and the form both state that no payment is taken and that submitting
doesn't create a booking. **The remaining obligation is yours:** reply to every single lead
within 24 hours using `templates/lead-reply-emails.md`.

## Imagery

`site/assets/*.webp` are AI-generated concept renders, cropped to remove the generator's
watermark. Five are in use:

| File | Where |
|---|---|
| `outside_kids.webp` | Hero (top) **and** gallery (middle) — kids on the tailgate |
| `inside_kids.webp` | Hero (bottom) — kids in the sand pit |
| `inside_no_kids.webp` | "Inside the trailer" split section |
| `wall_vests.webp` | Gallery (left) — gear wall |
| `outside_no_kids_two.webp` | Gallery (right) — golden-hour exterior; also the `og:image` |

`outside_kids.webp` deliberately appears twice — once in the hero, once in the gallery. That
was the requested layout, but it is the one thing on the page that reads as an oversight. The
fix, if it ever bothers you, is to drop the gallery's middle slot and run two figures; the grid
handles two without any CSS change.

`outside_no_kids.webp` is converted but unused (near-duplicate of `outside_no_kids_two`,
harsher light) — which is why it isn't the answer to the duplicate above.

`logo-mark.svg` is hand-drawn vector — the excavator off the trailer decal, redrawn rather
than cropped (the decal in the renders is perspective-skewed and blurry). It appears in the
header and footer logo plate on all three pages, and in the white "decal" panel above the
closing CTA on the home page.

Two of these show children who don't exist at a party that never happened. That's a stronger
claim than an empty trailer, and it was an explicit call rather than a default. Worth knowing
if the copy or the claims ever get scrutinised.

One visible artifact: the "DO NOT ENTER" sign inside the trailer renders as garbled text in
several images. Small at display size, but it's there.

Replacing all of these with photographs of a real setup is the single highest-leverage
improvement available before spending on ads.
