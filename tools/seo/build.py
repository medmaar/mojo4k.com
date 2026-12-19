#!/usr/bin/env python3
"""Static SEO page generator for mojo4k.com.

Run from the repo root:  python3 tools/seo/build.py
Writes /<slug>/index.html for every page in the content modules, plus sitemap.xml.
Body shortcuts:  [[slug|anchor]] -> internal link (build fails on unknown slugs)
                 [[/#pricing|anchor]] -> raw internal path
                 {{plans}} -> compact pricing cards,  {{cta}} -> inline trial call-out
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_core import PAGES as P1
from content_devices import PAGES as P2
from content_apps import PAGES as P3
from content_info import PAGES as P4
from content_new import PAGES as P5
from content_fr import PAGES as P6
from content_boost import BOOST
from content_audit import AUDIT, SOURCES, SOURCES_DEFAULT

SITE = "https://mojo4k.com"
UPDATED = "2026-12-19"
UPDATED_HUMAN = "December 19, 2026"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PAGES = P1 + P2 + P3 + P4 + P5 + P6
BY = {p["slug"]: p for p in PAGES}
assert len(BY) == len(PAGES), "duplicate slug"
# merge enrichment for existing pages (extra sections, FAQs, keywords, hreflang pairs, schema hints)
for _slug, _b in BOOST.items():
    if _slug not in BY: raise SystemExit(f"boost for unknown page: {_slug}")
    _p = BY[_slug]
    for _k in ("title", "desc", "h1", "lede", "answer", "alt", "app", "offers", "about"):
        if _k in _b: _p[_k] = _b[_k]
    if "body_add" in _b: _p["body"] = _p["body"].rstrip() + "\n" + _b["body_add"]
    if "faqs_add" in _b: _p["faqs"] = list(_p["faqs"]) + _b["faqs_add"]
    if "related_add" in _b: _p["related"] = list(_p["related"]) + [r for r in _b["related_add"] if r not in _p["related"]]
    if "children_add" in _b: _p["children"] = list(_p.get("children", [])) + _b["children_add"]
    if "kw" in _b: _p["kw"] = list(_p.get("kw", [])) + _b["kw"]
# Dec 2026 audit pass: rewritten ledes/metas, depth sections, outbound sources, primary keyword first
for _slug, _a in AUDIT.items():
    if _slug not in BY: raise SystemExit(f"audit for unknown page: {_slug}")
    _p = BY[_slug]
    for _k in ("title", "desc", "h1", "lede", "answer", "card", "sources", "schema"):
        if _k in _a: _p[_k] = _a[_k]
    if "body_add" in _a: _p["body"] = _p["body"].rstrip() + "\n" + _a["body_add"]
    if "faqs_add" in _a: _p["faqs"] = list(_p["faqs"]) + _a["faqs_add"]
    if "related_add" in _a: _p["related"] = list(_p["related"]) + [r for r in _a["related_add"] if r not in _p["related"]]
    if "pk" in _a: _p["kw"] = [_a["pk"]] + [k for k in _p.get("kw", []) if k != _a["pk"]]
# drop repeated FAQ questions (base + boost) so the FAQPage has unique questions
for _p in PAGES:
    _seen = set(); _p["faqs"] = [qa for qa in _p["faqs"] if not (qa[0].lower() in _seen or _seen.add(qa[0].lower()))]
# clusters that sell the service: WebPage + Service schema instead of Article
COMMERCIAL = {"Pillar", "Buyer's guide", "Pricing", "Free trial", "Sports", "Quality", "Service", "Edmonton", "Local", "Québec"}

from PIL import Image as _Im
def _size(name):
    try: return _Im.open(os.path.join(ROOT, "images", name)).size
    except Exception: return (900, 506)

def url(slug): return f"{SITE}/{slug}/"
def esc(s): return html.escape(s, quote=True)

STR = {
  "en": dict(home="Home", trial="Start free trial", plans="See plans", updated="Last updated", toc="On this page",
             faq_eyebrow="FAQ", faq_title="Questions, answered", related_eyebrow="Keep reading", related_title="Related guides",
             cta_eyebrow="Get started", cta_title="Try Mojo4K free for 24 hours", cta_text="Test every channel, the TV guide and 4K picture quality on your own device before you pay. No card, no contract.",
             cta_btn="Get my free trial", cta_btn2="Compare plans", quick="Quick answer", by="By the Mojo4K team"),
  "fr": dict(home="Accueil", trial="Essai gratuit", plans="Voir les forfaits", updated="Mis à jour le", toc="Sur cette page",
             faq_eyebrow="FAQ", faq_title="Vos questions, nos réponses", related_eyebrow="À lire aussi", related_title="Guides connexes",
             cta_eyebrow="Pour commencer", cta_title="Essayez Mojo4K gratuitement pendant 24 heures", cta_text="Testez les chaînes, le guide télé et la qualité 4K sur votre propre appareil avant de payer. Sans carte, sans contrat.",
             cta_btn="Obtenir mon essai gratuit", cta_btn2="Comparer les forfaits", quick="Réponse rapide", by="Par l’équipe Mojo4K"),
}

LINK_RE = re.compile(r"\[\[([^|\]]+)\|([^\]]+)\]\]")
def links(text, src):
    def rep(m):
        target, anchor = m.group(1).strip(), m.group(2)
        if target.startswith("/") or target.startswith("http"):
            href = target
        else:
            if target not in BY: raise SystemExit(f"[{src}] unknown link target: {target}")
            href = f"/{target}/"
        return f'<a href="{href}">{anchor}</a>'
    return LINK_RE.sub(rep, text)

def slugify(t):
    t = re.sub(r"<[^>]+>", "", t).lower()
    t = re.sub(r"[^a-z0-9]+", "-", t.encode("ascii", "ignore").decode()).strip("-")
    return t[:60]

def plans_html(lang):
    per = {"en": ["/ month", "/ 3 months", "/ 6 months", "/ year"], "fr": ["/ mois", "/ 3 mois", "/ 6 mois", "/ an"]}[lang]
    names = {"en": ["1 Month", "3 Months", "6 Months", "1 Year"], "fr": ["1 mois", "3 mois", "6 mois", "1 an"]}[lang]
    note = {"en": "Prices in USD for 1 device. Up to 5 devices available. One-time payment, no contract.",
            "fr": "Prix en USD pour 1 appareil. Jusqu’à 5 appareils. Paiement unique, sans contrat."}[lang]
    cards = []
    for i, (n, pr, pe) in enumerate(zip(names, [9, 29, 39, 49], per)):
        best = " mini-plan--best" if i == 3 else ""
        extra = " · + IBO Player Pro" if i == 3 else ""
        cards.append(f'<a class="mini-plan{best}" href="/#pricing"><b>{n}</b><strong>${pr}</strong><span>{pe}{extra}</span></a>')
    return f'<div class="mini-plans">{"".join(cards)}</div><p class="meta" style="max-width:none;font-size:.88rem">{note}</p>'

def cta_inline(lang):
    if lang == "fr":
        return '<p class="note note--accent"><b>Testez avant de payer</b>Mojo4K offre un essai gratuit de 24 heures sur votre propre appareil. <a href="/free-trial/">Demandez votre essai</a> ou <a href="/#pricing">comparez les forfaits</a>.</p>'
    return '<p class="note note--accent"><b>Test it before you pay</b>Mojo4K includes a free 24-hour trial on your own device. <a href="/free-trial/">Request your trial</a> or <a href="/#pricing">compare plans</a>.</p>'

def sources_html(p):
    lang = p.get("lang", "en")
    src = p.get("sources") or SOURCES.get(p.get("cluster"), SOURCES_DEFAULT)
    if lang == "fr" and "sources" not in p: src = SOURCES["fr"]
    head = "Sources et lectures complémentaires" if lang == "fr" else "Sources and further reading"
    intro = ("Références officielles et indépendantes utilisées pour ce guide :" if lang == "fr"
             else "Official and independent references we used or recommend for this guide:")
    items = "".join(f'<li><a href="{h}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, h in src)
    return f'\n<h2 id="sources">{head}</h2>\n<p>{intro}</p>\n<ul class="sources">{items}</ul>\n'

def render_body(p):
    raw = p["body"]
    # every guide gets a mid-article call to action if the author didn't place one
    if "{{cta}}" not in raw:
        h2s = [m.start() for m in re.finditer(r"<h2[\s>]", raw)]
        if len(h2s) >= 3: raw = raw[:h2s[2]] + "{{cta}}\n" + raw[h2s[2]:]
        else: raw = raw.rstrip() + "\n{{cta}}\n"
    raw = raw.rstrip() + "\n" + sources_html(p)
    b = raw.replace("{{plans}}", plans_html(p.get("lang", "en"))).replace("{{cta}}", cta_inline(p.get("lang", "en")))
    b = links(b, p["slug"])
    toc = []
    def h2(m):
        attrs, inner = m.group(1), m.group(2)
        hid = re.search(r'id="([^"]+)"', attrs)
        hid = hid.group(1) if hid else slugify(inner)
        toc.append((hid, re.sub(r"<[^>]+>", "", inner)))
        return f'<h2 id="{hid}">{inner}</h2>'
    b = re.sub(r"<h2([^>]*)>(.*?)</h2>", h2, b, flags=re.S)
    return b, toc

NAV = [("Devices", "/iptv-devices/"), ("Apps", "/iptv-apps/"), ("Canada", "/iptv-canada/"), ("Pricing", "/iptv-subscription/"), ("FAQ", "/iptv-faq/")]
FOOT = [
  ("Service", ["iptv-canada", "best-iptv-canada", "iptv-providers", "iptv-subscription", "iptv-cost", "iptv-free-trial", "premium-iptv", "iptv-sports", "iptv-vod", "4k-iptv", "iptv-near-me", "iptv-quebec", "iptv-edmonton"]),
  ("Devices", ["iptv-devices", "iptv-firestick", "iptv-box", "formuler-box", "mag-box-iptv", "iptv-box-brands", "iptv-samsung-tv", "iptv-lg-tv", "iptv-hisense-tv", "iptv-apple-tv", "iptv-chromecast", "iptv-roku", "iptv-pc-mac", "iptv-android-tv"]),
  ("Apps", ["iptv-apps", "tivimate", "iptv-smarters-pro", "smarters-player-lite", "implayer", "iplaytv-iptvx", "smart-tv-iptv-players", "android-iptv-players", "mytvonline", "smart-iptv", "vlc-iptv", "kodi-iptv", "plex-iptv"]),
  ("Guides", ["what-is-iptv", "is-iptv-legal-canada", "iptv-m3u-playlist", "xtream-codes-iptv", "iptv-buffering-fix", "iptv-checker", "iptv-server", "iptv-reviews", "iptv-alternatives", "iptv-reddit", "iptv-faq"]),
  ("Fran\u00e7ais", ["fr/iptv-quebec", "fr/meilleur-iptv", "fr/abonnement-iptv", "fr/lecteur-iptv", "fr/liste-m3u-iptv", "fr/iptv-ne-fonctionne-plus", "fr/iptv-legal"]),
]

def nav_html(p):
    s = STR[p.get("lang", "en")]
    items = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == "/"+p["slug"]+"/" else ""}>{t}</a>' for t, h in NAV)
    mob = "".join(f'<a href="{h}">{t}</a>' for t, h in NAV) + '<a href="/#contact">Contact</a>'
    return f'''  <a class="skip" href="#main">Skip to content</a>

  <header class="nav nav--solid is-scrolled" id="nav">
    <div class="nav__inner">
      <a class="brand" href="/" aria-label="Mojo4K home">
        <img class="brand__logo brand__logo--light" src="/images/logo-light.png" alt="Mojo4K" width="122" height="40" />
        <img class="brand__logo brand__logo--dark" src="/images/logo-dark.png" alt="" width="122" height="40" aria-hidden="true" />
      </a>
      <nav class="nav__links" aria-label="Primary">{items}</nav>
      <a class="button-link button-link--primary nav__cta" href="/free-trial/">{s["trial"]}</a>
      <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="overlay">
        <span></span><span></span>
      </button>
    </div>
  </header>

  <div class="overlay" id="overlay" hidden>
    <nav aria-label="Mobile">{mob}</nav>
  </div>
'''

def footer_html():
    cols = []
    for title, slugs in FOOT:
        a = "".join(f'<a href="/{x}/">{esc(BY[x]["nav"])}</a>' for x in slugs)
        cols.append(f"<div><h3>{title}</h3>{a}</div>")
    return f'''  <footer class="footer">
    <div class="wrap footer__inner">
      <div class="footer__brand">
        <a class="brand brand--light" href="/" aria-label="Mojo4K home">
          <img class="brand__logo brand__logo--footer" src="/images/logo-light.png" alt="Mojo4K" width="182" height="60" loading="lazy" />
        </a>
        <p>Premium IPTV streaming in 4K for Canada. Every channel, every screen.</p>
      </div>
      <div class="footer__cols footer__cols--wide">{"".join(cols)}</div>
      <p class="footer__word" aria-hidden="true">Mojo4K</p>
      <div class="footer__base">
        <span>© <span id="year">2026</span> Mojo4K. All rights reserved.</span>
        <a href="#main">Back to top ↑</a>
      </div>
    </div>
  </footer>
'''

def crumbs(p):
    s = STR[p.get("lang", "en")]
    chain = [(s["home"], "/")]
    par = p.get("parent")
    if par: chain.append((BY[par]["nav"], f"/{par}/"))
    chain.append((p["nav"], f"/{p['slug']}/"))
    return chain

ORG = {"@type": "Organization", "@id": SITE + "/#organization", "name": "Mojo4K", "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/images/logo-dark.png", "width": 486, "height": 160},
       "description": "Premium 4K IPTV streaming service for Canada.", "areaServed": {"@type": "Country", "name": "Canada"},
       "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "availableLanguage": ["English", "French"],
                        "hoursAvailable": "Mo-Su 00:00-23:59"}}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Mojo4K",
           "inLanguage": ["en-CA", "fr-CA"], "publisher": {"@id": SITE + "/#organization"}}
PRICES = [("1 Month", 9, "P1M"), ("3 Months", 29, "P3M"), ("6 Months", 39, "P6M"), ("1 Year", 49, "P1Y")]

def howto_steps(body):
    m = re.search(r'<ol class="howto">(.*?)</ol>', body, flags=re.S)
    if not m: return []
    return [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", li)).strip() for li in re.findall(r"<li>(.*?)</li>", m.group(1), flags=re.S)]

def jsonld(p, toc, body):
    chain = crumbs(p)
    u = url(p["slug"])
    lang = "fr-CA" if p.get("lang") == "fr" else "en-CA"
    bc = {"@type": "BreadcrumbList", "@id": u + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (n, h) in enumerate(chain)]}
    page_type = p.get("schema") or ("WebPage" if p.get("cluster") in COMMERCIAL else "Article")
    text = re.sub(r"<[^>]+>", " ", body)
    main = {"@type": page_type, "@id": u + "#page", "url": u, "name": p["title"],
            "headline": p["h1"], "description": p["desc"], "inLanguage": lang,
            "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#organization"},
            "author": {"@id": SITE + "/#organization"},
            "image": {"@type": "ImageObject", "url": f"{SITE}/images/og/{p.get('img', 'hockey-canada')}.jpg", "width": 1200, "height": 630},
            "datePublished": p.get("published", UPDATED), "dateModified": UPDATED, "breadcrumb": {"@id": u + "#breadcrumb"},
            "mainEntityOfPage": u, "wordCount": len(text.split()),
            "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".answer p"]}}
    if p.get("kw"): main["keywords"] = ", ".join(dict.fromkeys(p["kw"]))
    if p.get("about"): main["about"] = [{"@type": "Thing", "name": a} for a in p["about"]]
    if toc: main["hasPart"] = [{"@type": "WebPageElement", "name": t, "url": f"{u}#{i}"} for i, t in toc[:12]]
    if page_type in ("CollectionPage", "WebPage"):
        for k in ("author", "wordCount"): main.pop(k, None)
    if page_type == "WebPage":
        main["primaryImageOfPage"] = main.pop("image")
    if page_type == "CollectionPage":
        for k in ("headline", "speakable"): main.pop(k, None)
        main["mainEntity"] = {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": url(c), "name": BY[c]["nav"]} for i, c in enumerate(p.get("children", []))]}
    graph = [main, bc, ORG, WEBSITE]
    faq = {"@type": "FAQPage", "@id": u + "#faq", "inLanguage": lang, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", links(a, p["slug"]))}}
        for q, a in p["faqs"]]}
    graph.append(faq)
    steps = howto_steps(body)
    if len(steps) >= 3:
        graph.append({"@type": "HowTo", "@id": u + "#howto", "name": p["h1"], "inLanguage": lang,
                      "step": [{"@type": "HowToStep", "position": i + 1, "text": t} for i, t in enumerate(steps)]})
    app = p.get("app")
    if app:
        sa = {"@type": "SoftwareApplication", "@id": u + "#app", "name": app["name"], "applicationCategory": "MultimediaApplication",
              "operatingSystem": app["os"]}
        # only emit app markup when we can state a true free offer (Google requires offers/rating on SoftwareApplication)
        if app.get("free"):
            sa["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
            graph.append(sa)
            main["about"] = main.get("about", []) + [{"@id": u + "#app"}]
    if p.get("cluster") in COMMERCIAL or p.get("offers"):
        graph.append({"@type": "Service", "@id": u + "#service", "name": "Mojo4K IPTV" if lang == "en-CA" else "IPTV Mojo4K",
                      "serviceType": "IPTV streaming subscription", "provider": {"@id": SITE + "/#organization"},
                      "areaServed": {"@type": "Country", "name": "Canada"}, "availableLanguage": ["en", "fr"],
                      "availableChannel": {"@type": "ServiceChannel", "serviceUrl": SITE + "/#contact", "name": "24/7 WhatsApp and email support"},
                      "description": "Live TV, sports, catch-up and on-demand movies and series streamed in up to 4K over any internet connection, with a free 24-hour trial and no contract.",
                      "url": u})
        main["about"] = main.get("about", []) + [{"@id": u + "#service"}]
    if p.get("offers") or "{{plans}}" in p["body"]:
        graph.append({"@type": "Product", "@id": u + "#product", "name": "Mojo4K IPTV subscription", "brand": {"@id": SITE + "/#organization"},
                      "description": "4K IPTV subscription with live channels, sports, catch-up and VOD. Plans for 1 to 5 devices; prices shown are for 1 device.",
                      "image": f"{SITE}/images/og/{p.get('img', 'hockey-canada')}.jpg",
                      "offers": {"@type": "AggregateOffer", "priceCurrency": "USD", "lowPrice": "9", "highPrice": "49", "offerCount": 4,
                                 "availability": "https://schema.org/InStock", "url": SITE + "/#pricing",
                                 "offers": [{"@type": "Offer", "name": n, "price": str(pr), "priceCurrency": "USD",
                                             "availability": "https://schema.org/InStock", "url": SITE + "/#pricing"} for n, pr, _ in PRICES]}})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

def related_html(p):
    s = STR[p.get("lang", "en")]
    cards = []
    for r in p["related"]:
        if r not in BY: raise SystemExit(f"[{p['slug']}] unknown related: {r}")
        q = BY[r]
        cards.append(f'<a class="card related__card" href="/{r}/"><small>{esc(q.get("cluster", "Guide"))}</small>'
                     f'<span class="title-lg">{esc(q["nav"])}</span><p>{esc(q["card"])}</p></a>')
    return f'''    <section class="section band">
      <div class="wrap">
        <div class="section__head">
          <p class="eyebrow">{s["related_eyebrow"]}</p>
          <h2 class="headline">{s["related_title"]}</h2>
        </div>
        <div class="related">{"".join(cards)}</div>
      </div>
    </section>
'''

def faq_html(p):
    s = STR[p.get("lang", "en")]
    items = "".join(f'<details class="faq__item"><summary>{esc(q)}</summary><p>{links(a, p["slug"])}</p></details>' for q, a in p["faqs"])
    return f'''    <section class="section" id="faq">
      <div class="wrap faq">
        <div class="section__head">
          <p class="eyebrow">{s["faq_eyebrow"]}</p>
          <h2 class="headline">{s["faq_title"]}</h2>
          <p class="meta">{"Plus de réponses dans la" if p.get("lang") == "fr" else "More answers in the"} <a class="link" href="/iptv-faq/">IPTV FAQ</a>.</p>
        </div>
        <div class="faq__list">{items}</div>
      </div>
    </section>
'''

def cta_html(p):
    lang = p.get("lang", "en")
    s = STR[lang]
    img = p.get("cta_img", "nhl-composite")
    return f'''    <section class="section cta" id="contact">
      <div class="wrap">
        <div class="cta__panel">
          <img class="cta__bg" src="/images/{img}-sm.jpg" alt="" loading="lazy" decoding="async" width="{_size(img + "-sm.jpg")[0]}" height="{_size(img + "-sm.jpg")[1]}" />
          <div class="cta__copy">
            <p class="eyebrow eyebrow--light">{s["cta_eyebrow"]}</p>
            <h2 class="headline headline--light">{s["cta_title"]}</h2>
            <p>{s["cta_text"]}</p>
            <p class="cta__trust">{"Soutien 24/7 · Activation en 5 à 15 min · Sans contrat" if lang == "fr" else "24/7 support · Activation in 5 to 15 min · No contract"}</p>
          </div>
          <div class="cta-simple">
            <div class="hero__actions">
              <a class="button-link button-link--accent" href="/free-trial/">{s["cta_btn"]}</a>
              <a class="button-link button-link--ghost" href="/#pricing">{s["cta_btn2"]}</a>
            </div>
          </div>
        </div>
      </div>
    </section>
'''

TRUST = {
  "en": ["Free 24-hour trial, no card needed", "No contract, cancel anytime", "Login by email in 5 to 15 minutes",
         "24/7 support by WhatsApp and email, in English and French", "One-time USD payment, PayPal accepted"],
  "fr": ["Essai gratuit de 24 h, sans carte", "Sans contrat, annulable en tout temps", "Identifiants par courriel en 5 à 15 minutes",
         "Soutien 24/7 par WhatsApp et courriel, en français et en anglais", "Paiement unique en USD, PayPal accepté"],
}
def trust_html(lang):
    label = "Pourquoi Mojo4K" if lang == "fr" else "Why viewers trust Mojo4K"
    return f'<ul class="trust" aria-label="{label}">' + "".join(f"<li>{esc(t)}</li>" for t in TRUST[lang]) + "</ul>"

def page_html(p):
    lang = p.get("lang", "en")
    s = STR[lang]
    body, toc = render_body(p)
    img = p.get("img", "hockey-canada")
    canon = url(p["slug"])
    alt = p.get("alt")
    hreflang = ""
    if alt:
        me, other = ("fr-CA", "en-CA") if lang == "fr" else ("en-CA", "fr-CA")
        hreflang = (f'  <link rel="alternate" hreflang="{me}" href="{canon}" />\n'
                    f'  <link rel="alternate" hreflang="{other}" href="{url(alt)}" />\n'
                    f'  <link rel="alternate" hreflang="x-default" href="{url(p["slug"] if lang == "en" else alt)}" />\n')
    chain = crumbs(p)
    crumb_li = "".join(f'<li><a href="{h}">{esc(n)}</a></li>' if i < len(chain) - 1 else f'<li aria-current="page">{esc(n)}</li>'
                       for i, (n, h) in enumerate(chain))
    toc_html = ""
    if len(toc) >= 3:
        toc_html = '<nav class="toc" aria-label="Table of contents"><p>' + s["toc"] + '</p><ol>' + "".join(
            f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc) + '</ol></nav>'
    lang_switch = ""
    if alt:
        lang_switch = f'<p class="lang-switch"><a href="/{alt}/" hreflang="{"en-CA" if lang == "fr" else "fr-CA"}">{"Read in English" if lang == "fr" else "Lire en français"}</a></p>'
    return f'''<!doctype html>
<html lang="{"fr-CA" if lang == "fr" else "en-CA"}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(p["title"])}</title>
  <meta name="description" content="{esc(p["desc"])}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
  <link rel="canonical" href="{canon}" />
{hreflang}  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="Mojo4K" />
  <meta property="og:locale" content="{"fr_CA" if lang == "fr" else "en_CA"}" />
{('  <meta property="og:locale:alternate" content="' + ("en_CA" if lang == "fr" else "fr_CA") + '" />' + chr(10)) if alt else ""}  <meta property="og:title" content="{esc(p["title"])}" />
  <meta property="og:description" content="{esc(p["desc"])}" />
  <meta property="og:url" content="{canon}" />
  <meta property="og:image" content="{SITE}/images/og/{img}.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="{esc(p["h1"])}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(p["title"])}" />
  <meta name="twitter:description" content="{esc(p["desc"])}" />
  <meta name="twitter:image" content="{SITE}/images/og/{img}.jpg" />
  <meta name="twitter:image:alt" content="{esc(p["h1"])}" />
  <meta name="theme-color" content="#1D1D1D" />
  <link rel="icon" href="/images/logo-icon.png" type="image/png" />
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="preload" as="image" href="/images/{img}-sm.jpg" imagesrcset="/images/{img}-sm.jpg 900w, /images/{img}.jpg {_size(img + ".jpg")[0]}w" imagesizes="100vw" fetchpriority="high" />
  <link rel="stylesheet" href="/styles.css" />
  <script type="application/ld+json">
{jsonld(p, toc, body)}
  </script>
</head>
<body>
{nav_html(p)}
  <main id="main">
    <section class="page-hero">
      <div class="page-hero__frame">
        <img class="page-hero__bg" src="/images/{img}-sm.jpg" srcset="/images/{img}-sm.jpg 900w, /images/{img}.jpg {_size(img + ".jpg")[0]}w" sizes="100vw" alt="" width="{_size(img + "-sm.jpg")[0]}" height="{_size(img + "-sm.jpg")[1]}" fetchpriority="high" style="object-position:{p.get("pos", "center 35%")}" />
        <ol class="crumbs" aria-label="Breadcrumb">{crumb_li}</ol>
        <p class="eyebrow eyebrow--light">{esc(p["eyebrow"])}</p>
        <h1>{esc(p["h1"])}</h1>
        <p class="page-hero__lede">{links(p["lede"], p["slug"])}</p>
        <div class="page-hero__actions">
          <a class="button-link button-link--light" href="/free-trial/">{s["trial"]}</a>
          <a class="button-link button-link--ghost" href="/#pricing">{s["plans"]}</a>
        </div>
        <p class="page-hero__meta">{s["by"]} · {s["updated"]} <time datetime="{UPDATED}">{UPDATED_HUMAN if lang == "en" else "19 décembre 2026"}</time></p>
        {lang_switch}
      </div>
      <div class="answer"><span class="answer__tag">{s["quick"]}</span><p>{links(p["answer"], p["slug"])}</p></div>
      {trust_html(lang)}
    </section>

    <section class="section">
      <div class="wrap article">
        {toc_html}
        <article class="prose">
{body}
        </article>
      </div>
    </section>

{faq_html(p)}{related_html(p)}{cta_html(p)}  </main>

{footer_html()}
  <script src="/script.js" defer></script>
</body>
</html>
'''

def main():
    for p in PAGES:
        for k in ("slug", "nav", "title", "desc", "h1", "eyebrow", "lede", "answer", "body", "faqs", "related", "card"):
            if k not in p: raise SystemExit(f"{p.get('slug')}: missing {k}")
        if not (30 <= len(p["title"]) <= 60): print(f"warn title length {len(p['title'])}: {p['slug']}")
        if not (120 <= len(p["desc"]) <= 160): print(f"warn desc length {len(p['desc'])}: {p['slug']}")
        if len(p["faqs"]) < 4: print(f"warn few faqs: {p['slug']}")
        out = os.path.join(ROOT, p["slug"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w") as f: f.write(page_html(p))
    # orphan check: every page must be linked from somewhere else (body/related/footer/children)
    linked = set(x for _, sl in FOOT for x in sl)
    for p in PAGES:
        linked.update(p["related"]); linked.update(p.get("children", []))
        linked.update(m.group(1) for m in LINK_RE.finditer(p["body"]))
    for p in PAGES:
        if p["slug"] not in linked: print("warn orphan:", p["slug"])
    # sitemap
    urls = [(SITE + "/", "1.0")] + [(url(p["slug"]), "0.8" if p.get("schema") == "CollectionPage" or p.get("pillar") else "0.7") for p in PAGES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u, pr in urls:
        sm.append(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{UPDATED}</lastmod>\n    <priority>{pr}</priority>")
        slug = u[len(SITE) + 1:].strip("/")
        p = BY.get(slug)
        if p and p.get("alt"):
            for s2, hl in ((p["slug"], "fr-CA" if p.get("lang") == "fr" else "en-CA"), (p["alt"], "en-CA" if p.get("lang") == "fr" else "fr-CA")):
                sm.append(f'    <xhtml:link rel="alternate" hreflang="{hl}" href="{url(s2)}" />')
        sm.append("  </url>")
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f: f.write("\n".join(sm) + "\n")
    # 404 page (noindex) reusing the shell
    nf = dict(slug="404", nav="Page not found", lang="en")
    links404 = "".join(f'<a class="card related__card" href="/{x}/"><small>{esc(BY[x].get("cluster","Guide"))}</small><span class="title-lg">{esc(BY[x]["nav"])}</span><p>{esc(BY[x]["card"])}</p></a>'
                       for x in ["iptv-canada", "iptv-devices", "iptv-apps", "iptv-subscription", "iptv-free-trial", "iptv-faq", "iptv-buffering-fix", "what-is-iptv"])
    page404 = f'''<!doctype html>
<html lang="en-CA">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Page not found | Mojo4K</title>
  <meta name="description" content="This Mojo4K page has moved or no longer exists. Browse our IPTV Canada guides, device setup help, plans and the free 24-hour trial instead." />
  <meta name="robots" content="noindex, follow" />
  <link rel="icon" href="/images/logo-icon.png" type="image/png" />
  <link rel="stylesheet" href="/styles.css" />
</head>
<body>
{nav_html(nf)}
  <main id="main">
    <section class="page-hero"><div class="page-hero__frame">
      <p class="eyebrow eyebrow--light">Error 404</p>
      <h1>This page has left the building</h1>
      <p class="page-hero__lede">The link may be old or mistyped. Try one of our main guides below, or head back to the <a href="/" style="text-decoration:underline">homepage</a>.</p>
      <div class="page-hero__actions"><a class="button-link button-link--light" href="/">Go to homepage</a><a class="button-link button-link--ghost" href="/free-trial/">Start free trial</a></div>
    </div></section>
    <section class="section"><div class="wrap"><div class="section__head"><p class="eyebrow">Popular guides</p><h2 class="headline">Where would you like to go?</h2></div><div class="related">{links404}</div></div></section>
  </main>
{footer_html()}
  <script src="/script.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(ROOT, "404.html"), "w") as f: f.write(page404)
    build_trial_page()
    print(f"built {len(PAGES)} pages + sitemap.xml ({len(urls)} URLs)")

# ---------- Free trial request page (/free-trial/) ----------
TRIAL_ENDPOINT = "https://formsubmit.co/ajax/leveur.banmo@outlook.com"
COUNTRY_CODES = [
  ("Canada", "+1"), ("United States", "+1"), ("France", "+33"), ("Belgium", "+32"), ("Switzerland", "+41"),
  ("United Kingdom", "+44"), ("Ireland", "+353"), ("Germany", "+49"), ("Netherlands", "+31"), ("Spain", "+34"),
  ("Portugal", "+351"), ("Italy", "+39"), ("Morocco", "+212"), ("Algeria", "+213"), ("Tunisia", "+216"),
  ("Egypt", "+20"), ("Lebanon", "+961"), ("Saudi Arabia", "+966"), ("United Arab Emirates", "+971"), ("Qatar", "+974"),
  ("Kuwait", "+965"), ("Turkey", "+90"), ("Senegal", "+221"), ("Ivory Coast", "+225"), ("Cameroon", "+237"),
  ("Haiti", "+509"), ("Mexico", "+52"), ("Brazil", "+55"), ("Colombia", "+57"), ("India", "+91"),
  ("Pakistan", "+92"), ("Philippines", "+63"), ("Vietnam", "+84"), ("China", "+86"), ("Australia", "+61"),
  ("Sweden", "+46"), ("Norway", "+47"), ("Denmark", "+45"), ("Poland", "+48"), ("Greece", "+30"),
]

def build_trial_page():
    nf = dict(slug="free-trial", nav="Free trial", lang="en")
    opts = "".join(f'<option value="{c}"{" selected" if i == 0 else ""}>{esc(n)} ({c})</option>' for i, (n, c) in enumerate(COUNTRY_CODES))
    page = f'''<!doctype html>
<html lang="en-CA">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Get Your Free 24h Trial | Mojo4K</title>
  <meta name="description" content="Request your free 24-hour Mojo4K IPTV trial. Leave your name, email and WhatsApp number and we will send your login details in minutes." />
  <meta name="robots" content="noindex, follow" />
  <link rel="canonical" href="{SITE}/free-trial/" />
  <meta name="theme-color" content="#1D1D1D" />
  <link rel="icon" href="/images/logo-icon.png" type="image/png" />
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="stylesheet" href="/styles.css" />
</head>
<body>
{nav_html(nf)}
  <main id="main">
    <section class="section cta trial">
      <div class="wrap">
        <div class="cta__panel">
          <img class="cta__bg" src="/images/nhl-composite-sm.jpg" alt="" decoding="async" width="{_size("nhl-composite-sm.jpg")[0]}" height="{_size("nhl-composite-sm.jpg")[1]}" />
          <div class="cta__copy">
            <p class="eyebrow eyebrow--light">Free 24h trial</p>
            <h1 class="headline headline--light">Get your free trial</h1>
            <p>Fill in the form and we will send your trial details by WhatsApp or email, usually within 5 to 15 minutes.</p>
            <p class="cta__trust">No card needed · No contract · 24/7 support</p>
          </div>
          <form class="form" id="trialForm" action="{TRIAL_ENDPOINT}" method="POST" novalidate>
            <label class="form__full">
              <span>First name</span>
              <input type="text" name="first_name" autocomplete="given-name" required />
            </label>
            <label class="form__full">
              <span>Email</span>
              <input type="email" name="email" autocomplete="email" required />
            </label>
            <label>
              <span>Country code</span>
              <select name="country_code" autocomplete="tel-country-code">{opts}</select>
            </label>
            <label>
              <span>WhatsApp number</span>
              <input type="tel" name="phone" autocomplete="tel-national" inputmode="tel" placeholder="514 555 0123" required />
            </label>
            <label class="form__full">
              <span>Notes (optional)</span>
              <textarea name="notes" rows="4" placeholder="Your device, favourite channels or any question"></textarea>
            </label>
            <input type="text" name="_honey" class="form__hp" tabindex="-1" autocomplete="off" aria-hidden="true" />
            <button class="button-link button-link--accent form__submit" type="submit">Submit</button>
            <p class="form__status" id="trialStatus" role="status" aria-live="polite"></p>
          </form>
        </div>
      </div>
    </section>
  </main>
{footer_html()}
  <script src="/script.js" defer></script>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, "free-trial"), exist_ok=True)
    with open(os.path.join(ROOT, "free-trial", "index.html"), "w") as f: f.write(page)

if __name__ == "__main__":
    main()
