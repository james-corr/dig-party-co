---
Date last edited: 08_12_26
Date created: 08_11_26
---

# Plan: Demand-Test Landing Site for the Construction Party Trailer

## Context

> **Pricing superseded 08/12/26.** The rate card is now $300/hr for the first two hours
> (minimum) + a flat $100 delivery & cleaning fee, then $100/hr, with All Day at $900 for
> up to 10 hours — shipping as $700 / $800 / $900. Prices quoted below this line are
> historical. `README.md` and `CONTEXT.md` are the current source of truth.

You want to know one thing before spending $12k–$30k on a trailer: **will a Wilmington-area parent actually pay $700 for a two-hour construction-themed party in their driveway?**

Your validation doc reached a "cautious GO" but flagged the real gap — the concept is proven in California and Utah, and there is no direct competitor within 120 miles of Wilmington, which means local demand is *unproven*, not merely unserved. The doc's own Stage 1 recommendation is to test cheaply before buying anything.

This site is that test instrument. It is not a marketing site that happens to have a form — it is a form that happens to have a marketing site around it. Every page exists to move a stranger from an ad click to a submission that carries a real date, a real ZIP, and a real phone number at a price they saw before they typed.

We are modeling on **hoopdelaware.com** (arcade basketball trailer, Delaware, same customer, same "party comes to you" model, same price band). Their sitemap has 18 URLs. We need three.

---

## The page set

### What we build

| URL | Purpose | Why it earns its place |
|---|---|---|
| `/` | One long landing page: hero → how it works → what's included → **pricing** → what's inside → FAQ → CTA bands | Everything Hoop Delaware spreads across five pages. One page means one thing to write, one thing to load fast, one scroll to measure. |
| `/book` | The intent form with a live price calculator | The experiment. This is the only page whose performance actually matters. |
| `/thanks` | Confirmation + conversion event fires here | Gives you a clean, countable conversion. Cost-per-lead = ad spend ÷ `/thanks` views. |

That's it. Three URLs.

### What we cut from Hoop Delaware's sitemap, and why

- **10 blog posts** — an SEO play that pays off in 6–12 months. You're buying traffic, not earning it. Irrelevant to this test.
- **`/store`** — no merch exists.
- **`/about`** — folds into a short section on `/`. It's also the page where a pre-launch business is most tempted to invent a founder story, and the least useful thing to fabricate.
- **Separate `/pricing`, `/gallery`, `/faq`** — sections on `/` instead. If ads later need a dedicated high-intent pricing destination, splitting `/#pricing` into `/pricing` is a 20-minute job. Don't pay for it now.
- **`/404`** — Vercel's default is fine.

**The reasoning, plainly:** every extra page is a place a visitor can go that isn't the form. For a paid-traffic test with a 2–3 week life, page count is a liability. Hoop Delaware's structure is correct for an established business earning organic search traffic over years. It is the wrong structure for a hypothesis test.

---

> **Superseded 08/11/26:** delivery dropped to $50 and the "host stays the whole party" model
> was removed. Live pricing is **$650 / $750 / $850**. See `README.md` for current numbers —
> the block below records what was originally planned.

## The pricing block

Displayed with delivery folded into every headline number, so nothing feels like a bait-and-switch at checkout:

| Package | Price | Note |
|---|---|---|
| **3 Hours** | **$700** | Our minimum. The number under test. |
| **4 Hours** | **$800** | ★ Most Popular (visually emphasized) |
| **All Day** | **$900** | Up to 8 hours |
| Extra hour | +$100 | |

Fine print under the table: *"All prices include delivery, setup, and cleanup ($100 delivery fee included). 3-hour minimum."*

**Two things to know about this ladder:**

1. **All Day at $900 is only $100 more than 4 hours.** That makes it look like an obvious deal and many people will pick it. That's not a bug — if the answer comes back "people happily pay $900," that's a *better* finding than the one you asked for. But it does mean you may get less clean data on the $700 question specifically. The form records which package each person picked, so you'll be able to separate the two.
2. **We assume All Day includes delivery.** You didn't specify. If it's $900 + $100, tell me and I'll show $1,000.

