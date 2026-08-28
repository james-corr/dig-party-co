---
Date last edited: 08_27_26
Date created: 08_27_26
---

# Text-only Instagram posts

Ten typographic posts, 1080×1350 (4:5). No photography — these are the posts that carry the
offer in words, so they can run before there are real photos of a real trailer.

- **5 teases** (`tease_*`) — the concept, one line each. Run these first.
- **5 details** (`detail_*`) — what's included, pricing, the extras, the trailer, the day.

Captions for all ten: `08_27_26_text-post-captions.md`.

## Regenerating

Copy lives in the `POSTS` list at the bottom of `../make_text_posts.py`. Edit there and re-run:

```bash
python3 ../make_text_posts.py        # needs Pillow
```

Everything is derived — type sizes auto-fit to the box and content is vertically centred — so
changing a line of copy won't break a layout. Three layouts are available per post via `kind`:
`statement` (big centred line, for teases), `listing` (bulleted rows), `pricing` (name/price rows).

## Brand

Colours are read from `site/styles.css` (`--ink`, `--yellow`, `--orange`, `--cream`), so these
stay in step with the site. Type is Arial Black standing in for **Archivo Black**, the site's
display face — Archivo Black isn't installed locally, and Arial Black is the fallback the site's
own font stack already names. If you ever install Archivo Black, point `FONT` at it and re-run.

The hazard-stripe bands top and bottom are the same motif used on the story assets in `../`, so
the photo posts and the text posts read as one set in the grid.

## Claims

Every factual statement on these posts already appears on `site/index.html` — pricing, inclusions,
the 25-mile radius, ages 2–8, 12 kids in the pit, the no-host policy. Nothing here implies a track
record: no testimonials, review counts, party totals or years in business, per `CONTEXT.md`.

Unlike the photo posts in `../`, these make no visual claim about a party that has happened —
which makes them the safer set to lead a launch with.
