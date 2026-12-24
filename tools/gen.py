import json, os, html, sys, datetime, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(HERE, "manifest.json")))
from content_local import CITIES, GUIDES, LOCAL
from content_more import REVIEWS_FULL, INDUSTRIES, SERVICE_FACTS, GUIDES_MORE
GUIDES.extend(GUIDES_MORE)
from content_guides3 import GUIDES_3
GUIDES.extend(GUIDES_3)
CITY = {c["slug"]: c for c in CITIES}
GUIDE = {g["slug"]: g for g in GUIDES}
TODAY = datetime.date.today().isoformat()
PAGES = []  # (path, priority)
import hashlib as _h
def _ver(f): return _h.md5(open(os.path.join(OUT, f.lstrip("/")), "rb").read()).hexdigest()[:8]
CSS_V, JS_V = _ver("/assets/css/styles.css"), _ver("/assets/js/site.js")
import re as _r0
CSS_INLINE = _r0.sub(r"\s*\n\s*", "", _r0.sub(r"/\*.*?\*/", "", open(os.path.join(OUT, "assets/css/styles.css")).read(), flags=_r0.S))
esc = html.escape

# ------------------------------------------------------------ helpers
def srcset(k, maxw=None):
    ws = [w for w in M[k]["sizes"] if not maxw or w <= maxw] or M[k]["sizes"][:1]
    return ", ".join(f"/assets/img/{k}-{w}.webp {w}w" for w in ws)

def best(k, maxw=1600):
    s = [w for w in M[k]["sizes"] if w <= maxw]
    return f"/assets/img/{k}-{s[-1]}.webp"

def img(k, sizes="(max-width: 700px) 100vw, 50vw", cls="", eager=False, alt=None, maxw=None):
    m = M[k]
    w = m["sizes"][-1]; h = round(m["h"] * w / m["w"])
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img src="{best(k, 640)}" srcset="{srcset(k, maxw)}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{esc(alt or m["alt"])}" {load}{c}>')

def hero_img(k, sizes="100vw", eager=True, alt=""):
    # dimmed page-hero backgrounds don't need full resolution
    return img(k, "(max-width: 640px) 55vw, 75vw", eager=eager, alt=alt)

def ba(before, after, title="", caption=""):
    cap = f"<figcaption><strong>{esc(title)}</strong>{esc(caption)}</figcaption>" if title else ""
    bs = "(max-width: 640px) 100vw, (max-width: 1000px) 50vw, 380px"
    return f'''<figure><div class="ba">
{img(before, bs)}
<div class="after">{img(after, bs)}</div>
<span class="lbl b">Before</span><span class="lbl a">After</span><div class="bar"></div>
<input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after: {esc(title or M[after]["alt"])}">
</div>{cap}</figure>'''

def photo(spec):
    if "|" in spec:
        b, a = spec.split("|"); return ba(b, a, "Before & after", " — " + M[a]["alt"])
    return f'<figure>{img(spec, "(max-width: 640px) 100vw, (max-width: 1000px) 50vw, 380px")}<figcaption>{esc(M[spec]["alt"])}</figcaption></figure>'

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"

ORG_ID = SITE + "/#business"
BUSINESS = {
    "@context": "https://schema.org",
    "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
    "@id": ORG_ID,
    "name": NAME,
    "legalName": LEGAL,
    "alternateName": ["Living Water", "Living Water PWS", "Living Water Pressure Washing"],
    "url": SITE + "/",
    "logo": SITE + "/assets/img/living-water-logo.png",
    "image": [SITE + "/assets/img/og-living-water-pressure-washing.jpg"],
    "description": "Pressure washing, sandblasting, brick cleaning, heritage restoration and disaster restoration for residential, commercial and industrial properties across Toronto and the Greater Toronto Area since 1998.",
    "foundingDate": "1998",
    "email": EMAIL,
    "telephone": PHONE_MAIN[0],
    "contactPoint": [
        {"@type": "ContactPoint", "telephone": PHONE_MAIN[0], "contactType": "customer service", "areaServed": "CA-ON", "availableLanguage": "English"},
        {"@type": "ContactPoint", "telephone": PHONE_TOLL[0], "contactType": "sales", "contactOption": "TollFree", "areaServed": "CA"},
        {"@type": "ContactPoint", "telephone": PHONE_EMERG[0], "contactType": "emergency", "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}},
    ],
    "address": {"@type": "PostalAddress", "streetAddress": ADDR["street"], "addressLocality": ADDR["city"], "addressRegion": ADDR["region"], "postalCode": ADDR["postal"], "addressCountry": ADDR["country"]},
    "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
    "hasMap": GBP_MAPS,
    "sameAs": SAME_AS,
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "18:00"}],
    "areaServed": [{"@type": "City", "name": a} for a in AREAS] + [{"@type": "AdministrativeArea", "name": "Greater Toronto Area"}],
    "knowsAbout": ["Pressure washing", "Power washing", "Hot water pressure washing", "High-pressure water jetting", "Interlock cleaning and sealing", "Roof moss removal", "Parking garage cleaning", "Heavy equipment degreasing", "Anti-graffiti coatings", "Stone restoration", "Rust removal", "Soft washing", "Sandblasting", "Dustless blasting", "Soda blasting", "Hydro jetting", "Brick cleaning", "Paint removal", "Efflorescence removal", "Graffiti removal", "Heritage masonry restoration", "Elevator pit cleaning", "Fire damage restoration", "Water damage restoration", "Mould remediation"],
    "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "ISSA GBAC certification"}, {"@type": "EducationalOccupationalCredential", "name": "WSIB coverage (Ontario)"}],
    "slogan": "Trusted surface restoration, done with integrity.",
    "priceRange": "$$",
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Pressure washing and restoration services",
                        "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": SERVICES[s]["nav"], "url": f"{SITE}/{s}/"}} for s in SERVICE_ORDER_CORE + SERVICE_ORDER_SPECIAL + SERVICE_ORDER_SUB + SERVICE_ORDER_IND]},
}
WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME, "publisher": {"@id": ORG_ID}, "inLanguage": "en-CA"}

