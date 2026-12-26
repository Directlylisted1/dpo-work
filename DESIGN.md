# DPO.WORK — Design System: "The Annual Report"

The site reads as the annual report of the listing desk: white paper, a hard
editorial grid, enormous audited figures, one cobalt accent, full-color
editorial photography. Bright, bold, contemporary; a top-tier fintech brand
book, not a website template. It deliberately refuses both the dark
navy+gold+glass of the old WordPress theme and the antique engraved-tombstone
look of the first redesign.

## Tokens (site/style.css `:root`)

| Token | Value | Use |
|---|---|---|
| `--bg` | `#ffffff` | page |
| `--bg-alt` | `#f5f5f1` | warm-gray bands, asides |
| `--ink` | `#0b0b0c` | text, black spreads, footer |
| `--soft` | `#5a5a60` | secondary text on white (6.4:1) |
| `--hairline` | `#e3e3dd` | rules, card borders |
| `--accent` | `#1526db` | cobalt: links, lead card, left borders |
| `--accent-bright` | `#2642ff` | cobalt on dark, dots, underlines |
| `--white-on-ink` / `--soft-on-ink` | `#f4f4f1` / `#9a9aa2` | text on black |
| `--wrap` | `1440px` | wide but adaptable; gutters `clamp(20px, 3.5vw, 56px)` |

No gradients, no glassmorphism, no gold, no second accent, sharp corners
everywhere except pill buttons.

## Type

- **Libre Franklin** (variable 100–900, self-hosted) does everything.
  Display: 800/900, tight tracking (−0.025em), `h1 clamp(2.7rem, 6vw, 5rem)`.
  Labels: 600/700 uppercase, wide tracking.
- **Libre Caslon Text italic** only for pull quotes and small editorial notes.
- Figures are 800, tabular-nums, oversized (`.stat-num`, `.limit-amt`, step
  numerals `01–05` in cobalt).

## Structure

- Black utility bar (`.herring`) → sticky white masthead with blur + hairline.
- Hero = report cover: poster headline left (one word in cobalt), full-color
  NYSE bell photo right with a clip-path wipe; three giant counting figures
  below over a 2px ink rule.
- Spreads alternate white / `--bg-alt`; one full-black spread (`.band-ink`,
  offering cards `#141417`) and the black footer with a 4px cobalt top rule.
- Limit cards: white, 3px ink top border; the lead card is solid cobalt.
- SEC letters: cobalt left border, black pill PDF buttons.
- Buttons: pills (999px), ink fill → cobalt on hover, lift + shadow.

## Motion

Hero lines rise staggered, photo wipes open (`clip-path` inset), stats count
up via `site.js` countUp; scroll reveals with IntersectionObserver; tape strip
scrolls infinitely. All guarded by `prefers-reduced-motion`.

## Content rules (compliance, do not regress)

- Listings first. The standing term is **"issuer-driven offering(s)"** (user,
  2026-12-27): use it wherever offering or fundraising language appears; the
  desk works on the **administrative side** only. Never "we raise", "market
  the raise", or desk-led fundraising language. Exception: historical
  broker-dealer copy (Prudential 1994-98, Adamson Brothers BD 1998-2007) keeps
  its accurate past-tense "public offerings / raising capital" wording — those
  were not issuer-driven, per the user.
- Never present-tense "practices U.S. securities law"; U.S. legal matters are
  in co-counsel with U.S.-admitted securities attorneys.
- `/record/` and `/record/longfin-statement/` are verbatim; canonicals point
  to andyaltahawi.com; `/sec-comments/` canonical to andyaltahawilaw.com.
- Bio baseline: Prudential 1994–1998; Adamson Brothers 1998–2007 (CRD #46684);
  law degree 1986, bar 1988; Ph.D. University of Szeged.
- google22e8f855b2546f59.html must stay at site root.

## Build

`python tools/build.py` renders `tools/pages/*.html` through the shell in
`tools/build.py` into `site/` (committed, published as a Render static site,
publish dir `site/`). Bump `VERSION` in build.py when CSS/JS change
(currently 3). Brand rasters (`dpo-work-logo.png` 1200×630, favicon-32,
apple-touch-icon) are Franklin-900 "DPO.WORK" lockups, black on white with a
cobalt dot, drawn via canvas; `favicon.svg` is a black tile with a white D and
cobalt dot.
