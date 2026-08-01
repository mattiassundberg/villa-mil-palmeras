# Villa Mil Palmeras — showcase site

Redesigned rental webpage for [villamilpalmeras.com](https://www.villamilpalmeras.com/) —
a single self-contained HTML page (Swedish/English) with photo gallery, area guide,
2026 price list, and an interactive availability calendar with a weekly price estimator.

**Live site:** https://villa-mil-palmeras.vercel.app
(Vercel project `villa-mil-palmeras` on the mattiassundberg-7338 account; deployed by
uploading `site/index.html` via the Vercel REST API — re-deploy the same way after
`python3 build.py`, or connect this GitHub repo in the Vercel dashboard with output
directory `site` for automatic deploys.)

Repo: https://github.com/mattiassundberg/villa-mil-palmeras
Published artifact (private share link): https://claude.ai/code/artifact/088a55de-fa09-4ae2-bb2b-09f475fcc2a4

## Layout

| Path | Contents |
|------|----------|
| `site/index.html` | The finished page — fully self-contained (fonts + photos inlined), works offline, host anywhere |
| `src/villa-src.html` | Editable source with `%%IMG:...%%` / `%%FONTSCSS%%` placeholders |
| `build.py` | Rebuilds `site/index.html` from `src/` + `assets/` (`python3 build.py`) |
| `assets/photos-optimized/` | Web-sized JPEGs referenced by the build |
| `assets/photos-original/` | Untouched originals scraped from the current Wix site |
| `assets/fonts/embedded-fonts.css` | Marcellus + Jost as base64 `@font-face` (latin subsets) |
| `assets/logo/` | Brand logo (generated with Higgsfield, nano-banana model): `logo-full.png` full lockup, `logo-emblem.png` arch-and-palm emblem, `logo-emblem-192.png` web size (all transparent PNG); `hf_*.png` are the four raw candidates, `logo-options.jpg` the comparison sheet |
| `research/` | Scraped copy from every page of the old site (SV + EN), image URL list, contact sheet, and the villa's public Google Calendar ICS |

## Data sources (all from the live site — nothing invented)

- **Copy**: scraped from all five pages of villamilpalmeras.com (Swedish primary, `/en` English).
- **Prices 2026** (€/week, first / additional): low season (wk 45–14 May, 16 Sep–wk 44) 2000/1800 · mid (15 May–15 Jun, 1–15 Sep) 2200/1850 · high (16 Jun–31 Aug) 2700/2350. Holidays (Christmas, Easter) count as at least mid season.
- **Bookings**: the old site embeds Google Calendar `jtulcsigtpeok55a1fkdnbao8k@group.calendar.google.com`; its public ICS feed (snapshot in `research/villa-calendar.ics`) is baked into the page as the `BOOKED` array in `src/villa-src.html`. Refresh it (or wire live ICS sync) before production use.
- **Contact**: +46 73-600 61 30. No public email exists — the contact form is a visual demo and needs a real form backend for production.

## Editing

1. Edit `src/villa-src.html` (all copy is inline, `.sv` / `.en` spans per language).
2. `python3 build.py`
3. Open `site/index.html` in a browser.