def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "@id": SITE + trail[-1][1] + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(trail)]}

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def crumbs_html(trail):
    parts = []
    for i, (n, p) in enumerate(trail):
        parts.append(f'<a href="{p}">{esc(n)}</a>' if i < len(trail) - 1 else f'<span aria-current="page">{esc(n)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span>/</span> '.join(parts) + "</nav>"

# ------------------------------------------------------------ layout
def nav_html(current):
    def a(href, label):
        cur = ' aria-current="page"' if href == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    _moved = ['historical-remediation', 'disaster-restoration']  # restoration services sit under the Specialised label so the core block stays an even 2-column grid
    core = "".join(f"<li>{a('/'+s+'/', SERVICES[s]['nav'])}</li>" for s in SERVICE_ORDER_CORE if s not in _moved)
    spec = "".join(f"<li>{a('/'+s+'/', SERVICES[s]['nav'])}</li>" for s in _moved + SERVICE_ORDER_SPECIAL)
    return f'''<nav class="nav" id="nav" aria-label="Main">
<div class="nav-head"><img src="/assets/img/living-water-logo-440.webp" width="440" height="70" alt="" loading="lazy"><button class="nav-close" type="button" aria-label="Close menu"></button></div>
<ul>
<li class="ni-home">{a("/", "Home")}</li>
<li class="has-sub ni-svc"><button type="button" aria-expanded="false" aria-controls="sub-services">Services ▾</button>
<ul class="sub" id="sub-services"><li>{a("/power-washing-services/", "<strong>All Services</strong>")}</li>{core}<li class="sub-label">Specialised &amp; Restoration</li>{spec}<li class="sub-label">Popular</li>{"".join(f"<li>{a('/'+s+'/', SERVICES[s]['nav'])}</li>" for s in SERVICE_ORDER_SUB)}<li class="sub-label">Industrial &amp; Warehouse</li>{"".join(f"<li>{a('/'+s+'/', SERVICES[s]['nav'])}</li>" for s in SERVICE_ORDER_IND)}</ul></li>
<li class="has-sub ni-area"><button type="button" aria-expanded="false" aria-controls="sub-areas">Areas ▾</button>
<ul class="sub" id="sub-areas"><li>{a("/service-areas/", "<strong>All Service Areas</strong>")}</li>{"".join(f"<li>{a('/pressure-washing-'+c['slug']+'/', c['name'])}</li>" for c in CITIES)}</ul></li>
<li class="ni-price">{a("/pressure-washing-prices-toronto/", "Pricing")}</li>
<li class="ni-guide">{a("/guides/", "Guides")}</li>
<li class="has-sub ni-info"><button type="button" aria-expanded="false" aria-controls="sub-about">About ▾</button>
<ul class="sub" id="sub-about"><li>{a("/about-us/", "About Living Water")}</li><li>{a("/reviews/", "Customer Reviews")}</li><li>{a("/industries/", "Industries We Serve")}</li><li>{a("/gallery/", "Project Gallery")}</li>{("<li>" + a("/projects/", "Case Studies") + "</li>") if PROJECTS else ""}<li>{a("/faq/", "FAQ")}</li></ul></li>
<li class="ni-mail">{a("/contact/", "Contact")}</li>
</ul>
<div class="nav-foot"><a class="nav-quote" href="/contact/#quote">Get a Free Quote</a><div class="nav-calls"><a class="nav-call" href="tel:{PHONE_MAIN[0]}"><small>Call</small>{PHONE_MAIN[1]}</a><a class="nav-call em" href="tel:{PHONE_EMERG[0]}"><small>24/7 Emergency</small>{PHONE_EMERG[1]}</a></div></div>
</nav><div class="nav-scrim" hidden></div>'''

def footer_html():
    core = "".join(f'<li><a href="/{s}/">{SERVICES[s]["nav"]}</a></li>' for s in SERVICE_ORDER_CORE)
    spec = "".join(f'<li><a href="/{s}/">{SERVICES[s]["nav"]}</a></li>' for s in SERVICE_ORDER_SPECIAL) + '<li><a href="/elevator-pit-water-removal/">Elevator Pit Water Removal (24/7)</a></li>'
    return f'''<footer class="site-footer">
<div class="wrap fgrid">
<div>
<img src="/assets/img/living-water-logo-footer.png" width="300" height="70" alt="Living Water Pressure Wash Services logo" loading="lazy">
<p style="margin-top:16px">Trusted surface restoration, done with integrity. Pressure washing, sandblasting and restoration across the Greater Toronto Area since 1998.</p>
<div class="badges"><span>Since 1998</span><span>$5M Insured</span><span>WSIB</span><span>ISSA-GBAC</span><span>4.9★ Google</span></div>
</div>
<div><h3>Services</h3><ul>{core}</ul></div>
<div><h3>Specialised</h3><ul>{spec}{"".join(f'<li><a href="/{x}/">{SERVICES[x]["nav"]}</a></li>' for x in SERVICE_ORDER_SUB)}</ul><h3 style="margin-top:22px">Industrial</h3><ul>{"".join(f'<li><a href="/{x}/">{SERVICES[x]["nav"]}</a></li>' for x in SERVICE_ORDER_IND)}</ul><h3 style="margin-top:22px">Resources</h3><ul><li><a href="/guides/">Expert Guides</a></li><li><a href="/pressure-washing-prices-toronto/">Pricing</a></li><li><a href="/reviews/">Reviews</a></li><li><a href="/industries/">Industries</a></li><li><a href="/faq/">FAQ</a></li><li><a href="/glossary/">Glossary</a></li><li><a href="/gallery/">Project Gallery</a></li><li><a href="/interlock-cleaning-sealing-cost-calculator/">Interlock Cost Calculator</a></li><li><a href="/masonry-cleaning-for-home-builders/">For Home Builders</a></li><li><a href="/about-us/">About Us</a></li></ul></div>
<div><h3>Service Areas</h3><ul>{"".join(f'<li><a href="/pressure-washing-{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES)}<li><a href="/service-areas/">All areas →</a></li></ul></div>
<div><h3>Get in Touch</h3><ul class="nap">
<li>Main Office<br><a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a></li>
<li>Toll Free<br><a href="tel:{PHONE_TOLL[0]}">{PHONE_TOLL[1]}</a></li>
<li>24/7 Emergency Line<br><a href="tel:{PHONE_EMERG[0]}">{PHONE_EMERG[1]}</a></li>
<li>Email<br><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>Office hours<br>Mon–Fri 7 am – 6 pm<br><small>Emergency line 24/7</small></li>
<li><a href="{GBP_MAPS}" target="_blank" rel="noopener">{ADDR["street"]}, {ADDR["city"]}, {ADDR["region"]} {ADDR["postal"]}</a></li>
<li><a class="rv" href="{GBP_REVIEW}" target="_blank" rel="noopener">★ Review us on Google</a></li>
</ul>
<p class="social"><a href="{SAME_AS[1]}" target="_blank" rel="noopener">Instagram</a> · <a href="{SAME_AS[3]}" target="_blank" rel="noopener">Facebook</a> · <a href="{SAME_AS[2]}" target="_blank" rel="noopener">LinkedIn</a></p></div>
</div>
<div class="wrap copy"><span>© <span id="year">2026</span> {LEGAL} All rights reserved.</span>
<span><a href="/safety-policy/">Safety Policy</a> · <a href="/privacy-policy/">Privacy Policy</a> · <a href="/sitemap/">Sitemap</a></span>
<span class="credit">Website created and managed by <a href="https://purewebgrowth.ca" rel="noopener">Pure Web Growth</a></span></div>
</footer>
<a class="btn float-cta wa" href="https://wa.me/16478334343?text=Hi%20Living%20Water%2C%20I%27d%20like%20a%20quote." target="_blank" rel="noopener" data-wa aria-label="Chat with Living Water on WhatsApp"><svg viewBox="0 0 32 32" width="22" height="22" aria-hidden="true" fill="currentColor"><path d="M16.04 3C9.4 3 4 8.38 4 15c0 2.12.56 4.19 1.62 6.02L4 29l8.17-1.58A12.05 12.05 0 0 0 16.04 27C22.66 27 28 21.62 28 15S22.66 3 16.04 3zm0 21.9c-1.8 0-3.56-.48-5.1-1.4l-.37-.22-3.82.74.78-3.7-.24-.38A9.8 9.8 0 0 1 6.2 15c0-5.42 4.42-9.84 9.84-9.84S25.9 9.58 25.9 15s-4.42 9.9-9.86 9.9zm5.4-7.4c-.3-.15-1.75-.86-2.02-.96-.27-.1-.47-.15-.67.15-.2.3-.77.96-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.25-.46-2.38-1.47-.88-.78-1.47-1.75-1.64-2.05-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.5h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.5s1.07 2.9 1.22 3.1c.15.2 2.1 3.2 5.08 4.5.7.3 1.26.48 1.7.62.72.23 1.37.2 1.88.12.57-.08 1.75-.72 2-1.4.25-.7.25-1.3.17-1.42-.07-.12-.27-.2-.57-.35z"/></svg><span>Chat on WhatsApp</span></a>
<nav class="mobile-bar" aria-label="Quick contact"><a href="tel:{PHONE_MAIN[0]}">📞 Call</a><a href="tel:{PHONE_EMERG[0]}">🚨 24/7</a><a class="wa-m" href="https://wa.me/16478334343?text=Hi%20Living%20Water%2C%20I%27d%20like%20a%20quote." target="_blank" rel="noopener" data-wa>WhatsApp</a><a class="q" href="/contact/#quote">Free Quote</a></nav>'''

OG_DONE = set()
def og_for(key):
    """1200x630 JPEG social card cropped from a page's hero photo."""
    from PIL import Image, ImageOps
    fn = f"og/{key}.jpg"
    if key not in OG_DONE:
        os.makedirs(OUT + "/assets/img/og", exist_ok=True)
        src = OUT + best(key)
        ImageOps.fit(Image.open(src).convert("RGB"), (1200, 630), Image.LANCZOS).save(OUT + "/assets/img/" + fn, quality=80, optimize=True)
        OG_DONE.add(key)
    return fn

PAGE_META = {}
def page(path, title, desc, body, schema=(), og_img=None, preload=None, priority="0.7", noindex=False, page_type="WebPage", crumbs=None, og_type="website"):
    canonical = SITE + path
    body = add_h2_ids(body)
    body = autolink(body, path)
    # lively compact banner on every page except the homepage and service pages (owner request)
    if path != "/" and path != "/power-washing-services/" and path.strip("/") not in SERVICES:
        body = body.replace('<section class="page-hero">', '<section class="page-hero hero-live">', 1)
    if not noindex and path != "/" and ('<section class="page-hero"' in body or 'class="hero2 hero2-svc"' in body):
        i = body.index("</section>") + len("</section>")
        body = body[:i] + TRUST + body[i:]
    if og_img is None:
        og_img = og_for(preload) if preload else "og-living-water-pressure-washing.jpg"
    imgs = []
    for k in __import__("re").findall(r"/assets/img/([a-z0-9-]+)-\d+\.webp", body):
        if k in M and k not in imgs: imgs.append(k)
    webpage = {"@context": "https://schema.org", "@type": page_type, "@id": canonical + "#webpage", "url": canonical, "name": title,
               "description": desc, "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": ORG_ID}, "inLanguage": "en-CA",
               "dateModified": TODAY, "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "/assets/img/" + og_img},
               "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".answer"]}}
    if crumbs: webpage["breadcrumb"] = {"@id": canonical + "#breadcrumb"}
    schema = [webpage] + list(schema)
    pre = f'<link rel="preload" as="image" href="{best(preload, 640)}" imagesrcset="{srcset(preload)}" imagesizes="{"100vw" if path == "/" else "(max-width: 640px) 55vw, 75vw"}" fetchpriority="high">' if preload else ""
    og_url = og_img if og_img.startswith("http") else f"{SITE}/assets/img/{og_img}"
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    doc = f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en-ca" href="{canonical}"><link rel="alternate" hreflang="x-default" href="{canonical}">
<meta name="robots" content="{robots}">
<meta name="geo.region" content="CA-ON"><meta name="geo.placename" content="Toronto">
<meta property="og:type" content="{og_type}"><meta property="og:locale" content="en_CA"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{og_url}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{og_url}">
<meta name="theme-color" content="#0e7b87">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" type="image/png" href="/assets/icons/icon-192.png"><link rel="apple-touch-icon" href="/assets/icons/icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/josefin-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/public-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<style>{CSS_INLINE}</style>
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
{ld(BUSINESS) if path == "/" else ""}{ld(WEBSITE) if path == "/" else ""}{"".join(ld(s) for s in schema)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{seasonal_bar(path)}
<div class="topbar"><div class="wrap"><span class="tb-mail"><a href="mailto:{EMAIL}">{EMAIL}</a><span class="hide-sm"> | Serving Toronto &amp; the GTA since 1998</span></span><span>24/7 Emergency: <a href="tel:{PHONE_EMERG[0]}">{PHONE_EMERG[1]}</a></span></div></div>
<header class="site-header"><div class="wrap">
<a class="logo" href="/" aria-label="Living Water Pressure Wash Services home"><img src="/assets/img/living-water-logo-440.webp" width="440" height="70" alt="Living Water Pressure Wash Services" fetchpriority="high"></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span></button>
{nav_html(path)}
<a class="btn sm header-cta" href="/contact/#quote">Get a Free Quote</a>
</div></header>
<main id="main">
{body}
</main>
{footer_html()}
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer"><button type="button" aria-label="Close">×</button><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="><p></p></div>
<script src="/assets/js/site.js?v={JS_V}" defer></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}(function(){{var h=location.hostname;if(!/(^|\\.)livingwater-pws\\.com$/.test(h)&&!/[?&]ga=1/.test(location.search))return;gtag('js',new Date());gtag('config','{GA_ID}');addEventListener('load',function(){{setTimeout(function(){{var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id={GA_ID}';document.head.appendChild(s)}},1500)}})}})()</script>
</body>
</html>'''
    fn = OUT + path + ("index.html" if path.endswith("/") else "")
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w").write(doc)
    if not noindex:
        PAGES.append((path, priority))
        PAGE_META[path] = {"title": title, "desc": desc, "imgs": imgs}

# ------------------------------------------------------------ shared blocks
def service_cards(slugs, tag_attr="short"):
    out = []
    for s in slugs:
        d = SERVICES[s]
        out.append(f'''<article class="card">{img(d["card"], "(max-width: 640px) 82vw, (max-width: 1000px) 50vw, 33vw")}
<div class="body"><span class="tag">{esc(d[tag_attr])}</span><h3><a href="/{s}/">{esc(d["nav"])}</a></h3><p>{esc(d["card_text"])}</p><span class="more">Learn more →</span></div></article>''')
    return '<div class="grid g3 swipe">' + "".join(out) + '</div><p class="swipe-hint" aria-hidden="true">Swipe for more →</p>'

# Service pages show only 2 relevant reviews (Dec 14 2026): the full 6-review block (~560 identical words)
# on every service page was the largest shared boilerplate across service pages.
_REV_COMMERCIAL = {"warehouse-cleaning", "industrial-floor-cleaning", "loading-dock-cleaning", "factory-plant-cleaning", "commercial-power-washing", "industrial-power-washing", "heavy-equipment-washing", "graffiti-removal",
                   "elevator-pit-cleaning", "elevator-pit-water-removal", "parking-garage-cleaning", "sandblasting-services",
                   "disaster-restoration", "historical-remediation", "metal-restoration", "dry-ice-blasting", "soda-blasting"}
_REV_HOME = {"driveway-interlock-cleaning", "paver-stone-sealing", "deck-fence-cleaning", "residential-power-washing"}

def _review_pick(slug):
    if slug is None: return list(range(len(REVIEWS)))
    if slug in _REV_COMMERCIAL: return [3, 5]
    if slug in _REV_HOME: return [2, 0]
    h = sum(map(ord, slug))
    return [[1, 4], [4, 5], [0, 1], [2, 5]][h % 4]

def reviews_block(slug=None):
    picks = _review_pick(slug)
    items = "".join(f'<figure class="review"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{esc(REVIEWS[i][1])}”</blockquote><figcaption><cite>{esc(REVIEWS[i][0])}</cite><small>Google review</small></figcaption></figure>' for i in picks)
    return f'''<section class="soft"><div class="wrap">
<div class="section-head"><span class="pill light">Verified Feedback</span><h2>What Our Clients Say</h2><p>Rated 4.9 / 5 on Google by homeowners, property management firms, condominium boards and facility managers across the GTA.</p></div>
<div class="reviews" tabindex="0" role="region" aria-label="Customer reviews">{items}</div><p class="swipe-hint" aria-hidden="true">Swipe for more reviews →</p>
<p class="center" style="margin-top:30px"><a class="btn line" href="/reviews/">Read all {GBP_COUNT} reviews</a></p>
</div></section>'''

def area_url(a):
    for c in CITIES:
        if a == c["name"] or a in c["name"].split(" & "):
            return f"/pressure-washing-{c['slug']}/"
    return None

def guides_for(slug):
    return [g for g in GUIDES if slug in g["related"]]

def areas_block(dark=True):
    lis = "".join(f'<li><a href="{area_url(a)}">{a}</a></li>' if area_url(a) else f"<li>{a}</li>" for a in AREAS)
    return f'''<section class="{'dark' if dark else 'soft'}"><div class="wrap center">
<span class="pill">GTA Coverage</span><h2>Serving Toronto &amp; the Greater Toronto Area</h2>
<p style="max-width:720px;margin:0 auto 26px">Our pressure washing fleet is dispatched daily across GTA municipalities, fully equipped with high-volume hot-water systems.</p>
<ul class="areas">{lis}</ul>
<p style="margin-top:24px"><a class="btn ghost" href="/service-areas/">See all service areas</a></p>
</div></section>'''

def faq_block(faqs, title="Frequently Asked Questions"):
    items = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs)
    return f'<section><div class="wrap"><div class="section-head"><span class="pill light">Questions</span><h2>{title}</h2><p>Anything not covered here? Call <a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a> and ask.</p></div><div class="faq">{items}</div></div></section>'

def cta_block():
    return f'''<section><div class="wrap"><div class="cta-band">
<div><h2>Is your property looking tired?</h2><p>Toronto &amp; GTA · typically booked within 2–5 days. Emergency and disaster restoration answered 24/7 on <a style="color:#fff" href="tel:{PHONE_EMERG[0]}">{PHONE_EMERG[1]}</a>.</p>
<div class="cta-row" style="justify-content:flex-start"><a class="btn" href="/contact/#quote">Request a quote online</a><a class="btn ghost" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a></div></div>
<ul class="ticks"><li>Free no-obligation assessment</li><li>Fixed written quote before any work starts</li><li>Certificate of insurance and WSIB clearance supplied</li><li>Re-clean guarantee</li></ul>
</div></div></section>'''

def process_block():
    steps = "".join(f'<div class="step"><h3>{t}</h3><p>{d}</p></div>' for t, d in PROCESS)
    return f'<section class="soft"><div class="wrap"><div class="section-head"><span class="pill light">How it works</span><h2>Four steps, no surprises on the invoice.</h2></div><div class="steps">{steps}</div></div></section>'

def facts_block():
    return f'''<div class="facts"><h3>Living Water at a glance</h3><dl>
<dt>Business</dt><dd>{LEGAL}</dd>
<dt>Founded</dt><dd>1998 — 28 years in business</dd>
<dt>Projects</dt><dd>7,500+ residential, commercial, industrial and heritage properties</dd>
<dt>Insurance</dt><dd>$5M commercial general liability · WSIB covered · ISSA-GBAC certified</dd>
<dt>Rating</dt><dd>4.9 / 5 on Google</dd>
<dt>Service area</dt><dd>Toronto, the GTA, Hamilton, Niagara, Guelph, Cambridge, Barrie &amp; Simcoe County</dd>
<dt>Phone</dt><dd><a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a> · 24/7 emergency <a href="tel:{PHONE_EMERG[0]}">{PHONE_EMERG[1]}</a></dd>
</dl></div>'''

def quote_aside():
    return f'''<div class="contact-card"><h2 class="h3">Get a free quote</h2><p>Fixed written price before any work starts.</p>
<p><a class="btn" style="width:100%;justify-content:center" href="/contact/#quote">Request a quote</a></p>
<p style="text-align:center;margin:-6px 0 14px"><a href="/pressure-washing-prices-toronto/">See pricing &amp; what affects cost →</a></p>
<ul class="contact-list"><li><b>Main office</b><a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a></li><li><b>24/7 emergency</b><a href="tel:{PHONE_EMERG[0]}">{PHONE_EMERG[1]}</a></li></ul>
<p class="qa-trust"><a href="{GBP_MAPS}" target="_blank" rel="noopener">★ {GBP_RATING} from {GBP_COUNT} Google reviews</a><br>$5M insured · WSIB covered · Since 1998</p></div>'''

# ------------------------------------------------------------ HOME
def featured_video():
    p = next((x for x in PROJECTS if "sunnybrook" in x["slug"] and x["videos"]), None)
    if not p: return ""
    v = p["videos"][0]
    return f"""<section class="soft"><div class="wrap split">
<div><span class="pill light">Featured project</span><h2>{esc(p["title"])}</h2><p>{esc(p.get("description",""))}</p>
<ul class="ticks"><li>Boom-lift work around an operating hospital</li><li>Site safety plan, fencing and signage</li><li>$5M insured, WSIB covered crews</li></ul>
<a class="btn" href="/projects/{p["slug"]}/">View the case study</a></div>
<div><figure class="vid"><video controls playsinline preload="none" poster="{best(v["poster"], 960)}" width="{v["w"]}" height="{v["h"]}" aria-label="{esc(p["title"])} video"><source src="{v["src"]}" type="video/mp4"></video></figure></div>
</div></section>"""

LOGO_SCALE = {"atlas": 1.3, "rbc": 1.3, "mcdonalds": 1.45, "permacon": 1.3}  # mobile only: balances logos that sit small inside their 300x150 canvas
CLIENT_LOGOS = [("city-of-toronto", "City of Toronto"), ("cbre", "CBRE"), ("thyssenkrupp-elevator", "ThyssenKrupp Elevator"), ("rbc", "RBC"), ("mcdonalds", "McDonald's"), ("permacon", "Permacon"), ("atlas", "Atlas"), ("oaks-landscape-products", "Oaks Landscape Products")]

HERO_STYLE = "slider"   # "classic" = original photo-background banner (see docs/hero-backup/)
# service pages with a before/after slider banner: slug -> (before, after, label)
SLIDER_HEROES = {"graffiti-removal": ("graffiti-removal-block-wall-before", "graffiti-removal-block-wall-after", "graffiti removal from a block wall"),
    "efflorescence-removal": ("efflorescence-brick-facade-before", "efflorescence-brick-facade-after", "efflorescence removal on a new brick building"),
    "brick-cleaning-paint-removal": ("new-condo-lobby-brick-cleaning-before", "new-condo-lobby-brick-cleaning-after", "brick wall cleaning in a condo lobby"),
    "paint-removal": ("interior-brick-paint-removal-before", "interior-brick-paint-removal-after", "paint removal from an interior brick wall"),
    "residential-power-washing": ("stone-patio-cleaning-before", "stone-patio-cleaning-after", "residential stone patio pressure washing"),
    "driveway-interlock-cleaning": ("charcoal-paver-driveway-with-white-efflorescence-blotches-before-clean", "charcoal-paver-driveway-after-efflorescence-cleaning", "paver driveway cleaning"),
    "house-washing": ("brick-masonry-house-cleaning-before", "brick-masonry-house-cleaning-after", "brick house exterior washing"),
    "deck-fence-cleaning": ("rooftop-deck-rust-stain-removal-before-1", "rooftop-deck-rust-stain-removal-after-1", "rooftop deck cleaning and rust stain removal"),
    "paver-stone-sealing": ("stone-patio-cleaning-before", "stone-patio-cleaning-after", "stone patio cleaning before sealing")}
HERO_PAIR = ("efflorescence-removal-on-a-stone-wall-before-1", "efflorescence-removal-on-a-stone-wall-after-1")
_I = lambda p: '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'
HERO_ICONS = [
    (_I('<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>'), "Residential &amp; Commercial"),
    (_I('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'), "Safe &amp; Eco-Friendly Methods"),
    (_I('<circle cx="12" cy="9" r="5.5"/><path d="M9 14l-1.5 7 4.5-2.5 4.5 2.5L15 14"/>'), "Experienced &amp; Insured"),
    (_I('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>'), "Serving Toronto &amp; the GTA"),
]
HERO_BENEFITS = ["Enhance Curb Appeal", "Prevent Long-Term Damage", "Increase Property Value", "A Cleaner, Healthier Space"]

def hero_block():
    if HERO_STYLE == "classic":
        return f'''<section class="hero" aria-labelledby="h1">
<picture>{img("heritage-stone-wall-pressure-washing-toronto", "100vw", eager=True, alt="")}</picture>
<div class="wrap">
<span class="pill">Professional Pressure Washing · Since 1998</span>
<h1 id="h1">Pressure Washing, Restoration &amp; Sandblasting <em>across Toronto &amp; the GTA</em></h1>
<p class="lead">Living Water has cleaned and restored more than 7,500 homes, commercial buildings, industrial sites and heritage landmarks across the Greater Toronto Area since 1998 — $5M insured, WSIB covered and rated 4.9★ on Google.</p>
<div class="cta-row"><a class="btn" href="/contact/#quote">Get Your Free Quote</a><a class="btn ghost" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a></div>
</div></section>'''
    b, a = HERO_PAIR
    sz = "100vw"
    icons = "".join(f'<li>{i}<span>{t}</span></li>' for i, t in HERO_ICONS)
    ben = "".join(f'<li><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9.500"/><path d="M8 12.500l3 3 5-6"/></svg>{t}</li>' for t in HERO_BENEFITS)
    return f'''<section class="hero2" aria-labelledby="h1">
<div class="hero2-ba ba" id="hero-ba">{img(b, sz, eager=True, alt="Stone wall covered in white efflorescence before cleaning", maxw=1280)}
<div class="after">{img(a, sz, eager=True, alt="The same stone wall after professional efflorescence removal", maxw=1280).replace('fetchpriority="high"', 'fetchpriority="low" decoding="async"')}</div>
<span class="lbl b">Before</span><span class="lbl a">After</span><div class="bar"></div>
<input type="range" min="0" max="100" value="84" aria-label="Drag to compare before and after: stone wall efflorescence removal">
</div>
<div class="hero2-copy">
<span class="pill">Professional Pressure Washing · Since 1998</span>
<h1 id="h1">Pressure &amp; Power Washing Company <em>Across Toronto &amp; the GTA</em></h1>
<p class="lead">Commercial, condo, industrial and home exterior cleaning since 1998, plus brick cleaning, sandblasting and restoration. $5M insured, WSIB covered, rated {GBP_RATING}★ from {GBP_COUNT} Google reviews.</p>
<ul class="hero2-icons">{icons}</ul>
<div class="cta-row"><a class="btn" href="/contact/#quote">Get a Free Quote</a><a class="btn ghost" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a></div>
</div>
</section>
<div class="hero2-strip"><ul>{ben}</ul></div>'''

def home():
    stats = f'''<div class="stats">
<div class="stat"><b>28</b><span>years in business</span><p>Washing, blasting and restoring across the GTA since 1998.</p></div>
<div class="stat"><b>7,500+</b><span>properties cleaned</span><p>Residential, commercial, industrial and heritage.</p></div>
<div class="stat"><b>$5M</b><span>liability insured</span><p>Plus full WSIB coverage. COI issued before we start.</p></div>
<div class="stat"><b>4.9★</b><span>rating on Google</span><p>From homeowners and property managers across the GTA.</p></div></div>'''
    newp = [(pr[0], pr[1], p["title"], "", p["slug"]) for p in PROJECTS for pr in p["pairs"][:1]][:3]
    work = "".join(ba(b, a, t, "").replace("</figcaption></figure>", f' <a class="proj-link" href="/projects/{s_}/" aria-label="View case study: {t.replace(chr(34), chr(39))}">View case study →</a></figcaption></figure>') for b, a, t, c, s_ in newp)
    work += "".join(ba(b, a, t, " — " + c) for b, a, t, c in GALLERY_PAIRS[:max(0, 3 - len(newp))])
    capabilities = ["Residential, commercial & industrial power washing", "Brick acid wash & paint removal", "Efflorescence removal", "Industrial hydro jetting", "Concrete blasting & rust removal", "Swimming pool prep", "Micro & soda blasting", "Fire damage restoration", "Historical, stone & metal restoration", "Monument cleaning"]
    body = f'''
{hero_block()}
{TRUST}
{winter_feature()}

<section><div class="wrap">
<div class="section-head"><span class="pill light">Comprehensive Capabilities</span><h2>Professional Pressure Washing, Restoration &amp; Sandblasting Services</h2>
<p>From residential driveways to heritage facades and industrial hydro jetting — every service has its own method, its own specialists and its own quote.</p></div>
{service_cards(SERVICE_ORDER_CORE[:6])}
<h3 class="center" style="margin:50px 0 24px">Most-Requested Services</h3>
{service_cards(SERVICE_ORDER_SUB)}
<h3 class="center" style="margin:50px 0 24px">Specialised Cleaning Services</h3>
{service_cards(SERVICE_ORDER_SPECIAL[:3])}
<p class="center" style="margin-top:34px"><a class="btn line" href="/power-washing-services/">View all services</a></p>
</div></section>

<section class="soft"><div class="wrap split">
<div><span class="pill light">For Property Managers</span><h2>Commercial pressure washing in Toronto</h2>
<p>We clean plazas, storefronts, office and condo buildings, parking garages, loading docks, warehouses and plants across Toronto and the GTA. We can schedule around your tenants, including early mornings, after hours and weekends, and send a Certificate of Insurance and WSIB clearance before we start.</p>
<ul class="ticks"><li><a href="/commercial-power-washing/">Commercial pressure washing</a> for storefronts, sidewalks, plazas and building exteriors</li><li><a href="/condo-property-manager-pressure-washing-toronto/">Condo and property management</a>: facades, garages, <a href="/elevator-pit-cleaning/">elevator pits</a> and <a href="/graffiti-removal/">graffiti</a></li><li><a href="/industrial-power-washing/">Industrial pressure washing</a> and hydro jetting for plants, floors and equipment</li><li><a href="/warehouse-cleaning/">Warehouse cleaning</a>, <a href="/industrial-floor-cleaning/">industrial floor degreasing</a> and <a href="/loading-dock-cleaning/">loading dock cleaning</a>, done in zones after hours or between shifts</li><li><a href="/outdoor-event-venue-cleanup/">Outdoor event and venue clean-up</a>: plazas, patios and seating washed before and after concerts, festivals and events</li><li>One fixed written quote per property, with before-and-after photos for your records</li></ul>
<a class="btn" href="/contact/#quote">Get a commercial quote</a></div>
<div>{img("crew-washing-a-plaza", "(max-width:1000px) 100vw, 45vw")}</div>
</div></section>

<section><div class="wrap split">
<div><span class="pill light">Why Living Water</span><h2>Twenty-eight years of not ruining anyone's brick.</h2>
<p>Anyone can rent a pressure washer. The difference is knowing when <em>not</em> to use one — soft washing siding, soda blasting heritage masonry, neutralising an acid wash properly. That judgement is what 7,500+ property owners have trusted us with.</p>
<ul class="ticks"><li>28+ years serving commercial, industrial and residential GTA sites</li><li>Fully licensed, with $5M comprehensive general liability</li><li>WSIB covered — protecting building owners from liability</li><li>Certified boom and scissor lift operators</li><li>Satisfaction guaranteed: not thrilled? We re-clean for free</li></ul>
<a class="btn" href="/about-us/">About our team</a></div>
<div>{img("living-water-van-residential-pressure-washing", "(max-width:1000px) 100vw, 45vw")}</div>
</div>
<div class="wrap" style="margin-top:50px">{stats}</div></section>

<section class="clients" aria-labelledby="clients-h"><div class="wrap">
<div class="section-head"><span class="pill light">Trusted By</span><h2 id="clients-h">Trusted by Property Owners, Brands and Municipalities</h2></div>
<ul class="logos">{"".join(f'<li><img src="/assets/img/clients/{k}.webp" alt="{esc(n)} logo" width="300" height="150" loading="lazy" decoding="async" style="--s:{LOGO_SCALE.get(k, 0.95)}"></li>' for k, n in CLIENT_LOGOS)}</ul>
</div></section>

<section><div class="wrap">
<div class="section-head"><span class="pill light">The Work</span><h2>Quality Work. Proven Results.</h2><p>Drag the slider to compare real Living Water projects, before and after.</p></div>
<div class="grid g3">{work}</div>
<p class="center" style="margin-top:34px"><a class="btn line" href="/gallery/">See the full gallery</a></p>
</div></section>

{featured_video()}
{process_block()}

<section><div class="wrap split rev">
<div>{img("boom-lift-brick-facade-cleaning", "(max-width:1000px) 100vw, 40vw")}</div>
<div><span class="pill light">Industry Leaders</span><h2>Trusted surface restoration, done with integrity.</h2>
<p>Since 1998 we have been a structural restoration partner to property managers, general contractors, municipalities and heritage conservators. We don't just wash surfaces — we protect the investment behind them.</p>
<ul class="ticks cols">{"".join(f"<li>{c}</li>" for c in capabilities)}</ul>
{facts_block()}</div>
</div></section>

<section><div class="wrap" style="max-width:900px">
<h2>Professional pressure washing and power washing services in Toronto and the GTA</h2>
<p class="answer">Living Water is a Toronto pressure washing and power washing company with 28 years of experience in residential, commercial and industrial exterior cleaning. We clean brick, stone, interlock, driveways, decks, roofs, parking garages, building facades and elevator pits across the GTA, with hot-water and cold-water equipment, $5M liability insurance and WSIB coverage.</p>
<h3>What pressure washing services does Living Water offer?</h3>
<p>As a full-service pressure washing company, we cover four kinds of work, each with its own method and crew:</p>
<ul class="ticks"><li><strong>Home exteriors</strong> — <a href="/residential-power-washing/">residential pressure washing</a> of driveways, interlock, siding, brick, decks and roofs, with soft washing where high pressure would cause damage</li><li><strong>Commercial and condo properties</strong> — <a href="/commercial-power-washing/">commercial pressure washing</a> of plazas, storefronts, sidewalks and facades, plus <a href="/parking-garage-cleaning/">parking garages</a> and <a href="/elevator-pit-cleaning/">elevator pits</a>, scheduled after hours</li><li><strong>Industrial sites</strong> — <a href="/industrial-power-washing/">industrial pressure washing</a> and hydro jetting for plants, tanks and floors, and <a href="/heavy-equipment-washing/">heavy equipment washing</a></li><li><strong>Restoration</strong> — <a href="/brick-cleaning-paint-removal/">brick cleaning</a>, <a href="/paint-removal/">paint removal</a>, <a href="/graffiti-removal/">graffiti removal</a>, <a href="/sandblasting-services/">sandblasting</a> and <a href="/historical-remediation/">heritage restoration</a></li></ul>
<p>Every pressure washing service starts with a free assessment and a fixed written quote, with our Certificate of Insurance and WSIB clearance. See <a href="/power-washing-services/">all services</a>.</p>
<h3>What does pressure washing cost in Toronto?</h3>
<p>Price depends on surface, size, access and how heavy the staining is. Our <a href="/pressure-washing-prices-toronto/">Toronto pressure washing price guide</a> lists our published starting prices, our <a href="/guides/pressure-washing-cost-factors/">cost factors guide</a> explains what moves a quote up or down, and you can get a free written quote for your property in one visit or by sending photos.</p>
<h3>Looking for a pressure washing company near you?</h3>
<p>We work every day in <a href="/pressure-washing-toronto/">Toronto</a>, <a href="/pressure-washing-north-york/">North York</a>, <a href="/pressure-washing-etobicoke/">Etobicoke</a>, <a href="/pressure-washing-scarborough/">Scarborough</a>, <a href="/pressure-washing-vaughan/">Vaughan</a>, <a href="/pressure-washing-richmond-hill/">Richmond Hill</a>, <a href="/pressure-washing-markham/">Markham</a>, <a href="/pressure-washing-mississauga/">Mississauga</a>, <a href="/pressure-washing-brampton/">Brampton</a> and <a href="/pressure-washing-oakville/">Oakville</a>. Our crew travels to you, so a nearby pressure washer is a call away at <a href="tel:+1-416-663-8000">(416) 663-8000</a>.</p>
<h3>How to choose a pressure washing company</h3>
<p>Ask for proof of insurance and WSIB clearance, a written scope and price, and photos of similar completed work. Our short guide, <a href="/guides/how-to-choose-a-pressure-washing-company-toronto/">how to choose a pressure washing company in Toronto</a>, lists the questions to ask and the red flags to avoid. Commercial and condo clients can start with our <a href="/commercial-power-washing/">commercial pressure washing</a> and <a href="/condo-property-manager-pressure-washing-toronto/">condo and property manager</a> services.</p>
</div></section>

<section class="soft"><div class="wrap"><div class="section-head"><span class="pill light">Expert Guides</span><h2>Straight answers from 28 years on the tools</h2></div>
<div class="grid g3">{"".join(f'<article class="card"><div class="body"><span class="tag">Guide</span><h3><a href="/guides/{g["slug"]}/">{esc(g["title"])}</a></h3><p>{esc(g["answer"][:170].rsplit(" ",1)[0])}…</p><span class="more">Read guide →</span></div></article>' for g in GUIDES[:3])}</div>
<p class="center" style="margin-top:30px"><a class="btn line" href="/guides/">All guides</a></p></div></section>
{reviews_block()}
{areas_block()}
{faq_block(GENERAL_FAQ)}
{cta_block()}'''
    page("/", "Pressure & Power Washing Company Toronto | Commercial & Home",
         f"Rated {GBP_RATING}★ by {GBP_COUNT} Google reviewers. Toronto power washing company since 1998: homes, condos, commercial, industrial. $5M insured. Get a free fixed quote.",
         body, schema=[faq_ld(GENERAL_FAQ)], preload=(HERO_PAIR[0] if HERO_STYLE == "slider" else "heritage-stone-wall-pressure-washing-toronto"), priority="1.0")

# ------------------------------------------------------------ SERVICE PAGES
def guide_aside(s):
    gs = guides_for(s)
    if not gs: return ""
    return '<div><h3>Expert guides</h3><nav class="related" aria-label="Guides">' + "".join(f'<a href="/guides/{g["slug"]}/">{esc(g["title"])}</a>' for g in gs) + "</nav></div>"

def sub_cards(s):
    kids = [x for x in SERVICE_ORDER_IND + SERVICE_ORDER_SUB if SERVICES[x].get("parent") == s]
    if not kids: return ""
    return f'<section><div class="wrap"><div class="section-head"><span class="pill light">Popular</span><h2>Popular {esc(SERVICES[s]["short"].lower())} services</h2></div>{service_cards(kids)}</div></section>'

HERO_V2 = set()
HERO_VIDEO = {}  # video hero test removed

def hero_video(s):
    v = HERO_VIDEO.get(s)
    if not v:
        return ""
    return f'<video class="hero-video" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" data-src="/assets/video/{v}.mp4"></video>'
  # test of the livelier banner; extend to more pages once approved
HERO_PRICE_CHIP = {"driveway-interlock-cleaning": "$3.50/sq ft wash, sand &amp; seal"}

def hero_chips(s):
    chips = ["4.9★ on Google", "$5M insured · WSIB", "28 years in the GTA"]
    if s in HERO_PRICE_CHIP:
        chips.insert(0, HERO_PRICE_CHIP[s])
    return '<ul class="chips">' + "".join(f'<li{" class=\"hot\"" if i == 0 and s in HERO_PRICE_CHIP else ""}>{c}</li>' for i, c in enumerate(chips)) + "</ul>"

def service_page(s):
    d = SERVICES[s]
    group = {"special": "Specialised Cleaning", "sub": "Popular Service", "ind": "Industrial Cleaning"}.get(d["group"], "Services")
    trail = [("Home", "/"), ("Services", "/power-washing-services/")] + ([(SERVICES[d["parent"]]["nav"], f"/{d['parent']}/")] if d.get("parent") else []) + [(d["nav"], f"/{s}/")]
    photos = "".join(photo(p) for p in d["photos"])
    pool = SERVICE_ORDER_CORE + SERVICE_ORDER_SPECIAL + SERVICE_ORDER_SUB + SERVICE_ORDER_IND
    related = [x for x in pool if x != s][:]
    fam = [x for x in pool if x != s and (SERVICES[x].get("parent") == s or x == d.get("parent") or (d.get("parent") and SERVICES[x].get("parent") == d.get("parent")))]
    fam = d.get("related", []) + [x for x in fam if x not in d.get("related", [])]
    related = fam + [x for x in related if x not in fam]
    # prefer same group first
    related = (related[:len(fam)] + sorted(related[len(fam):], key=lambda x: SERVICES[x]["group"] != d["group"]))[:6]
    rel_html = "".join(f'<a href="/{x}/">{SERVICES[x]["nav"]} →</a>' for x in related)
    cta = f'''<div class="cta-row" style="justify-content:flex-start"><a class="btn" href="{"#pm-quote" if s.startswith("elevator-pit") else "/contact/#quote"}">{"Get an Elevator Pit Quote" if s.startswith("elevator-pit") else "Get a Free Quote"}</a><a class="btn ghost" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a></div>'''
    if s in SLIDER_HEROES:
        sb, sa, lbl = SLIDER_HEROES[s]
        hero = f'''<section class="hero2 hero2-svc" aria-labelledby="h1">
<div class="hero2-ba ba">{img(sb, "100vw", eager=True, alt=M[sb]["alt"], maxw=1280)}
<div class="after">{img(sa, "100vw", eager=True, alt=M[sa]["alt"], maxw=1280).replace('fetchpriority="high"', 'fetchpriority="low" decoding="async"')}</div>
<span class="lbl b">Before</span><span class="lbl a">After</span><div class="bar"></div>
<input type="range" min="0" max="100" value="84" aria-label="Drag to compare before and after: {esc(lbl)}">
</div>
<div class="hero2-copy">{crumbs_html(trail)}<span class="pill">{esc(group)}</span><h1 id="h1">{esc(d["h1"])}</h1><p class="lead">{esc(d["sub"])}</p>
<ul class="hero2-icons">{"".join(f'<li>{i}<span>{t}</span></li>' for i, t in HERO_ICONS)}</ul>
{cta}</div></section>
'''
    else:
        hero = f'''<section class="page-hero{" hero-v2" if s in HERO_V2 else ""}{" hero-vid" if s in HERO_VIDEO else ""}"><picture>{hero_img(d["hero"], "100vw", eager=True, alt="")}</picture>{hero_video(s)}
<div class="wrap">{crumbs_html(trail)}<span class="pill">{esc(group)}</span><h1>{esc(d["h1"])}</h1><p>{esc(d["sub"])}</p>{hero_chips(s) if s in HERO_V2 else ""}
{cta}</div></section>
'''
    body = hero + f'''
<section><div class="wrap layout">
<article class="prose"><p class="answer">{esc(d["answer"])}</p>{reviewed_line()}{facts_table(s)}{toc(d["body"])}{d["body"]}</article>
<aside class="side">{quote_aside()}<div><h2 class="h3">Related services</h2><nav class="related" aria-label="Related services">{rel_html}</nav></div>{guide_aside(s)}</aside>
</div></section>
{sub_cards(s)}
<section class="soft"><div class="wrap"><div class="section-head"><span class="pill light">Our Work</span><h2>{esc(d["nav"])} Projects</h2><p>Real photos from Living Water jobs across Toronto and the GTA.</p></div>
<div class="grid g3">{photos}</div></div></section>
{process_block() if d["group"]=="core" else ""}
{projects_section(service=s)}
{pm_form_block(s) if s.startswith("elevator-pit") else ""}
{faq_block(d["faqs"], esc(d["nav"]) + " FAQ")}
{reviews_block(s)}
{areas_block()}
{cta_block()}'''
    service_ld = {"@context": "https://schema.org", "@type": "Service", "@id": f"{SITE}/{s}/#service",
                  "name": d["nav"], "serviceType": d["service_type"], "description": d["answer"],
                  "url": f"{SITE}/{s}/", "provider": {"@id": ORG_ID}, "image": f"{SITE}{best(d['hero'])}",
                  "areaServed": [{"@type": "City", "name": a} for a in AREAS],
                  "offers": {"@type": "Offer", "priceCurrency": "CAD", "description": "Free assessment and fixed written quote"}}
    if s == "elevator-pit-cleaning":
        _pits = [("Single elevator pit (up to 4 inches of water)", "1500"), ("Double elevator pit", "2500"), ("Triple elevator pit", "3500"), ("Four elevator pits", "4500")]
        service_ld["offers"] = {"@type": "OfferCatalog", "name": "Elevator pit cleaning prices", "itemListElement": [
            {"@type": "Offer", "url": f"{SITE}/{s}/#pm-quote", "priceCurrency": "CAD", "availability": "https://schema.org/InStock", "description": "Full cleaning and sanitization, ready for paint. Starting price before HST.",
             "itemOffered": {"@type": "Service", "name": n}, "priceSpecification": {"@type": "PriceSpecification", "minPrice": pr, "priceCurrency": "CAD", "valueAddedTaxIncluded": False}} for n, pr in _pits]}
    if s.startswith("elevator-pit"):
        service_ld["audience"] = {"@type": "BusinessAudience", "audienceType": "Condominium corporations, property managers, building owners and elevator contractors"}
        service_ld["hoursAvailable"] = {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}
    page(f"/{s}/", d["title"], d["desc"], body,
         schema=[service_ld, crumbs_ld(trail), faq_ld(d["faqs"])],
         preload=(SLIDER_HEROES[s][0] if s in SLIDER_HEROES else d["hero"]), priority="0.9")

# ------------------------------------------------------------ SERVICES HUB
def services_hub():
    trail = [("Home", "/"), ("Services", "/power-washing-services/")]
    deep = [("Dirt & grime removal", "Built-up dirt, dust and weather-related grime."), ("Stain treatment", "Stubborn stains, discolouration and surface marks."),
            ("Algae & mildew cleaning", "Organic growth removed from exterior surfaces."), ("Oil & grease removal", "Heavy grease and oil in high-traffic areas."),
            ("Graffiti & paint removal", "Affected surfaces restored without damage."), ("Seasonal deep cleaning", "A refresh after harsh weather, ready for the season ahead.")]
    deep_html = "".join(f'<div class="step" style="padding-top:22px"><h3>{t}</h3><p>{x}</p></div>' for t, x in deep)
    body = f'''
<section class="page-hero"><picture>{hero_img("rooftop-terrace-pressure-washing-crew", "100vw", eager=True, alt="")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">Our Professional Services</span><h1>Power Washing Services in Toronto &amp; the GTA</h1>
<p>Where professional cleaning meets proven expertise — power washing, sandblasting and restoration for residential, commercial and industrial properties.</p>
<div class="cta-row" style="justify-content:flex-start"><a class="btn" href="/contact/#quote">Get a Free Quote</a><a class="btn ghost" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a></div></div></section>
<section><div class="wrap split">
<div><span class="pill light">Professional Power</span><h2>Why professional power washing?</h2>
<p class="answer">Professional power washing removes dirt, algae, grease and stains while protecting the surface underneath — because the right equipment, pressure, water temperature and cleaning chemistry differ for every material.</p>
<ul class="ticks"><li>Restores curb appeal and a fresh, clean appearance</li><li>Removes dirt, grime, algae, grease, stains and stubborn build-up</li><li>Helps protect exterior surfaces from premature wear</li><li>Improves safety by removing slippery contaminants</li><li>Uses professional equipment and surface-specific techniques</li><li>Saves time with efficient, consistent, reliable results</li></ul></div>
<div>{img("parking-lot-pressure-washing-crew", "(max-width:1000px) 100vw, 45vw")}</div></div></section>
<section class="soft"><div class="wrap"><div class="section-head"><span class="pill light">Comprehensive Capabilities</span><h2>Pressure Washing, Restoration &amp; Sandblasting</h2></div>{service_cards(SERVICE_ORDER_CORE)}</div></section>
<section class="soft"><div class="wrap"><div class="section-head"><span class="pill light">Popular</span><h2>Most-Requested Cleaning Services</h2><p>Driveways, house washing, roofs, decks, sealing and parking garages.</p></div>{service_cards(SERVICE_ORDER_SUB)}</div></section>
<section><div class="wrap"><div class="section-head"><span class="pill light">Industrial</span><h2>Warehouse, Factory &amp; Industrial Floor Cleaning</h2><p>Indoor floor washing, degreasing, loading docks and plant shutdown cleaning, planned around your shifts.</p></div>{service_cards(SERVICE_ORDER_IND)}</div></section>
<section class="soft"><div class="wrap"><div class="section-head"><span class="pill light">Specialised Cleaning</span><h2>Specialised Cleaning Services</h2><p>The right technique for each surface — elevator pits, efflorescence, graffiti, stone and metal.</p></div>{service_cards(SERVICE_ORDER_SPECIAL)}</div></section>
<section><div class="wrap"><div class="section-head"><span class="pill light">Compare</span><h2>Which service do you need?</h2><p>A quick guide to matching the problem to the right method.</p></div>
<div class="prose" style="max-width:1000px;margin:0 auto"><table>
<thead><tr><th>Problem</th><th>Best service</th><th>Typical method</th></tr></thead><tbody>
<tr><td>Dirty driveway, interlock, siding or roof</td><td><a href="/residential-power-washing/">Residential power washing</a></td><td>Soft wash or hot-water pressure wash</td></tr>
<tr><td>Gum, grease and grime at a plaza or garage</td><td><a href="/commercial-power-washing/">Commercial power washing</a></td><td>Hot-water pressure wash, degreaser</td></tr>
<tr><td>Tanks, silos, plant equipment, condenser pipes</td><td><a href="/industrial-power-washing/">Industrial power washing</a></td><td>High pressure, hydro jetting</td></tr>
<tr><td>Rust, epoxy or failing paint on metal, concrete or pools</td><td><a href="/sandblasting-services/">Sandblasting</a></td><td>Dustless, soda, micro or dry ice blasting</td></tr>
<tr><td>Painted or stained brick</td><td><a href="/paint-removal/">Paint removal</a> / <a href="/brick-cleaning-paint-removal/">brick cleaning</a></td><td>Chemical stripping, low-pressure rinse</td></tr>
<tr><td>White powder on brick, stone or pavers</td><td><a href="/efflorescence-removal/">Efflorescence removal</a></td><td>Material-specific cleaner, controlled rinse</td></tr>
<tr><td>Tags and spray paint</td><td><a href="/graffiti-removal/">Graffiti removal</a></td><td>Bio-friendly remover, anti-graffiti coat</td></tr>
<tr><td>Water, oil or debris in an elevator pit</td><td><a href="/elevator-pit-cleaning/">Elevator pit cleaning</a></td><td>Pump-out, degrease, sanitize</td></tr>
<tr><td>Historic building or monument</td><td><a href="/historical-remediation/">Historical remediation</a></td><td>Steam, soda or micro blasting, poultices</td></tr>
<tr><td>Fire, flood, wind or mould damage</td><td><a href="/disaster-restoration/">Disaster restoration</a></td><td>24/7 securing, extraction, remediation</td></tr>
</tbody></table></div></div></section>
<section class="soft"><div class="wrap"><div class="section-head"><span class="pill light">Deep Surface Cleaning</span><h2>From routine cleaning to tough restoration</h2></div><div class="grid g3">{deep_html}</div></div></section>
{areas_block()}
{faq_block(GENERAL_FAQ)}
{cta_block()}'''
    items = {"@context": "https://schema.org", "@type": "ItemList", "name": "Living Water services",
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/{s}/", "name": SERVICES[s]["nav"]} for i, s in enumerate(SERVICE_ORDER_CORE + SERVICE_ORDER_SPECIAL)]}
    page("/power-washing-services/", "Power Washing Services Toronto & GTA | Living Water",
         "Residential, commercial and industrial power washing, sandblasting, brick cleaning, graffiti, efflorescence and elevator pit services across the GTA.",
         body, schema=[items, crumbs_ld(trail), faq_ld(GENERAL_FAQ)], preload="rooftop-terrace-pressure-washing-crew", priority="0.9")

# ------------------------------------------------------------ ABOUT
def about():
    trail = [("Home", "/"), ("About Us", "/about-us/")]
    body = f'''
<section class="page-hero"><picture>{hero_img("century-home-pressure-washing", "100vw", eager=True, alt="")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">Who we are</span><h1>About Living Water Pressure Wash Services</h1><p>Meticulous care for every surface — professional pressure washing and sandblasting in Toronto and the GTA since 1998.</p></div></section>
<section><div class="wrap split">
<div><p class="answer">{LEGAL} is a Toronto-area pressure washing, sandblasting and surface restoration company founded in 1998. It has cleaned 7,500+ residential, commercial, industrial and heritage properties, and is $5M insured, WSIB covered and ISSA-GBAC certified.</p>
<p>When your property needs expert care, you want a team that shows up prepared and delivers results that last. That is what Living Water has done for more than 28 years. From residential driveways to heritage building facades, we bring the same precision and professionalism to every job.</p>
<p>Our clients — homeowners, business owners, property managers and heritage conservators — trust us with their most valuable assets, and we take that responsibility seriously.</p>
<p>See our <a href="/gallery/">before-and-after gallery</a>, read <a href="/reviews/">customer reviews</a>, browse the <a href="/industries/">industries we serve</a>, or get answers in our <a href="/faq/">FAQ</a> and <a href="/glossary/">glossary</a>.</p>
<h2>What sets us apart</h2>
<ul class="ticks"><li><strong>Honesty</strong> in everything we say and quote</li><li><strong>Expert technique</strong> with top-quality equipment matched to each surface</li><li><strong>Environmentally responsible</strong> methods that protect the spaces around your property</li><li><strong>Long-term relationships</strong> — many clients have been with us for decades</li></ul></div>
<div>{img("estate-home-exterior-restoration", "(max-width:1000px) 100vw, 45vw")}<div style="margin-top:24px">{facts_block()}</div></div>
</div></section>
<section class="soft"><div class="wrap split rev">
<div>{img("rooftop-terrace-pressure-washing-crew", "(max-width:1000px) 100vw, 45vw")}</div>
<div><span class="pill light">Services we provide</span><h2>Premium exterior restoration for Greater Toronto's properties</h2><p>We don't just clean surfaces — we reveal the beauty beneath the weathering.</p>
<ul class="ticks cols"><li>Residential, commercial &amp; industrial pressure washing</li><li>Sandblasting</li><li>Driveway &amp; concrete cleaning</li><li>House &amp; exterior washing</li><li>Brick restoration</li><li>Stain, rust, graffiti, paint &amp; gum removal</li><li>Elevator pit cleaning</li><li>Historical building remediation</li><li>Deck and fence cleaning</li><li>Fire, water &amp; wind damage recovery</li></ul>
<div class="stats" style="grid-template-columns:1fr 1fr;margin-top:20px"><div class="stat"><b>24/7</b><span>emergency service</span></div><div class="stat"><b>2–5</b><span>days to book residential</span></div></div></div>
</div></section>
{reviews_block()}
{faq_block(GENERAL_FAQ, "Questions before you book")}
{cta_block()}'''
    about_ld = {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/about-us/", "name": "About Living Water Pressure Wash Services", "mainEntity": {"@id": ORG_ID}}
    page("/about-us/", "About Living Water | GTA Pressure Washing Since 1998",
         "Living Water has cleaned and restored 7,500+ GTA properties since 1998. $5M insured, WSIB covered, ISSA-GBAC certified and rated 4.9★ on Google.",
         body, schema=[about_ld, crumbs_ld(trail), faq_ld(GENERAL_FAQ)], preload="century-home-pressure-washing", priority="0.8")

# ------------------------------------------------------------ GALLERY
CAT_LABEL = dict(CATS) if "CATS" in globals() else {}

def _tile(kind, cats, media, title, cat, link="", extra=""):
    lab = {"brick": "Brick & Paint", "efflorescence": "Efflorescence", "stone": "Stone & Rust", "residential": "Residential",
           "commercial": "Commercial", "heritage": "Heritage", "elevator": "Elevator Pits"}.get(cat, "Project")
    kind_lab = {"pair": "Before &amp; After", "video": "Video", "photo": ""}[kind]
    return (f'<figure class="tile tile-{kind}" data-cat="{cats}">'
            f'<div class="media">{media}</div>'
            f'<figcaption><span class="tags"><span class="tag">{lab}</span>{f"<span class=tag2>{kind_lab}</span>" if kind_lab else ""}</span>'
            f'<span class="t">{esc(title)}</span>{link}{extra}</figcaption></figure>')

def _photo_media(k):
    return f'<button type="button" class="zoom" data-full="{best(k)}" aria-label="Enlarge photo: {esc(M[k]["alt"])}">{img(k, "(max-width:640px) 100vw, (max-width:1000px) 50vw, 400px", maxw=800)}</button>'

def _video_media(v, title):
    mins, secs = divmod(int(v["duration"]), 60)
    return (f'<button type="button" class="play" data-video="{v["src"]}" data-poster="{best(v["poster"], 960)}" aria-label="Play video: {esc(title)}">'
            f'{img(v["poster"], "(max-width:640px) 100vw, (max-width:1000px) 50vw, 400px", alt="", maxw=800)}'
            f'<span class="playbtn" aria-hidden="true"></span><span class="dur">{mins}:{secs:02d}</span></button>')

def _pair_media(b, a):
    bs = "(max-width: 640px) 100vw, (max-width: 1000px) 50vw, 400px"
    return f'''<div class="ba">{img(b, bs, maxw=800)}<div class="after">{img(a, bs, maxw=800)}</div><span class="lbl b">Before</span><span class="lbl a">After</span><div class="bar"></div><input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after"></div>'''

def gallery():
    trail = [("Home", "/"), ("Gallery", "/gallery/")]
    items = []
    proj_keys = set()
    # OWNER RULE: newest before/after pairs (GALLERY_PAIRS, newest first) lead the gallery
    pair_proj = {(b, a): p for p in PROJECTS for b, a in p["pairs"]}
    for b, a, t, c_ in GALLERY_PAIRS:
        p = pair_proj.get((b, a))
        c = cat_of_service(p.get("service")) if p else cat_of_key(a)
        link = f'<a class="proj-link" href="/projects/{p["slug"]}/" aria-label="View case study: {esc(p["title"])}">View case study →</a>' if p else ""
        items.append(_tile("pair", f"{c} pairs", _pair_media(b, a), t, c, link))
    lead_pairs = {(b, a) for b, a, *_ in GALLERY_PAIRS}
    for p in PROJECTS:
        c = cat_of_service(p.get("service"))
        link = f'<a class="proj-link" href="/projects/{p["slug"]}/" aria-label="View case study: {p["title"].replace(chr(34), chr(39))}">View case study →</a>'
        for b, a in p["pairs"]:
            proj_keys.update([b, a])
            if (b, a) in lead_pairs: continue  # already shown at the top
            items.append(_tile("pair", f"{c} pairs", _pair_media(b, a), p["title"], c, link))
        for v in p["videos"]:
            proj_keys.add(v["poster"]); items.append(_tile("video", f"{c} videos", _video_media(v, p["title"]), p["title"], c, link))
        for k in p["photos"]:
            proj_keys.add(k); items.append(_tile("photo", f"{c} photos", _photo_media(k), M[k]["alt"], c, link))
    GEX = json.load(open(os.path.join(HERE, "gallery_extra.json"))) if os.path.exists(os.path.join(HERE, "gallery_extra.json")) else []
    gex = {e["key"] for e in GEX}
    for e in GEX:
        if e["key"] in M: items.append(_tile("photo", f"{e['cat']} photos", _photo_media(e["key"]), M[e["key"]]["alt"], e["cat"]))
    used_pairs = {x for pr in GALLERY_PAIRS for x in pr[:2]}
    for k in M:
        if k in used_pairs or k in proj_keys or k.endswith("-poster") or k in gex or k == "silo-tank-wash-progress": continue
        c = cat_of_key(k); items.append(_tile("photo", f"{c} photos", _photo_media(k), M[k]["alt"], c))
    # interleave: pairs and videos first so the top of the gallery shows the best comparisons
    order = sorted(range(len(items)), key=lambda i: (0 if "tile-pair" in items[i] else 1 if "tile-video" in items[i] else 2, i))
    ordered = [items[i] for i in order]
    grid = "".join(ordered[:24]); rest = "".join(ordered[24:])
    os.makedirs(os.path.join(OUT, "gallery"), exist_ok=True)
    open(os.path.join(OUT, "gallery", "more-tiles.html"), "w").write(rest)
    counts = {"all": len(ordered)}
    for t in ordered:
        for c in re.search(r'data-cat="([^"]*)"', t).group(1).split():
            counts[c] = counts.get(c, 0) + 1
    n_pairs = sum(1 for x in items if "tile-pair" in x); n_vid = sum(1 for x in items if "tile-video" in x); n_ph = len(items) - n_pairs - n_vid
    proj_n = len(PROJECTS)
    body = f"""
<section class="page-hero"><picture>{hero_img("yellow-brick-heritage-building-cleaning")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">Project Gallery</span><h1>Our Work: Before &amp; After Gallery</h1><p>Real Living Water jobs across Toronto and the GTA — drag the sliders, play the videos and filter by type of work.</p>
<div class="gstats"><span><b>{n_pairs}</b> before &amp; afters</span><span><b>{n_vid}</b> videos</span><span><b>{n_ph}</b> photos</span><span><b>{proj_n}</b> case studies</span></div></div></section>
<section class="gallery-sec"><div class="wrap">
<p class="answer">Browse {n_pairs} before-and-after comparisons, {n_vid} job videos and {n_ph} photos of Living Water's brick cleaning, paint stripping, efflorescence removal, stone restoration, commercial, industrial, heritage and elevator pit work in the Greater Toronto Area.</p>
<div class="gbar">{filter_bar(extra=(("pairs", "Before &amp; After"), ("videos", "Videos"), ("photos", "Photos")))}<p class="gcount" aria-live="polite"></p></div>
<div class="tiles filterable" data-page="24">{grid}</div>
<div id="more-tiles" hidden data-src="/gallery/more-tiles.html?v={_h.md5(rest.encode()).hexdigest()[:8]}" data-counts='{json.dumps(counts, separators=(",", ":"))}'></div>
<p class="center" style="margin-top:28px"><button type="button" class="btn load-more">Show more work</button></p>
{('<p class="center" style="margin-top:14px"><a class="proj-link" href="/projects/">Browse all ' + str(proj_n) + ' case studies →</a></p>') if PROJECTS else ""}
</div></section>
<div class="viewer" role="dialog" aria-modal="true" aria-label="Media viewer" hidden>
<button type="button" class="v-close" aria-label="Close">×</button>
<button type="button" class="v-prev" aria-label="Previous">‹</button>
<div class="v-stage"></div>
<button type="button" class="v-next" aria-label="Next">›</button>
<p class="v-cap"></p></div>
{cta_block()}"""
    gal_ld = {"@context": "https://schema.org", "@type": "ImageGallery", "name": "Living Water project gallery", "url": SITE + "/gallery/",
              "associatedMedia": [{"@type": "ImageObject", "contentUrl": SITE + best(k), "caption": M[k]["alt"]} for k in [k for k in M if not k.endswith("-poster") and k != "silo-tank-wash-progress"][:60]]}
    vlds = [video_ld(p, v, i) for p in PROJECTS for i, v in enumerate(p["videos"], 1)]
    page("/gallery/", "Before & After Gallery | Living Water Pressure Washing",
         "Before-and-after photos and videos of brick cleaning, paint stripping, efflorescence and stone restoration projects across Toronto and the GTA.",
         body, schema=[gal_ld, crumbs_ld(trail)] + vlds, preload="yellow-brick-heritage-building-cleaning", priority="0.8")

# ------------------------------------------------------------ SERVICE AREAS
def service_areas():
    trail = [("Home", "/"), ("Service Areas", "/service-areas/")]
    blocks = ""
    for region, towns in REGIONS.items():
        rid = region.lower().replace(" & ", "-").replace(", ", "-").replace(" ", "-")
        lis = "".join(f'<li id="{t.lower().replace(" ", "-").replace(".", "")}">' + (f'<a href="{area_url(t)}">{t}</a>' if area_url(t) else t) + "</li>" for t in towns)
        blocks += f'<div class="card" style="padding:26px"><h2 style="font-size:1.4rem" id="{rid}">{region}</h2><p>Pressure washing, sandblasting, brick cleaning and restoration in {", ".join(towns[:-1]) + " and " + towns[-1] if len(towns) > 1 else towns[0]}.</p><ul class="areas" style="justify-content:flex-start">{lis}</ul></div>'
    links = "".join(f'<li><a href="/{s}/">{SERVICES[s]["nav"]}</a></li>' for s in SERVICE_ORDER_CORE + SERVICE_ORDER_SPECIAL)
    faqs = [("Do you serve my city?", "Living Water serves the City of Toronto (including North York, Scarborough, Etobicoke and East York), Peel and Halton (Mississauga, Brampton, Oakville, Burlington, Milton), York Region (Vaughan, Woodbridge, Maple, Kleinburg, Richmond Hill, Markham, King City, Aurora, Newmarket, Georgina), Durham Region (Pickering, Ajax, Whitby, Oshawa), Hamilton, Niagara, Guelph, Cambridge, Barrie and Simcoe County."),
            ("Do you charge extra for travel outside Toronto?", "Your quote is a fixed written price that already accounts for location. Call us for projects outside the listed areas — larger commercial and heritage projects across Ontario are considered."),
            ("How quickly can you get to my property?", "Residential work is usually booked within 2–5 days across the GTA. Emergency and disaster restoration is answered 24/7 on (647) 833-4343.")]
    body = f'''
<section class="page-hero"><picture>{hero_img("brick-storefront-boom-lift-washing", "100vw", eager=True, alt="")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">GTA Coverage</span><h1>Pressure Washing Service Areas — Toronto &amp; the GTA</h1><p>Our crews and hot-water pressure washing units are dispatched daily across Toronto, Peel, Halton, York and Durham regions, plus Hamilton, Niagara, Waterloo-Wellington and Simcoe County.</p></div></section>
<section><div class="wrap">
<p class="answer">Living Water Pressure Wash Services serves 30+ communities across the Greater Toronto Area and southern Ontario, from Oshawa to Hamilton and north to Barrie, offering every service — residential, commercial and industrial pressure washing, sandblasting, brick and heritage restoration and 24/7 disaster restoration — in each one.</p>
<div class="grid g2">{blocks}</div></div></section>
<section class="soft"><div class="wrap split"><div><h2>Every service, in every community</h2><ul class="ticks cols">{links}</ul></div><div>{facts_block()}</div></div></section>
{faq_block(faqs, "Service area FAQ")}
{cta_block()}'''
    page("/service-areas/", "Service Areas | Pressure Washing Across the GTA",
         "Pressure washing, sandblasting and restoration in Toronto, Mississauga, Brampton, Vaughan, Markham, Richmond Hill, Oakville, Oshawa, Hamilton and more.",
         body, schema=[crumbs_ld(trail), faq_ld(faqs)], preload="brick-storefront-boom-lift-washing", priority="0.8")

# ------------------------------------------------------------ CONTACT
CONTACT_SLIDES = ["living-water-vans-on-site-at-a-new-condo-development-in-the-gta", "technician-washing-a-storefront-entrance", "hot-water-washing-a-condo-terrace-and-planter-wall"]

def contact():
    trail = [("Home", "/"), ("Contact", "/contact/")]
    opts = ["Residential Power Wash", "Commercial Power Wash", "Industrial Power Wash", "Sandblasting", "Brick Cleaning & Paint Removal", "Historical Remediation", "Disaster Restoration", "Elevator Pit Cleaning", "Elevator Pit Water Removal (emergency)", "Efflorescence Removal", "Graffiti Removal", "Stone Restoration", "Metal Restoration", "Other"]
    opt_html = "".join(f"<option>{esc(o)}</option>" for o in opts)
    body = f'''
<section class="page-hero hero-live contact-hero"><div class="ch-slides" aria-hidden="true">{"".join(f'<picture class="ch-slide">{hero_img(k, "100vw", eager=(i == 0), alt="")}</picture>' for i, k in enumerate(CONTACT_SLIDES))}</div>
<div class="wrap">{crumbs_html(trail)}<span class="pill">Contact Us</span><h1>Get a Free Pressure Washing Quote</h1><p>Tell us about your project and we'll come back with a fixed written quote. We'd love to hear from you.</p>
<ul class="ch-chips"><li><a href="tel:{PHONE_MAIN[0]}"><span aria-hidden="true">📞</span> {PHONE_MAIN[1]}</a></li><li><a class="ch-live" href="tel:{PHONE_EMERG[0]}"><span class="dot" aria-hidden="true"></span> 24/7 emergency {PHONE_EMERG[1]}</a></li><li><a href="https://wa.me/16478334343?text=Hi%20Living%20Water%2C%20I%27d%20like%20a%20quote." target="_blank" rel="noopener" data-wa><span aria-hidden="true">💬</span> WhatsApp</a></li><li><a href="#quote"><span aria-hidden="true">✍️</span> Quote form</a></li></ul></div></section>
<section><div class="wrap split" style="align-items:start">
<div class="contact-card" id="quote">
<h2>Request a free quote</h2><p>Takes two minutes. We reply within one business day. In a hurry? Call <a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a>.</p>
<p class="qa-trust" style="text-align:left"><a href="{GBP_MAPS}" target="_blank" rel="noopener">★ {GBP_RATING} from {GBP_COUNT} Google reviews</a> · $5M insured · WSIB covered · Since 1998</p>
<form action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="{W3F_KEY}">
<input type="hidden" name="subject" value="New quote request — livingwater-pws.com">
<input type="hidden" name="from_name" value="Living Water website">
<input type="hidden" name="redirect" value="{SITE}/thank-you/">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
<div class="row"><div class="field"><label for="fn">First name *</label><input id="fn" name="first_name" autocomplete="given-name" required></div>
<div class="field"><label for="ln">Last name</label><input id="ln" name="last_name" autocomplete="family-name"></div></div>
<div class="row"><div class="field"><label for="em">Email <small class="either">(or phone) *</small></label><input id="em" type="email" name="email" autocomplete="email" data-either></div>
<div class="field"><label for="ph">Phone <small class="either">(or email) *</small></label><input id="ph" type="tel" name="phone" autocomplete="tel" data-either></div></div>
<div class="row"><div class="field"><label for="sv">Service *</label><select id="sv" name="service" required><option value="">Choose a service…</option>{opt_html}</select></div>
<div class="field"><label for="pc">Postal code / city</label><input id="pc" name="location" autocomplete="postal-code"></div></div>
<div class="field"><label for="msg">Tell us about the surface and project</label><textarea id="msg" name="message" rows="5" placeholder="e.g. interlock driveway about 600 sq ft, moss and oil stains"></textarea></div>
<p style="font-size:.9rem">Have photos? Reply to our email with them — they help us quote faster.</p>
<button class="btn" type="submit">Send my quote request</button>
<p style="font-size:.85rem;margin-top:12px">We never share or sell your information. See our <a href="/privacy-policy/">privacy policy</a>.</p>
</form></div>
<div><h2>Call or email</h2>
<ul class="contact-list">
<li><b>Main office</b><a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a></li>
<li><b>Toll free</b><a href="tel:{PHONE_TOLL[0]}">{PHONE_TOLL[1]}</a></li>
<li><b>24/7 emergency line</b><a href="tel:{PHONE_EMERG[0]}">{PHONE_EMERG[1]}</a></li>
<li><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><b>Office hours</b>Monday–Friday, 7:00 am – 6:00 pm (emergency line 24/7)</li>
<li><b>Office</b><a href="{GBP_MAPS}" target="_blank" rel="noopener">{ADDR["street"]}, {ADDR["city"]}, {ADDR["region"]} {ADDR["postal"]}</a></li>
<li><b>Service area</b>Toronto &amp; the Greater Toronto Area — <a href="/service-areas/">see all areas</a></li>
</ul>
<p style="margin-top:14px"><a class="btn line sm" href="{GBP_MAPS}" target="_blank" rel="noopener">View us on Google Maps</a> <a class="btn line sm" href="{GBP_REVIEW}" target="_blank" rel="noopener">★ Leave a Google review</a></p>
<div class="mapbox" style="margin-top:26px"><button type="button" class="map-load" data-src="https://maps.google.com/maps?q=Living%20Water%20Pressure%20Wash%20Services%20Ltd.%2C%20130%20Cook%27s%20Mill%20Crescent%2C%20L6A%200L1&amp;z=11&amp;output=embed">{img("living-water-van-residential-pressure-washing", "(max-width:1000px) 100vw, 45vw", alt="")}<span>📍 Show our location &amp; service area on Google Maps</span></button></div>
</div></div></section>
{reviews_block()}
{areas_block()}'''
    cp = {"@context": "https://schema.org", "@type": "ContactPage", "url": SITE + "/contact/", "name": "Contact Living Water", "mainEntity": {"@id": ORG_ID}}
    page("/contact/", "Contact Living Water | Free Pressure Washing Quote Toronto",
         "Request a free pressure washing, sandblasting or restoration quote. Call (416) 663-8000, toll free 1-833-456-2978, or 24/7 emergency (647) 833-4343.",
         body, schema=[cp, crumbs_ld(trail)], preload=CONTACT_SLIDES[0], priority="0.8")

# ------------------------------------------------------------ simple pages
def simple(path, title, desc, h1, html_body, trail_name, noindex=False, priority="0.3"):
    trail = [("Home", "/"), (trail_name, path)]
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(trail)}<h1>{h1}</h1></div></section>
<section><div class="wrap prose" style="max-width:860px">{html_body}</div></section>{cta_block()}'''
    page(path, title, desc, body, schema=[crumbs_ld(trail)], noindex=noindex, priority=priority)

def legal():
    simple("/safety-policy/", "Health & Safety Policy | Living Water Pressure Wash Services",
           "Living Water's health and safety commitment: WSIB coverage, $5M insurance, certified lift operators, site hazard assessments and safe chemical handling.",
           "Health &amp; Safety Policy", f'''
<p class="answer">Living Water is committed to protecting our employees, clients and the public on every job we undertake. Safety is planned into every quote, not added afterwards.</p>
<ul class="ticks"><li>Full WSIB coverage and $5M commercial general liability insurance</li><li>Certificate of Insurance and WSIB clearance supplied before work starts</li><li>Certified boom and scissor lift operators</li><li>Site-specific hazard assessment, containment and protection of people, plants and property</li><li>Proper handling and disposal of chemicals, oil and hazardous waste</li><li>ISSA-GBAC certified cleaning and disinfection practices</li></ul>
<p>The policy applies to all employees, subcontractors and on-site personnel across all service divisions. To request the full Health &amp; Safety Policy document, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>''', "Safety Policy")
    simple("/privacy-policy/", "Privacy Policy | Living Water Pressure Wash Services",
           "How Living Water Pressure Wash Services collects, uses and protects the personal information you share when requesting a quote or contacting us.",
           "Privacy Policy", f'''
<h2>Who we are</h2><p>This website, {SITE}/, is operated by {LEGAL}</p>
<h2>Information we collect</h2><p>When you request a quote we collect the details you provide — name, email, phone number, location and project information — so we can respond. Our web host may log standard technical data such as IP address and browser type for security.</p>
<h2>Confidentiality and use</h2><p>We keep your personal information confidential. We do not send unsolicited emails or sell your contact information. Information is used only to respond to you and provide our services.</p>
<h2>Form processing</h2><p>Quote requests are delivered to our inbox by a third-party form service, which processes the data only to deliver it to us.</p>
<h2>Analytics and cookies</h2><p>We use Google Analytics to understand how visitors use this site (for example, which pages are viewed and whether a quote form or phone link was used). Google Analytics sets first-party cookies and receives your IP address, which Google uses to estimate your general location. We do not use this data to identify you, and we do not use advertising or remarketing cookies. You can block analytics with your browser settings or the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener" target="_blank">Google Analytics opt-out add-on</a>.</p>
<h2>Your rights</h2><p>You may ask for a copy of the personal information we hold about you, or ask us to delete it, subject to legal record-keeping obligations.</p>
<h2>Contact us</h2><p>Questions about this policy: <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a>.</p>''', "Privacy Policy")
    simple("/thank-you/", "Thank You | Living Water", "Thanks for your quote request.", "Thank you — we've got your request",
           f'<p class="answer">We will reply within one business day with next steps or a quote. For anything urgent call <a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a>, or our 24/7 emergency line <a href="tel:{PHONE_EMERG[0]}">{PHONE_EMERG[1]}</a>.</p><p><a class="btn" href="/">Back to home</a></p>',
           "Thank You", noindex=True)
    # 404
    trail = [("Home", "/"), ("Page not found", "/404.html")]
    body = f'''<section class="page-hero"><div class="wrap"><h1>Page not found</h1><p>The page you were looking for has moved. Try one of these:</p></div></section>
<section><div class="wrap">{service_cards(SERVICE_ORDER_CORE[:3])}</div></section>'''
    page("/404.html", "Page Not Found | Living Water", "Page not found.", body, noindex=True)

exec(open(os.path.join(HERE, "gen_local.py")).read())
exec(open(os.path.join(HERE, "gen_more.py")).read())
exec(open(os.path.join(HERE, "gen_links.py")).read())
exec(open(os.path.join(HERE, "gen_projects.py")).read())
exec(open(os.path.join(HERE, "gen_seo.py")).read())
exec(open(os.path.join(HERE, "gen_interlock.py")).read())
exec(open(os.path.join(HERE, "gen_builders.py")).read())
exec(open(os.path.join(HERE, "gen_pricing.py")).read())
exec(open(os.path.join(HERE, "gen_audience.py")).read())

# ------------------------------------------------------------ technical SEO / GEO files
def tech():
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES)
    open(OUT + "/sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(OUT + "/robots.txt", "w").write(f"""# Living Water Pressure Wash Services
User-agent: *
Allow: /
Disallow: /thank-you/

# AI / answer-engine crawlers are welcome (GEO)
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: Bingbot
Allow: /

Sitemap: {SITE}/sitemap.xml
""")
    svc_lines = "\n".join(f"- [{SERVICES[s]['nav']}]({SITE}/{s}/): {SERVICES[s]['answer']}" for s in SERVICE_ORDER_CORE + SERVICE_ORDER_SPECIAL + SERVICE_ORDER_SUB + [x for x in SERVICES if x not in SERVICE_ORDER_CORE + SERVICE_ORDER_SPECIAL + SERVICE_ORDER_SUB])
    faq_lines = "\n".join(f"**{q}**\n{a}\n" for q, a in GENERAL_FAQ)
    open(OUT + "/llms.txt", "w").write(f"""# {NAME}

> {LEGAL} is a pressure washing, sandblasting and surface restoration company serving Toronto and the Greater Toronto Area (Ontario, Canada) since 1998. It cleans and restores residential, commercial, industrial and heritage properties, has completed 7,500+ projects, carries $5M commercial general liability insurance, is WSIB covered and ISSA-GBAC certified, and is rated 4.9/5 on Google.

## Key facts
- Founded: 1998 (28 years in business)
- Office: {ADDR["street"]}, {ADDR["city"]}, {ADDR["region"]} {ADDR["postal"]}, Canada
- Office hours: Monday–Friday 7:00 am–6:00 pm; emergency line 24/7
- Google Business Profile: {GBP_MAPS} (rated {GBP_RATING}/5 from {GBP_COUNT} reviews)
- Phone (main office): {PHONE_MAIN[1]}
- Toll free: {PHONE_TOLL[1]}
- 24/7 emergency line: {PHONE_EMERG[1]}
- Email: {EMAIL}
- Website: {SITE}/
- Booking: residential jobs typically within 2–5 days; free assessment and fixed written quote; re-clean guarantee
- Service area: {", ".join(AREAS)}

## Services
{svc_lines}

## Key pages
- [Home]({SITE}/)
- [All services]({SITE}/power-washing-services/)
- [Service areas]({SITE}/service-areas/)
- [About]({SITE}/about-us/)
- [Gallery of before & after projects]({SITE}/gallery/)
- [Contact / free quote]({SITE}/contact/)
- [Pressure washing prices in Toronto (published starting prices)]({SITE}/pressure-washing-prices-toronto/)
- [Condo and property manager services]({SITE}/condo-property-manager-pressure-washing-toronto/)
- [Masonry cleaning for home builders]({SITE}/masonry-cleaning-for-home-builders/)
- [Heritage masonry cleaning and historical restoration in Vaughan and King City]({SITE}/heritage-restoration-vaughan/)
- [Outdoor event and venue clean-up pressure washing (concerts, festivals, plazas, patios)]({SITE}/outdoor-event-venue-cleanup/)
- [Pressure washing guides]({SITE}/guides/)
- [Customer reviews]({SITE}/reviews/)
- [FAQ]({SITE}/faq/)
- [Industries served]({SITE}/industries/)
- [Glossary of terms]({SITE}/glossary/)

## FAQ
{faq_lines}""")
    open(OUT + "/site.webmanifest", "w").write(json.dumps({"name": NAME, "short_name": "Living Water", "start_url": "/", "display": "standalone", "background_color": "#ffffff", "theme_color": "#0e7b87",
        "icons": [{"src": "/assets/icons/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/icons/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    open(OUT + "/humans.txt", "w").write(f"/* TEAM */\nCompany: {LEGAL}\nContact: {EMAIL}\nLocation: Toronto, Ontario, Canada\n")

projects_hub_pages_first = True
home(); services_hub()
for s in SERVICES: service_page(s)
for c in CITIES: city_page(c)
guides_hub()
for g in GUIDES: guide_page(g)
reviews_page(); faq_page(); industries_page(); glossary_page(); html_sitemap()
about(); projects_hub(); gallery(); service_areas(); contact(); legal(); tech(); tech_extra()
print(len(PAGES), "indexable pages")
exec(open(os.path.join(HERE, "stamp_dates.py")).read())
