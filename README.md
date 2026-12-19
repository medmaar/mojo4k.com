# Mojo4K

Static marketing site for Mojo4K, a premium 4K IPTV service for Canada. Plain HTML, CSS and JS with no build step needed to serve it. The visual system is inspired by Conwest (light surfaces, near-black and red accents, pill buttons, floating glass nav) and is set in Trebuchet MS.

- `index.html` — homepage
- `<slug>/index.html` — SEO guide pages (clean URLs like `/iptv-canada/`), generated
- `styles.css` — design tokens and styles (inner-page components at the bottom)
- `script.js` — nav, reveals, pricing toggle, form
- `sitemap.xml`, `robots.txt`, `_redirects` (Cloudflare Pages / Netlify format), `404.html`
- `tools/seo/` — page generator and content (not deployed); `content_audit.py` holds the Dec 2026 audit pass (rewritten ledes, depth sections, outbound sources)
- `.github/workflows/pages.yml` — deploys to GitHub Pages on every push to `main`

## Editing guide pages

Content lives in `tools/seo/content_*.py` (one dict per page: title, meta, H1, body, FAQs, related links). `content_new_*.py` and `content_fr.py` hold the Dec 2026 gap-fill pages; `content_boost.py` adds extra sections, FAQs, keyword targets and hreflang pairs to existing pages.
Then regenerate pages and the sitemap:

```
python3 tools/seo/build.py
```

The build fails on any broken internal link (`[[slug|anchor]]`) and warns about title/description lengths and orphan pages.

Run locally: `python3 -m http.server` and open http://localhost:8000.
