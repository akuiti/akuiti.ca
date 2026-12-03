# Akuiti.ca — bilingual consulting site

Modern rebuild of akuiti.ca: fully bilingual (English / Français), service pages,
proof points, FAQ, contact paths, and AI-crawler-friendly structure.

## Structure

```
akuiti-site/
├── build.py            # site generator — all page content lives here
├── make_favicon.py     # generates the multi-size favicon.ico from the inline logo mark
├── favicon.ico         # browser icon, 16px through 256px
├── make_og.py          # social share images (assets/og-en.png, og-fr.png)
├── index.html          # ── generated output (deploy root = this directory)
├── services/…          # EN service pages
├── fr/…                # FR pages (mirror structure)
├── assets/css|js|img   # styles, behaviour, logo, share images
├── sitemap.xml         # with hreflang alternates
├── robots.txt          # AI crawlers explicitly allowed
├── llms.txt            # AI-crawler site summary
└── llms-full.txt       # full plain-text site content for LLMs
```

## Editing content

1. Open `build.py` — copy lives in clear data blocks near the top:
   `SERVICES` (the four practice pages), `FAQ`, `ABOUT`, `PAGES` (home/meta),
   and the `render_home` strings (homepage copy).
2. Run `python3 build.py` to regenerate all HTML.
3. To regenerate share images after changing taglines: `python3 make_og.py`.
4. After changing `LOGO_MARK` in `build.py`, run `python3 make_favicon.py`
   and then `python3 build.py` to refresh the favicon and its cache-busting URL.

You can also hand-edit any generated `index.html` directly — but then don't
re-run `build.py` (it would overwrite hand edits). Pick one workflow.

## Before publishing

- [ ] The general contact address is `info@akuiti.ca` (confirmed);
      recruitment uses `jobs@akuiti.ca`.
- [ ] `build.py` sets `DOMAIN = "https://akuiti.ca"` — canonical/OG/sitemap
      URLs use it. Change there if the domain differs.
- [ ] Upload the whole directory (minus build.py/make_og.py if you like) to
      any static host; directory indexes resolve to `index.html`.

## Design system

- Type: Boska (display serif) · General Sans (body) · JetBrains Mono (labels)
- Palette: warm paper / navy ink / copper accent; automatic light+dark mode
- All spacing/type sizes use the token scales in `assets/css/base.css`

## Notes

- The contact form composes an email in the visitor's mail client (mailto) —
  no backend, nothing stored. Swap in Formspree/Netlify Forms later if wanted.
- Per-page metadata: canonical, hreflang (en/fr/x-default), Open Graph,
  Twitter cards, JSON-LD (ProfessionalService, Service, FAQPage, BreadcrumbList).