---

## The form (`/book`) — the actual instrument

Fields, in order. Each one is either a qualification filter or a data point you need:

| Field | Why |
|---|---|
| Party date + backup date | A specific near-term date is the single strongest intent signal. Vague/far-future = tire-kicker. |
| ZIP code | Confirms they're inside a plausible drive radius, and shows you where demand actually clusters. |
| Number of kids | Capacity planning + tells you if the 12-kid rotation model fits real parties. |
| **Package selector (radio)** | Prices visible, **live total updates as they choose**. They must see the number before they commit. |
| Setup surface (grass / driveway / other) | Someone who answers this has mentally pictured the trailer in their yard. Quiet intent signal. |
| Name, email, phone | Phone is required. A real phone number is a meaningful commitment. |
| "How'd you hear about us?" (optional) | Attribution. |

Submit button: **"Request This Date"**, with the live total shown right above it.

**How you'll grade a lead:** real date within 8 weeks + valid DE/PA/NJ/MD ZIP + working phone = *serious*. Anything missing those = *curious*. Report both counts separately; only the serious ones test the hypothesis.

---

## Stack and setup

- **Hand-built static HTML/CSS**, one small JS file for the price calculator. No framework, no build step.
- **Vercel free tier** for hosting. Deploys from a local git repo, connects the domain, ships in minutes.
- **Formspree free tier** for the form backend — emails you every submission and gives you a CSV export. This is the one account **you** need to create (5 minutes, no card). Alternative if you'd rather have a spreadsheet: a Google Apps Script webhook writing to a Google Sheet, free and unlimited, but ~20 more minutes of setup.
- **Tracking:** Meta Pixel (Facebook/Instagram is your channel — your own doc points at local parent groups) + Vercel Web Analytics (free, one line). Conversion event fires on `/thanks`.

### Files to create

```
dig_party_co/
├── site/
│   ├── index.html          # the long landing page
│   ├── book.html           # form + price calculator
│   ├── thanks.html         # confirmation + conversion event
│   ├── styles.css          # single stylesheet, construction palette
│   ├── calc.js             # live price total on /book
│   └── assets/             # logo, images, favicon
├── plans/
│   └── 08_11_26_landing-site-demand-test_plan.md   # this plan, moved here on approval
└── CONTEXT.md              # updated with site URL + test status
```

---

## Name and domain — DECIDED

**Dig Party Co. — `digpartyco.com`** (verified available at the Verisign registry, ~$12/yr).

Deliberately **not** geo-locked. Delaware is market one, PA is market two, NJ follows — a name with a state in it would need a rebrand at exactly the moment the business starts working.

Checked and clear: no kids' party or construction-play business operates under this name. The taken `digparty.com` is an unrelated digital-marketing site — different category, no confusion risk.

- **Optional:** `thedigparty.com` is also open as a $12 defensive redirect.
- **Honest caveat:** the category is a crowded "Dig" neighborhood (Kids Dig, Dig Dig for Kids, Dig This, Dig World, Little Diggers, Mini Builders Play Co.). None are in your market and none collide directly, so there's no legal problem — but the name is less nationally distinctive than it will feel locally. Irrelevant for a Delaware demand test; worth revisiting only if you expand hard.
- **Off the table for trademark reasons:** Little Diggers (franchising since Jan 2025), Mini Builders, Dig World, Diggerland, Kids Dig.

Brand direction for the build: construction-yellow and safety-orange on charcoal, heavy condensed type, hazard-stripe accents, hard-hat iconography. The visual language is already extremely well-established in parents' minds — lean on it rather than inventing something.

---

## Two open items that need your call

