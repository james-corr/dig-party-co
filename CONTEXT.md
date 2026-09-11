---
Date last edited: 09_10_26
Date created: 08_11_26
---

# builds - dig_party_co

## What happens here

You are helping James evaluate a business opprotunity -- a rental business for a "construction site" in a box trailer. The goal right now is to validate if there is any real interest in this concept by building a website and spinning up some advertising to see if there is any real interest for something like this at all. We are not going to actaully sell any bookings but we are going to accept bookings as if we were already doing this.


## Rules
- We will be "faking it" until we make it, we're not going to take anyone's money or bookings but we are going to pretend to be established already
- **But every lead gets a real reply within 24 hours.** Templates in `templates/lead-reply-emails.md`. Someone may be planning a kid's birthday around the answer — a lead that never hears back is the one outcome this test must not produce.
- No fabricated social proof. No invented testimonials, review counts, or years in business. Forward-looking claims about the service are fine; a fake track record is not.

## Current state (08/13/26)

**Brand:** Dig Party Co. — `digpartyco.com` (available as of 08/11/26, not yet registered).
Deliberately non-geographic: Delaware is market one, PA market two, NJ after.

**Site:** built, deployed, and live at **https://dig-party-co.vercel.app** (no custom domain
yet — that's still on James). Repo: **https://github.com/james-corr/dig-party-co** (public).
Three pages in `site/`: `index.html` (landing) → `book.html` (form + live price calculator) →
`thanks.html` (conversion). Plain HTML/CSS/JS, no build step, deployed via the Vercel CLI
(`vercel --prod` from `site/`) to the `james-corrs-projects/dig-party-co` project.

**Pricing under test (as of 08/12/26):** $700 / 2 hrs · $800 / 3 hrs (featured) · $900 all day
(up to 10 hrs). Rate card is $300/hr for the first two hours (minimum) + a flat $100 delivery
& cleaning fee, then $100/hr after. The core hypothesis is now the **$700** number.

No 4-hour package exists on purpose: 4 hours prices to exactly $900, the same as All Day, so the
ladder stops at 3 and points longer parties at All Day. See README for the full reasoning.

**Delivery is a flat $100 inside a 25-mile radius of Wilmington, with no out-of-area surcharge
anywhere in the copy.** Don't reintroduce one.

**Every rental includes:** trailer + sand pit + machines, **six child-size and two adult-size
hard hat & vest sets, 20+ construction toys, a kid-size tool bench, a Lego wall**, delivery,
setup, a safety walkthrough at drop-off, teardown/cleanup, and **two 6-foot tables, 10 chairs
and a 10×10 tent**.

**No host stays for the party** — we set up, walk the customer through it, leave, and come back to
tear down. Site copy reflects this; do not reintroduce "host included" language.

**Blocked on two things only James can do** — create a Formspree account (form endpoint,
`book.html` still points at the `YOUR_FORM_ID` placeholder), create a Meta Pixel. Domain
registration is deferred by choice (site runs on the `.vercel.app` URL for now). See `README.md`.

## Planning & launch prep (as of 09/10/26)

The demand test itself is unchanged — site still live on the `.vercel.app` URL, still blocked on
Formspree + Meta Pixel (James only), ads not yet running. Alongside it, planning for **what a
real launch would cost and require** has begun. This is contingency work for *if* the test
passes; it does not change the "faking it" rules above.

**Startup cost sheet** — `plans/09_05_26_startup_cost_estimates` (plain text) + a styled
`.html` render. Three scenarios: **~$11.3k lean / ~$18.1k base / ~$27.1k comfortable** to be
booking-ready, ~$4.8–6.3k/yr fixed after launch, break-even ≈ **36 parties** (about one per
weekend across a Mar–Nov season). **Excludes a tow vehicle.**

**`biz_docs/`** — insurance requirements, a liability waiver, and a Delaware formation
sequence, drafted 09/10/26:

- `order_of_operations_09_10_26` — the sequence to actually stand this up: (1) form the DE
  LLC (needs a registered agent), (2) get an EIN, (3) open a business bank account, (4) **buy
  the tow truck under the LLC** — dealers will likely want James to personally co-sign since
  the LLC is new, but registration stays in the LLC's name — (5) bind commercial insurance
  before the first tow. This answers the cost sheet's open "does James have a tow vehicle?"
  question: the plan assumes *buying* one, not that he already owns one — so that $25–45k is
  real and still unbudgeted anywhere.
