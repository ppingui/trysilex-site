# trysilex.com

Marketing and content site for **Silex — Stop Gambling** (iOS app, App Store id `6798826038`).

Static HTML, no framework, no build dependencies beyond Python 3. Served by GitHub Pages
directly from the repo root on `main`, exactly like `pixelislands-site`.

## Editing

Page sources live in `src/pages/*.html`. Each one starts with a metadata block:

```html
<!--meta
{
  "slug": "how-to-stop-gambling",
  "type": "article",              // "article" adds byline + Article/Breadcrumb schema
  "published": "2026-08-10",
  "updated": "2026-08-12",        // optional; shows "Updated …" in the byline
  "title": "…",                   // <title> and og:title, ~60 chars
  "description": "…",             // meta description, ~155 chars
  "h1": "…",
  "tldr": "…",                    // optional; renders the Short answer block
  "noindex": true,                // optional
  "layout": "home",               // optional; full-width sections, body places <h1>{{hero_h1}}</h1>
  "faq": [["Question?", "Answer."]]   // renders the FAQ section + FAQPage schema
}
-->
```

`{{cta:campaign_name}}` anywhere in the body renders the App Store call-to-action.
The campaign name becomes the `ct=` attribution token once `PROVIDER_TOKEN` is set.

Silex's own prices live in one place, `PRICES` in `i18n.py` (App Store prices per country,
read from App Store Connect): the weekly subscription and the lifetime purchase, which is what
the iPhone app sells. Pages use `{{price_week}}`, `{{price_lifetime}}` and, in the docs,
`{{price_table}}`; each language shows its own market. Android (Google Play) still sells weekly
or yearly with a 7-day free trial; pages say so in words and print no Android prices. After a price change, edit `PRICES` and
`PRICES_CHECKED` and rebuild.

Translations live in `src/pages/<locale>/`. `sv`, `no` (Norwegian Bokmål), `da` and `fi` cover
every English page except the 404; the older locales cover five pages each. The country pages
(self-exclusion, bank blocks, debt help) are adapted, not translated: their facts, helplines
and phone numbers were verified on the services' own sites on 2026-11-25. Re-verify before
changing them.

Then rebuild:

```bash
python3 build.py
```

That regenerates every `<slug>/index.html`, `index.html`, `404.html`, `sitemap.xml`,
`robots.txt`, `llms.txt` and `CNAME`. Commit the generated files — Pages serves them.

## Assets

```bash
python3 make_assets.py
```

Regenerates `assets/` from the app repo at `../StopGamble`: favicon and touch icon from
the app icon, screenshots from `marketing/screenshots/pipeline/raw/`, milestone orb
renders, and the Open Graph card. Only needs re-running when the app's art changes.

## Config, in `build.py`

| Constant | Purpose |
|---|---|
| `APP_STORE_LIVE` | `False` shows "in App Store review" under every CTA. **Flip to `True` the moment 1.0 is approved.** |
| `PROVIDER_TOKEN` | Apple provider token from App Store Connect → Analytics → Campaigns. Until set, App Store links carry no campaign params. |
| `ANALYTICS_TOKEN` | Cloudflare Web Analytics beacon token. Cookieless by design — do not swap in GA4. The app's privacy claim is that nothing profiles you; GA4 would contradict it and require a consent banner. |
| `HELPLINES` | Kept in sync with `App/Services/RegionResources.swift`. Re-verify every publish. |

## Editorial rules

- Competitor prices and claims are cited to the vendor's own page with the date checked.
  Re-verify before touching those pages; roundups in this niche are full of stale figures.
- Screening is never described as diagnosis.
- Every page carries the helpline block and the not-medical-care disclaimer.
- No fabricated statistics, no invented study citations, no effectiveness claims for the
  app — it applies evidence-based material, it has not itself been trialled.

## Languages

English is the source. Translations live in `src/pages/<locale>/` (`es`, `pt-br`, `de`, `fr`, `ru`,
`zh`) and each names its English original in its meta: `"en": "<english slug>"`. The build groups
pages by that key and writes reciprocal `hreflang` links (plus `x-default` → English) and the
language switcher automatically. Per-locale UI strings and **crisis resources** live in `i18n.py`.

- Localize, don't translate: self-exclusion schemes, banks and helplines are national. Every
  helpline in `i18n.py` was verified against an official source on 2026-10-26 — re-verify before
  each publish, and leave a number out rather than ship one you can't confirm.
- The two tools share `assets/selfcheck.js` and `assets/losscalc.js`; a translated page only
  supplies its strings (`window.SELFCHECK`, `window.LOSSCALC`). Scoring lives in one place.
- The build warns when a translated title passes 62 or a description passes 160 characters
  (CJK characters count double). Fix every warning before pushing.