**1. Photography — the biggest unsolved problem.** You don't have a trailer, so you have no photos of it. The Mini Builders images in `example_images/` belong to another business and can't be used. Three ways out:

- **Recommended:** skip a photo gallery for v1. Build an illustrated "What's Inside The Trailer" section — a clean graphic cutaway with the sand pit, ride-on diggers, hard hats, tool wall — plus licensed stock of kids playing in sand for the hero. Honest, fast, and a graphic actually explains the concept better than a photo does.
- Buy stock photography of construction-themed kids' parties. Cheap, but generic, and a sharp parent may reverse-image-search it.
- Build a minimum physical setup (sand containment + 2 diggers + hard hats, under $1,000 per your Stage 1 plan), stage one afternoon of photos, then run ads. Slowest, but the ads will convert far better and the photos become real assets.

**2. Honest handling of every lead that comes in.** Your `CONTEXT.md` already rules out taking money or bookings, which is the right call. The piece that still needs to exist: a prepared reply, sent within 24 hours, telling each person their date isn't available and offering to notify them when it opens. Without it, someone plans a five-year-old's birthday around a party that isn't coming. I'll draft that email as part of the build — it costs nothing and it's the difference between market research and a bad experience for a real family. I'd also set the site copy to "Now booking for Spring 2027" so nothing implies next weekend is bookable.

---

## Define success before you spend

Set the bar now so the result can't be rationalized later. Anchored to your doc's Stage 1 threshold (6–8 paid parties in 8–10 weeks):

- **Spend:** $300–500 on Meta over 2–3 weeks, targeting parents of 3–8 year olds within 25 miles of Wilmington.
- **Green light:** ≥15 *serious* leads per $500 (≈$33/lead). Build the trailer.
- **Ambiguous:** 5–15 serious leads. Test again with better photos or a different price before deciding.
- **Red light:** <5 serious leads. That's your no-go signal — exactly as your doc's "(c) Stage-1 bookings below ~4 parties → do not buy the trailer" threshold describes.
- **Also record:** package mix (how many chose $700 vs $800 vs $900), ZIP clustering, and how many people reached `/book` but abandoned before submitting. That last number tells you whether the price or the concept is the problem.

---

## Build order

1. Register `digpartyco.com` — **you do this**, ~$12 at Cloudflare or Namecheap.
2. Create the Formspree account and send me the form endpoint — **you do this**, 5 min.
3. I build `styles.css` + `index.html` (hero, how it works, what's included, pricing, what's inside, FAQ, CTAs).
4. I build `book.html` + `calc.js` with the live price total, then `thanks.html`.
5. I wire Formspree, Meta Pixel, and Vercel Analytics.
6. I deploy to Vercel, connect the domain, and draft the 24-hour reply email.
7. You review the live site; we fix copy and the price ladder before any ad spend.

---

## Verification

Before this is called done:

- **Local:** run `python3 -m http.server` in `site/` and click every path — `/` → `/book` → `/thanks`, plus every in-page anchor and CTA.
- **Price calculator:** select each package and confirm the displayed total matches $700 / $800 / $900, and that adding an extra hour adds exactly $100. Confirm the total shown above the submit button matches the selected package.
- **Form round-trip:** submit a real test entry and confirm the email lands in your inbox with every field intact, and that the browser reaches `/thanks`.
- **Tracking:** use Meta's Pixel Helper extension to confirm the conversion event fires on `/thanks` and only there. Confirm Vercel Analytics records the pageview.
- **Mobile:** test on your actual phone at 375px width. Ad traffic will be ~85% mobile — if the form is awkward on a phone, the test measures your form, not your market.
- **Speed:** run PageSpeed Insights. Mobile score should be 90+. A slow page loses paid clicks before anyone sees the price.
- **Copy check:** confirm no sentence claims a party has already happened, and that the booking window is clearly stated.

---

*On approval, this file moves to `dig_party_co/plans/08_11_26_landing-site-demand-test_plan.md` per the builds workspace convention.*