- `insurance_specs_09_10_26` — the coverage to shop for: CGL $1M occurrence / $2M aggregate
  with explicit "mobile interactive entertainment" coverage and no exclusion for loose media
  (sand) or toy tools; commercial auto covering the tow vehicle + trailer; Inland Marine,
  **$15,000**, for the interior build-out and toys; participant medical payments, $5k–$10k per
  person; unlimited blanket Additional Insured COIs for venues/schools. Includes a ready-to-send
  broker outreach template. No price yet — the cost sheet's $1,800–$2,500 estimate is still a
  placeholder until real quotes land, and its **$3,500/yr go/no-go trigger still applies.**
- `liablity_waiver_draft_09_10_26` — a full waiver/release for DigPartyCo LLC (DE governing
  law): assumption of risk, release + covenant not to sue, indemnification, medical consent.
  Confirms the **unstaffed, drop-off model** already in this file's rules, and adds two
  operational specifics not documented anywhere else: a hard cap of **10 children inside the
  trailer at once**, and a pre-entry safety checklist (trailer unhitched, wheel-chocked,
  leveled on stabilization jacks) before any guest enters.

**Two things worth a look before these go further:**
1. **Trailer size doesn't match across documents.** The cost sheet specs an "8.5×14 enclosed
   cargo trailer"; the insurance specs and order-of-operations both describe a "14×7
   **tandem-axle** utility trailer." Could be the same trailer written two ways
   (length×width vs. width×length) — but "tandem-axle" is new information and changes the
   tow-vehicle rating needed. Worth confirming which spec is real before it goes into an
   insurance application.
2. **Sand grade looks decided.** The cost sheet flagged bulk vs. bagged vs. certified
   silica-free as open; both the insurance specs and the waiver now assume **certified
   silica-free play sand** throughout. If that's the real call, it's the ~$2,500+ tier — worth
   reflecting back into the cost sheet so "base" doesn't understate it.

## Where things live

| What | Where |
|---|---|
| Setup + deploy steps | `README.md` |
| Site source | `site/` |
| Plan & success thresholds | `plans/08_11_26_landing-site-demand-test_plan.md` |
| Facebook ads 30-day test plan | `plans/08_13_26_facebook-ads-30-day-test_plan.md` |
| Market research | `go_no_go_validation_construction_site_party_trailer_08_07_26.md` |
| Startup cost estimate (3 scenarios) | `plans/09_05_26_startup_cost_estimates` (+ `.html` render) |
| Formation sequence, insurance specs, liability waiver | `biz_docs/` — see *Planning & launch prep* above |
| Lead reply templates | `templates/lead-reply-emails.md` |
| Trailer concept renders (AI-generated) | `imagery/`, converted to WebP in `site/assets/` |
| Instagram-sized ad creative (6 renders × 3 aspect ratios = 18) | `imagery/instagram/` (+ its own `README.md`; not yet committed) |
| Competitor reference (Mini Builders Play Co. reels) | `example_images/` |
| Brand mark (hand-drawn vector) | `site/assets/logo-mark.svg` |

## Imagery note

`site/assets/*.webp` are AI-generated concept renders, cropped to remove the generator
watermark. **Both hero images now show synthetic children at a party that never happened** —
a stronger claim than an empty trailer, and James's explicit call rather than a default.
Worth knowing if the copy or the claims are ever scrutinised. Swapping in photographs of a
real setup is the highest-leverage pre-ad improvement. See `README.md` for the placement table.

`imagery/instagram/` holds 18 crops of the same six renders (1:1, 4:5, 9:16) for social/ad use,
built 08/27/26 — the 9:16 versions are composed frames, not crops. Its `README.md` carries the
same synthetic-children caveat, which bites harder in a feed (reads as real customer photos)
than on a concept-art hero. `example_images/` is unrelated: five phone screenshots of Mini
Builders Play Co.'s viral reels, kept as competitor reference (they're the proof-of-concept
named in the go/no-go doc).
