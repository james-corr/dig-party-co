#!/usr/bin/env python3
"""
Dig Party Co. — text-only Instagram posts (1080x1350, 4:5).

Brand tokens are lifted straight from site/styles.css so these stay in step with
the site. Copy is sourced from site/index.html — every factual claim here already
appears on the site. Nothing about a track record, review count or years in
business, per the rule in CONTEXT.md.

Re-run after editing POSTS below:
    python3 make_text_posts.py
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1350
DATE = "08_27_26"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text_posts")

# --- brand tokens (site/styles.css) ---
INK = (22, 24, 28)          # --ink
INK2 = (35, 38, 45)         # --ink-2
YELLOW = (255, 194, 14)     # --yellow
ORANGE = (255, 106, 19)     # --orange
CREAM = (247, 245, 241)     # --cream
MUTED = (167, 173, 186)     # site's secondary text
FONT = "/System/Library/Fonts/Supplemental/Arial Black.ttf"  # fallback for Archivo Black

MARGIN = 96
BOXW = W - MARGIN * 2


def f(size):
    return ImageFont.truetype(FONT, size)


def hazard(d, x, y, w, h, sw=22):
    """Yellow/black diagonal hazard stripe band — the brand's signature accent."""
    d.rectangle([x, y, x + w, y + h], fill=YELLOW)
    i = -h
    while i < w + h:
        d.polygon([(x + i, y + h), (x + i + sw, y + h),
                   (x + i + sw + h, y), (x + i + h, y)], fill=INK)
        i += sw * 2


def tracked(d, cx, y, text, font, fill, track=6):
    """Centred text with letter-spacing (Pillow has no tracking of its own)."""
    ws = [d.textlength(c, font=font) for c in text]
    total = sum(ws) + track * (len(text) - 1)
    x = cx - total / 2
    for c, w in zip(text, ws):
        d.text((x, y), c, font=font, fill=fill, anchor="lm")
        x += w + track
    return total


def wrap(d, text, font, maxw):
    """Greedy wrap. Returns None if a single word can't fit."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if not cur:
                return None
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(d, text, maxw, maxh, hi, lo, spacing=1.14):
    """Largest size at which `text` wraps inside the box."""
    for s in range(hi, lo - 1, -2):
        fo = f(s)
        ls = wrap(d, text, fo, maxw)
        if ls and len(ls) * s * spacing <= maxh:
            return fo, ls, s * spacing
    fo = f(lo)
    return fo, (wrap(d, text, fo, maxw) or [text]), lo * spacing


def block(d, lines, font, lh, top, fill, cx=W / 2):
    for i, ln in enumerate(lines):
        d.text((cx, top + i * lh + lh / 2), ln, font=font, fill=fill, anchor="mm")
    return top + len(lines) * lh


def base():
    """Shared frame: ink field, hazard bands top and bottom, footer wordmark."""
    c = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(c)
    hazard(d, 0, 0, W, 18)
    hazard(d, 0, H - 18, W, 18)
    tracked(d, W / 2, H - 74, "DIGPARTYCO.COM", f(26), YELLOW, track=5)
    return c, d


def statement(post):
    """Tease layout: kicker, one big line, optional sub. Lots of air."""
    c, d = base()
    tracked(d, W / 2, 168, post["kicker"], f(27), ORANGE, track=7)

    sub = post.get("sub")
    font, lines, lh = fit(d, post["head"], BOXW, 620 if sub else 700, 104, 46)
    sf = sl = slh = None
    if sub:
        sf, sl, slh = fit(d, sub, BOXW - 90, 200, 38, 24)

    # Centre the whole stack between the kicker and the footer rather than
    # pinning it near the top, which left the lower third looking empty.
    TOP, BOT = 236, 1204
    total = len(lines) * lh + 70 + (46 + len(sl) * slh if sub else 0)
    y = TOP + (BOT - TOP - total) / 2

    end = block(d, lines, font, lh, y, CREAM)
    d.line([(W / 2 - 60, end + 34), (W / 2 + 60, end + 34)], fill=YELLOW, width=7)
    if sub:
        block(d, sl, sf, slh, end + 80, MUTED)
    return c


def listing(post):
    """Detail layout: kicker, title, bulleted rows, optional footnote."""
    c, d = base()
    tracked(d, W / 2, 150, post["kicker"], f(27), ORANGE, track=7)

    tf, tl, tlh = fit(d, post["title"], BOXW, 230, 70, 40)
    y = block(d, tl, tf, tlh, 214, CREAM)

    d.line([(MARGIN, y + 46), (W - MARGIN, y + 46)], fill=INK2, width=3)
    y += 96

    note = post.get("note")
    avail = (H - 150 - (170 if note else 0)) - y
    rows = post["rows"]
    size = 40
    while size > 24:
        rf = f(size)
        wrapped = [wrap(d, r, rf, BOXW - 58) or [r] for r in rows]
        need = sum(len(w) * size * 1.24 + 30 for w in wrapped)
        if need <= avail:
            break
        size -= 2
    rf, gap = f(size), size * 1.24

    # Spread any leftover room evenly between rows so short lists don't leave
    # the bottom of the frame empty.
    need = sum(len(w) * gap + 30 for w in wrapped)
    pad = 30 + min(max((avail - need) / len(wrapped), 0), 42)

    for lines in wrapped:
        cy = y + gap / 2
        d.rectangle([MARGIN, cy - 8, MARGIN + 16, cy + 8], fill=YELLOW)
        for j, ln in enumerate(lines):
            d.text((MARGIN + 46, y + j * gap + gap / 2), ln, font=rf, fill=CREAM, anchor="lm")
        y += len(lines) * gap + pad

    if note:
        nf, nl, nlh = fit(d, note, BOXW, 170, 27, 19)
        d.line([(MARGIN, y + 18), (W - MARGIN, y + 18)], fill=INK2, width=3)
        for i, ln in enumerate(nl):
            d.text((MARGIN, y + 58 + i * nlh), ln, font=nf, fill=MUTED, anchor="lm")
    return c


def pricing(post):
    """Price layout: name left, amount right."""
    c, d = base()
    tracked(d, W / 2, 150, post["kicker"], f(27), ORANGE, track=7)
    tf, tl, tlh = fit(d, post["title"], BOXW, 200, 70, 40)
    y = block(d, tl, tf, tlh, 214, CREAM) + 70

    for name, meta, price, flag in post["tiers"]:
        d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK2, width=3)
        d.text((MARGIN, y + 62), name, font=f(40), fill=CREAM, anchor="lm")
        d.text((MARGIN, y + 112), meta, font=f(24), fill=MUTED, anchor="lm")
        d.text((W - MARGIN, y + 80), price, font=f(76), fill=YELLOW, anchor="rm")
        if flag:
            fw = d.textlength(flag, font=f(20)) + 30
            d.rectangle([MARGIN, y + 140, MARGIN + fw, y + 178], fill=ORANGE)
            d.text((MARGIN + 15, y + 159), flag, font=f(20), fill=INK, anchor="lm")
            y += 46
        y += 190

    nf, nl, nlh = fit(d, post["note"], BOXW, 170, 27, 19)
    d.line([(MARGIN, y + 6), (W - MARGIN, y + 6)], fill=INK2, width=3)
    for i, ln in enumerate(nl):
        d.text((MARGIN, y + 48 + i * nlh), ln, font=nf, fill=MUTED, anchor="lm")
    return c


POSTS = [
    # ---------- 5 teases ----------
    dict(slug="tease_1_driveway", kind="statement",
         kicker="NEW IN WILMINGTON",
         head="A real construction site. Delivered to your driveway."),
    dict(slug="tease_2_dirt", kind="statement",
         kicker="DIG PARTY CO.",
         head="All of the dirt. None of the setup.",
         sub="Mobile construction-site parties for Wilmington, New Castle County, and nearby PA & NJ."),
    dict(slug="tease_3_haul", kind="statement",
         kicker="HOW IT WORKS",
         head="We back it in. They dig in. We haul it all away."),
    dict(slug="tease_4_theme", kind="statement",
         kicker="THE WEEK BEFORE A BIRTHDAY",
         head="Most parents build the theme. We tow it in."),
    dict(slug="tease_5_date", kind="statement",
         kicker="NOW TAKING DATE REQUESTS",
         head="Is your date still open?",
         sub="Tell us the date and your ZIP. We come back to you within 24 hours."),

    # ---------- 5 details ----------
    dict(slug="detail_1_included", kind="listing",
         kicker="EVERY RENTAL INCLUDES",
         title="What's in the trailer",
         rows=["A pit of certified silica-free play sand",
               "Ride-on excavators with working buckets",
               "20+ dump trucks, loaders, dozers and cranes",
               "A kid-size tool bench",
               "A full floor-to-ceiling Lego wall",
               "Six child-size and two adult hard hat and vest sets",
               "Road signs, cones and hazard tape"]),
    dict(slug="detail_2_pricing", kind="pricing",
         kicker="SIMPLE PRICING",
         title="Delivery is already in it.",
         tiers=[("The Short Shift", "2 hours · our minimum", "$700", None),
                ("The Full Shift", "3 hours", "$800", "MOST BOOKED"),
                ("All Day", "up to 10 hours", "$900", None)],
         note="Every price includes delivery, setup, teardown and complete cleanup — plus tables, "
              "chairs and a tent. No add-ons at the door."),
    dict(slug="detail_3_extras", kind="listing",
         kicker="ALREADY IN THE PRICE",
         title="Tables, chairs and shade — handled.",
         rows=["Two 6-foot rectangle tables",
               "Ten chairs",
               "A 10×10 tent",
               "Delivery, setup and teardown",
               "Full haul-away — we leave the driveway how we found it"],
         note="$100 flat delivery and cleaning anywhere within 25 miles of Wilmington. It's the same "
              "number wherever you are inside that radius."),
    dict(slug="detail_4_trailer", kind="listing",
         kicker="THE TRAILER",
         title="A job site that fits in a driveway.",
         rows=["Fully enclosed — light rain doesn't stop it",
               "Fits a standard two-car driveway",
               "Runs on our own power — nothing to plug in",
               "Up to 12 kids in the pit at once",
               "Built for ages 2 to 8, machines sized for little hands"]),
    dict(slug="detail_5_day", kind="listing",
         kicker="HOW THE DAY RUNS",
         title="You don't set up. You don't clean up.",
         rows=["We arrive 30 minutes early and build the site",
               "We run a safety walkthrough before we go",
               "The site is yours for the full rental",
               "We come back and haul every grain of sand away"],
         note="We don't stay during the party — plan for the same adult supervision you'd want around "
              "any sandbox and ride-on toys. Two of the hard hat and vest sets are adult-size."),
]

RENDER = dict(statement=statement, listing=listing, pricing=pricing)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for p in POSTS:
        img = RENDER[p["kind"]](p)
        path = os.path.join(OUT, f"{p['slug']}_{DATE}.jpg")
        img.save(path, "JPEG", quality=92, subsampling=0)
        print(os.path.basename(path), img.size)
