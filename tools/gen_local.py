# City landing pages + guides. Executed inside gen.py's namespace.

def city_links(exclude=None):
    return "".join(f'<li><a href="/pressure-washing-{c["slug"]}/">{c["name"]}</a></li>' for c in CITIES if c["slug"] != exclude)


def city_page(c):
    path = f"/pressure-washing-{c['slug']}/"
    name = c["name"]
    trail = [("Home", "/"), ("Service Areas", "/service-areas/"), (name, path)]
    hoods = "".join(f"<li>{h}</li>" for h in c["hoods"])
    near = [CITY[n] for n in c["nearby"] if n in CITY]
    near_html = "".join(f'<a href="/pressure-washing-{n["slug"]}/">Pressure washing in {n["name"]} →</a>' for n in near)
    keys = []
    for k in [c["hero"]] + [SERVICES[x]["card"] for x in c["services"]]:
        if k not in keys:
            keys.append(k)
    photos = "".join(photo(k) for k in keys[:6])
    faqs = [
        (f"Do you offer pressure washing in {name}?",
         f"Yes. Living Water provides residential, commercial and industrial pressure washing, sandblasting, brick and stone cleaning, efflorescence and graffiti removal, and 24/7 disaster restoration throughout {name}, including {', '.join(c['hoods'][:5])}."),
        (f"How quickly can you book a job in {name}?",
         f"Residential pressure washing in {name} is usually booked within 2–5 days, with same-week service standard. Commercial and emergency clients can call our 24/7 line at {PHONE_EMERG[1]}."),
        (f"Do you charge for quotes in {name}?",
         "No. Assessments are free and you receive a fixed written quote — with our Certificate of Insurance and WSIB clearance — before any work starts."),
        (f"How much does pressure washing cost in {name}?",
         f"Pricing in {name} depends on the surface, area, access and how soiled it is, so we give a free fixed written quote before work starts. Published starting prices: interlock wash, sand and seal at $3.50 per sq ft, and elevator pit cleaning from $1,500 per pit, both before HST."),
        (f"Which services are most requested in {name}?",
         "Most requested here: " + ", ".join(SERVICES[x]["nav"] for x in c["services"][:4]) + "."),
    ] + c.get("faqs", [])
    intro = "".join(f"<p>{esc(p)}</p>" for p in c["intro"])
    body = f"""
<section class="page-hero"><picture>{hero_img(c["hero"], "100vw", eager=True, alt="")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">{esc(c["region"])}</span><h1>Pressure Washing &amp; Restoration in {esc(name)}</h1>
<p>Residential, commercial and industrial pressure washing, sandblasting, brick and stone restoration in {esc(name)} — $5M insured, WSIB covered, rated 4.9★ on Google, serving the GTA since 1998.</p>
<div class="cta-row" style="justify-content:flex-start"><a class="btn" href="/contact/#quote">Get a Free Quote</a><a class="btn ghost" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a></div></div></section>
<section><div class="wrap layout">
<article class="prose"><p class="answer">Living Water Pressure Wash Services provides professional pressure washing, soft washing, sandblasting, brick and stone cleaning, efflorescence and graffiti removal, and 24/7 disaster restoration in {esc(name)}, Ontario. Call {PHONE_MAIN[1]} for a free, fixed written quote.</p>
{reviewed_line()}
{intro}
<h2>Local considerations in {esc(name)}</h2><ul class="ticks">{"".join(f"<li>{esc(x)}</li>" for x in LOCAL.get(c["slug"], []))}</ul>{c.get("extra", "")}
<p>Wondering about cost? See our <a href="/pressure-washing-prices-toronto/">pressure washing prices</a> or try the <a href="/interlock-cleaning-sealing-cost-calculator/">interlock cost calculator</a>.</p>
<h2>Neighbourhoods we serve in {esc(name)}</h2><ul class="areas" style="justify-content:flex-start">{hoods}</ul>
<h2>Why {esc(name)} property owners choose Living Water</h2>
<ul class="ticks"><li>28 years of experience and 7,500+ properties cleaned across the GTA</li><li>Surface-specific methods — soft wash, hot-water pressure, steam and media blasting</li><li>$5M liability insurance, WSIB coverage and ISSA-GBAC certification</li><li>Fixed written quotes, before-and-after photos and a free re-clean guarantee</li><li>24/7 emergency line for commercial, industrial and disaster restoration</li></ul>
</article>
<aside class="side">{quote_aside()}<div><h3>Nearby areas</h3><nav class="related" aria-label="Nearby areas">{near_html}<a href="/service-areas/">All service areas →</a></nav></div></aside>
</div></section>
<section class="soft"><div class="wrap"><div class="section-head"><span class="pill light">Services in {esc(name)}</span><h2>Pressure washing services in {esc(name)}</h2><p>The pressure washing services {esc(name)} clients book most often. Every job gets a free, fixed written quote from our team.</p></div>{service_cards(c["services"])}</div></section>
<section><div class="wrap"><div class="section-head"><span class="pill light">Our Work</span><h2>Recent Living Water projects</h2><p>Real photos from Living Water jobs across Toronto and the GTA.</p></div><div class="grid g3">{photos}</div></div></section>
{projects_section(location=name.split(" & ")[0])}
{faq_block(faqs, "Pressure washing in " + esc(name) + ": FAQ")}
{cta_block()}"""
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + path + "#service",
              "name": f"Pressure washing and restoration in {name}", "serviceType": "Pressure washing",
              "provider": {"@id": ORG_ID},
              "areaServed": {"@type": "City", "name": name, "containedInPlace": {"@type": "AdministrativeArea", "name": c["region"] + ", Ontario"}},
              "hasOfferCatalog": {"@type": "OfferCatalog", "name": f"Services in {name}",
                                  "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": SERVICES[x]["nav"], "url": f"{SITE}/{x}/"}} for x in c["services"]]}}
    title = f"Pressure & Power Washing {name} | Living Water" if name != "Toronto" else f"Pressure Washing {name} | Sandblasting & Restoration"
    if len(title) > 60:
        title = f"Pressure & Power Washing {name}"
    if len(title) > 60:
        title = f"Pressure Washing {name} | Living Water"
    if len(title) > 60:
        title = f"Pressure Washing {name}"
    desc = f"Pressure washing, sandblasting, brick & stone cleaning in {name}. Since 1998, $5M insured, 4.9★ Google. Free fixed quotes: {PHONE_MAIN[1]}."
    if len(desc) > 158:
        desc = f"Pressure washing, sandblasting and brick & stone cleaning in {name}. Since 1998, $5M insured, 4.9★ on Google. Free quotes."
    title = c.get("title", title)
    desc = c.get("desc", desc)
    page(path, title, desc, body, schema=[svc_ld, crumbs_ld(trail), faq_ld(faqs)], preload=c["hero"], priority="0.8", crumbs=True)



_GD_PATH = os.path.join(HERE, "guide_dates.json")
GUIDE_DATES = json.load(open(_GD_PATH)) if os.path.exists(_GD_PATH) else {}
GUIDE_CATS = [("homeowners", "Homeowners"), ("condo-commercial", "Condo & Commercial"), ("masonry", "Masonry & Restoration"),
              ("industrial", "Industrial & Equipment"), ("methods", "Methods & Seasons"), ("costs", "Costs & Hiring")]
GUIDE_CAT = {
    "interlock-cleaning-and-resanding": "homeowners", "interlock-paver-sealing-guide": "homeowners", "fix-sunken-interlock-pavers": "homeowners", "roof-moss-removal-ontario": "homeowners",
    "pressure-washing-before-selling-your-home": "homeowners", "remove-oil-and-rust-stains-from-concrete": "homeowners", "remove-road-salt-stains-concrete-interlock": "homeowners", "remove-tire-marks-from-concrete": "homeowners", "hot-water-vs-cold-water-pressure-washing": "methods",
    "spring-pressure-washing-checklist-toronto": "homeowners", "pool-shell-sandblasting-and-prep": "homeowners",
    "condo-parking-garage-cleaning-guide": "condo-commercial", "flooded-parking-garage-cleanup": "condo-commercial", "parking-garage-stalactite-removal": "condo-commercial", "anti-graffiti-coating-guide": "condo-commercial", "elevator-pit-cleaning-guide": "condo-commercial",
    "winter-elevator-pit-checklist": "condo-commercial", "graffiti-removal-guide": "condo-commercial",
    "cleaning-heritage-brick-and-stone-toronto": "masonry", "how-to-remove-efflorescence": "masonry", "is-sandblasting-safe-for-brick": "masonry",
    "remove-paint-from-brick": "masonry", "how-to-clean-interior-brick": "masonry", "lead-paint-on-old-brick": "masonry", "how-to-remove-paint-and-epoxy-from-concrete": "masonry", "remove-mortar-smears-from-brick": "masonry", "post-construction-exterior-cleaning-checklist": "condo-commercial", "remove-algae-moss-from-brick": "masonry", "sandblasting-vs-soda-vs-dry-ice-blasting": "masonry", "fire-smoke-damage-first-steps": "masonry", "burst-pipe-water-damage-first-steps": "masonry", "storm-wind-damage-first-steps": "masonry", "graffiti-removal-in-winter": "condo-commercial", "rusty-metal-railings-rust-removal": "masonry", "how-to-clean-limestone-and-natural-stone": "masonry",
    "soft-washing-vs-pressure-washing": "methods", "power-washing-vs-pressure-washing": "methods", "winter-pressure-washing-ontario": "methods",
    "how-often-to-pressure-wash-ontario": "methods", "can-pressure-washing-damage-surfaces": "methods",
    "pressure-washing-cost-factors": "costs",
    "hydro-jetting-vs-pressure-washing": "industrial", "heavy-equipment-degreasing-guide": "industrial", "warehouse-floor-loading-dock-pressure-washing": "industrial", "plant-shutdown-cleaning-checklist": "industrial", "silo-and-storage-tank-cleaning": "industrial", "how-to-clean-a-bunded-wall": "industrial", "how-to-clean-a-dumpster-pad": "condo-commercial", "how-to-clean-vinyl-siding": "homeowners", "how-to-clean-a-fence": "homeowners", "how-to-clean-stucco": "homeowners",
    "commercial-pressure-washing-guide-property-managers": "condo-commercial", "school-pressure-washing-planning-guide": "condo-commercial", "parking-lot-pressure-washing-guide": "condo-commercial", "building-facade-cleaning-planning-guide": "condo-commercial", "gum-removal-sidewalks-storefronts": "condo-commercial", "how-to-clean-commercial-signs": "condo-commercial",
    "deck-cleaning-before-staining-ontario": "homeowners", "patio-paver-pressure-washing-guide": "homeowners", "hiring-a-pressure-washing-contractor": "costs", "how-to-choose-a-pressure-washing-company-toronto": "costs",
}

def guide_date(slug):
    d = GUIDE_DATES.get(slug)
    if not d:
        d = TODAY; GUIDE_DATES[slug] = d
        json.dump(GUIDE_DATES, open(_GD_PATH, "w"), indent=1, sort_keys=True)
    return d

def nice_date(d):
    y, m, dd = map(int, d.split("-"))
    return datetime.date(y, m, dd).strftime("%b %-d, %Y")

def read_mins(g):
    import re as _r
    words = len(_r.sub(r"<[^>]+>", " ", g["body"] + " " + g["answer"] + " " + " ".join(q + " " + a for q, a in g["faqs"])).split())
    return max(2, round(words / 200))

def guide_page(g):
    path = f"/guides/{g['slug']}/"
    short = g["title"].split(":")[0].split("?")[0] + ("?" if "?" in g["title"].split(":")[0] else "")
    trail = [("Home", "/"), ("Guides", "/guides/"), (short, path)]
    rel = "".join(f'<a href="/{x}/">{SERVICES[x]["nav"]} →</a>' for x in g["related"])
    other = "".join(f'<a href="/guides/{o["slug"]}/">{esc(o["title"])}</a>' for o in GUIDES if o["slug"] != g["slug"])
    updated = datetime.date.today().strftime("%B %Y")
    body = f"""
<section class="page-hero"><picture>{hero_img(g["hero"], "100vw", eager=True, alt="")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">Expert Guide</span><h1>{esc(g["title"])}</h1>
<p>By the Living Water team · 28 years cleaning and restoring GTA properties · Published <time datetime="{guide_date(g["slug"])}">{nice_date(guide_date(g["slug"]))}</time> · Updated {updated} · {read_mins(g)} min read</p></div></section>
<section><div class="wrap layout">
<article class="prose"><p class="answer"><strong>Short answer:</strong> {esc(g["answer"])}</p>{toc(g["body"])}{g["body"]}
<h2>Need help with your property?</h2><p>Living Water has cleaned and restored 7,500+ properties across Toronto and the GTA since 1998. Call <a href="tel:{PHONE_MAIN[0]}">{PHONE_MAIN[1]}</a> or <a href="/contact/#quote">request a free quote</a>.</p></article>
<aside class="side">{quote_aside()}<div><h3>Related services</h3><nav class="related" aria-label="Related services">{rel}</nav></div><div><h3>More guides</h3><nav class="related" aria-label="More guides">{other}</nav></div><div><h3>Resources</h3><nav class="related" aria-label="Resources"><a href="/faq/">All FAQs →</a><a href="/glossary/">Glossary of terms →</a><a href="/gallery/">Before &amp; after gallery →</a><a href="/about-us/">About Living Water →</a></nav></div></aside>
</div></section>
{faq_block(g["faqs"], "Related questions")}
{cta_block()}"""
    art = {"@context": "https://schema.org", "@type": "Article", "@id": SITE + path + "#article", "headline": g["title"][:110],
           "description": g["meta"], "image": SITE + "/assets/img/" + og_for(g["hero"]),
           "datePublished": guide_date(g["slug"]), "dateModified": TODAY,
           "author": {"@type": "Organization", "@id": ORG_ID, "name": NAME, "url": SITE + "/about-us/"},
           "publisher": {"@id": ORG_ID}, "mainEntityOfPage": SITE + path, "inLanguage": "en-CA",
           "about": [SERVICES[x]["service_type"] for x in g["related"]]}
    t = g["title"] if len(g["title"]) <= 48 else short
    page(path, (t + " | Living Water") if len(t) <= 45 else (g["title"] if len(g["title"]) <= 60 else t), g["meta"][:160], body, schema=[art, crumbs_ld(trail), faq_ld(g["faqs"])],
         preload=g["hero"], priority="0.7", crumbs=True, og_type="article")


def guides_hub():
    path = "/guides/"
    trail = [("Home", "/"), ("Guides", path)]
    gs = sorted(GUIDES, key=lambda g: (guide_date(g["slug"]), g["title"]), reverse=True)
    labels = dict(GUIDE_CATS)
    counts = {k: sum(1 for g in gs if GUIDE_CAT.get(g["slug"], "methods") == k) for k, _ in GUIDE_CATS}
    cards = ""
    for i, g in enumerate(gs):
        c = GUIDE_CAT.get(g["slug"], "methods"); d = guide_date(g["slug"])
        cards += (f'<article class="card gcard" data-cat="{c}" data-date="{d}" data-title="{esc(g["title"].lower())}" data-text="{esc((g["title"] + " " + g["meta"]).lower())}">'
                  f'{img(g["hero"], "(max-width: 640px) 100vw, 33vw")}<div class="body"><div class="gmeta"><span class="tag">{esc(labels[c])}</span>'
                  f'<span class="gwhen"><time datetime="{d}">{nice_date(d)}</time> · {read_mins(g)} min read</span></div>'
                  f'<h3><a href="/guides/{g["slug"]}/">{esc(g["title"])}</a></h3><p>{esc(g["meta"])}</p><span class="more">Read guide →</span></div></article>')
    chips = (f'<button type="button" data-gf="all" aria-pressed="true">All guides <b>{len(gs)}</b></button>' +
             "".join(f'<button type="button" data-gf="{k}" aria-pressed="false">{esc(l)} <b>{counts[k]}</b></button>' for k, l in GUIDE_CATS))
    body = f"""
<section class="page-hero"><picture>{hero_img("brick-wall-cleaning-technician", "100vw", eager=True, alt="")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">Expert Guides</span><h1>Pressure Washing &amp; Restoration Guides</h1><p>Straight answers from a GTA contractor with 28 years of experience: methods, schedules, costs and what to ask before you hire. {len(gs)} guides, newest first.</p></div></section>
<section class="guides-sec"><div class="wrap">
<div class="guidebar" role="search">
<div class="gchips" role="toolbar" aria-label="Filter guides by topic">{chips}</div>
<div class="gtools"><label class="sr-only" for="gq">Search guides</label><input id="gq" type="search" placeholder="Search guides, e.g. efflorescence" autocomplete="off">
<label class="sr-only" for="gsort">Sort guides</label><select id="gsort"><option value="new">Newest first</option><option value="old">Oldest first</option><option value="az">A to Z</option></select></div>
<p class="gcount" aria-live="polite">Showing all {len(gs)} guides</p>
</div>
<h2 class="sr-only">All guides</h2><div class="grid g3 guide-grid">{cards}</div>
<p class="gnone" hidden>No guides match that search. Try another word, or <a href="/contact/#quote">ask us directly</a>.</p>
</div></section>
{cta_block()}"""
    lst = {"@context": "https://schema.org", "@type": "ItemList",
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/guides/{g['slug']}/", "name": g["title"]} for i, g in enumerate(gs)]}
    page(path, "Pressure Washing & Restoration Guides | Living Water",
         "Expert guides on soft washing, efflorescence, sandblasting brick, cleaning schedules, elevator pits and hiring a contractor in the GTA.",
         body, schema=[lst, crumbs_ld(trail)], preload="brick-wall-cleaning-technician", priority="0.7", page_type="CollectionPage", crumbs=True)


def tech_extra():
    import re as _re, secrets as _sec
    # image + page sitemap (overwrites the basic one)
    rows = []
    for p, pr in PAGES:
        meta = PAGE_META.get(p, {})
        imgs = "".join(f"<image:image><image:loc>{SITE}{best(k)}</image:loc><image:title>{esc(M[k]['alt'])}</image:title></image:image>" for k in meta.get("imgs", [])[:20])
        rows.append(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{imgs}</url>")
    vrows = {}
    for p_ in PROJECTS:
        vrows[f"/projects/{p_['slug']}/"] = "".join(
            f"<video:video><video:thumbnail_loc>{SITE}{best(v['poster'])}</video:thumbnail_loc><video:title>{esc(p_['title'])} — video {i}</video:title>"
            f"<video:description>{esc(p_.get('description') or p_['title'])}</video:description><video:content_loc>{SITE}{v['src']}</video:content_loc><video:duration>{v['duration']}</video:duration></video:video>"
            for i, v in enumerate(p_["videos"], 1))
    rows = [r.replace("</url>", vrows.get(_re.search(r"<loc>" + _re.escape(SITE) + r"([^<]+)</loc>", r).group(1), "") + "</url>") for r in rows]
    open(OUT + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n' + "\n".join(rows) + "\n</urlset>\n")

    # Cloudflare Pages: redirects for old WordPress URLs
    open(OUT + "/_redirects", "w").write("""# Keep build sources private
/tools/* / 301
/README.md / 301
/GOOGLE-SETUP.md / 301
# Old WordPress sitemaps -> new sitemap
/sitemap_index.xml /sitemap.xml 301
/page-sitemap.xml /sitemap.xml 301
/post-sitemap.xml /sitemap.xml 301
/wp-sitemap.xml /sitemap.xml 301
# Old WordPress URLs -> new pages (301)
/writer/* /about-us/ 301
/author/* /about-us/ 301
/about /about-us/ 301
/about/ /about-us/ 301
/blog /guides/ 301
/blog/ /guides/ 301
/blog/* /guides/ 301
/tag/* /guides/ 301
/wp-json/* / 301
/xmlrpc.php / 301
/thankyou /thank-you/ 301
/thankyou/ /thank-you/ 301
/power-washing-services-2/ /power-washing-services/ 301
/home-old/ / 301
/testimonials/ /reviews/ 301
/category/* / 301
/feed/ / 301
/feed / 301
/comments/feed/ / 301
/home/ / 301
/services/ /power-washing-services/ 301
/services /power-washing-services/ 301
/fire-damage-restoration/ /disaster-restoration/ 301
/water-damage-restoration/ /disaster-restoration/ 301
/specialised-cleaning-services/ /power-washing-services/ 301
/wp-login.php / 301
/wp-admin/* / 301
/wp-content/uploads/* /gallery/ 301
/index.php / 301
/index.php/* /:splat 301
/New / 301
/New/* /:splat 301
# Short link for review requests (texts, invoices, QR codes)
/review https://g.page/r/CQaollgymrYtEBM/review 302
/review/ https://g.page/r/CQaollgymrYtEBM/review 302
""")
    # Cloudflare Pages: caching + security headers
    open(OUT + "/_headers", "w").write("""/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Strict-Transport-Security: max-age=31536000

/assets/*
  Cache-Control: public, max-age=31536000, immutable

/favicon.ico
  Cache-Control: public, max-age=604800

/*.html
  Cache-Control: public, max-age=0, must-revalidate

/llms.txt
  Content-Type: text/plain; charset=utf-8

/llms-full.txt
  Content-Type: text/plain; charset=utf-8

/gallery/more-tiles.html
  X-Robots-Tag: noindex

/gallery/more-tiles
  X-Robots-Tag: noindex

https://:project.pages.dev/*
  X-Robots-Tag: noindex
""")
    # IndexNow key (Bing, Yandex, Seznam, Naver) - stable key
    keyfile = [f for f in os.listdir(OUT) if _re.fullmatch(r"[0-9a-f]{32}\.txt", f)]
    key = keyfile[0][:-4] if keyfile else _sec.token_hex(16)
    open(f"{OUT}/{key}.txt", "w").write(key)
    open(OUT + "/tools/indexnow.sh", "w").write(f"""#!/bin/sh
# Ping IndexNow (Bing etc.) after publishing changes. Run from repo root.
URLS=$(grep -o '<loc>[^<]*</loc>' sitemap.xml | grep -v '/assets/' | sed 's/<[^>]*>//g' | sed 's/.*/"&"/' | paste -sd, -)
curl -s -X POST https://api.indexnow.org/indexnow -H 'Content-Type: application/json' \\
  -d "{{\\"host\\":\\"livingwater-pws.com\\",\\"key\\":\\"{key}\\",\\"keyLocation\\":\\"{SITE}/{key}.txt\\",\\"urlList\\":[$URLS]}}"
echo done
""")
    # llms-full.txt: full plain-text content of every page
    from html.parser import HTMLParser

    class T(HTMLParser):
        def __init__(self):
            super().__init__(); self.out = []; self.skip = 0; self.inmain = False
        def handle_starttag(self, tag, a):
            if tag == "main": self.inmain = True
            if tag in ("script", "style", "aside", "nav", "picture"): self.skip += 1
            if tag in ("h1", "h2", "h3"): self.out.append("\n" + {"h1": "# ", "h2": "## ", "h3": "### "}[tag])
            if tag in ("p", "li", "tr", "summary", "dt"): self.out.append("\n- " if tag == "li" else "\n")
        def handle_endtag(self, tag):
            if tag == "main": self.inmain = False
            if tag in ("script", "style", "aside", "nav", "picture"): self.skip -= 1
        def handle_data(self, d):
            if self.inmain and not self.skip: self.out.append(d)

    parts = [f"# {NAME} — full site content\n\nSource: {SITE}/ · Updated {TODAY}\n"]
    for p, _ in PAGES:
        fn = OUT + p + ("index.html" if p.endswith("/") else "")
        t = T(); t.feed(open(fn).read())
        txt = _re.sub(r"\n\s*\n+", "\n", "".join(t.out)).strip()
        parts.append(f"\n\n---\nURL: {SITE}{p}\n{txt}")
    open(OUT + "/llms-full.txt", "w").write("".join(parts))
    # add guides + cities to llms.txt
    extra = "\n## Service area pages\n" + "\n".join(f"- [Pressure washing in {c['name']}]({SITE}/pressure-washing-{c['slug']}/)" for c in CITIES)
    extra += "\n\n## Expert guides\n" + "\n".join(f"- [{g['title']}]({SITE}/guides/{g['slug']}/): {g['answer']}" for g in GUIDES)
    extra += f"\n\n## Pricing\n- [Pressure washing prices]({SITE}/pressure-washing-prices-toronto/): published starting prices (interlock wash, sand and seal $3.50/sq ft; elevator pit cleaning from $1,500) and what affects cost; other work quoted free and fixed."
    extra += f"\n\n## Industries\n- [Condo and property manager pressure washing]({SITE}/condo-property-manager-pressure-washing-toronto/): garages, podiums, entrances, facades and elevator pits with COI and WSIB.\n- [Elevator pit cleaning for elevator companies]({SITE}/elevator-company-pit-cleaning-subcontractor-gta/): subcontract pit cleaning from $1,500 per pit."
    extra += f"\n\n## Builders\n- [Masonry cleaning for home builders]({SITE}/masonry-cleaning-for-home-builders/): post-construction brick, stone and precast cleaning (mortar, dust, efflorescence) for Ontario home builders, townhome and condo developers."
    extra += f"\n\n## Elevator pit cleaning prices\n- [Elevator pit cleaning]({SITE}/elevator-pit-cleaning/): from $1,500 single pit (up to 4 inches of water), from $2,500 double, $3,500 triple, from $4,500 for four pits. Includes full cleaning and sanitization, ready for paint. Toronto and the GTA."
    extra += f"\n\n## Interlock pricing\n- [Interlock cleaning and sealing cost calculator]({SITE}/interlock-cleaning-sealing-cost-calculator/): free estimator. Living Water washes, polymeric-sands and seals interlock for $3.50 per square foot plus 13% HST in Toronto and the GTA.\n- [Interlock wash, sand and seal offer]({SITE}/interlock-wash-sand-seal-3-50-per-sq-ft/): what is included, sample prices and FAQs."
    _PJ = globals().get("PROJECTS") or []
    if _PJ:
        def _one(t):
            t = " ".join(str(t or "").split())
            return t if len(t) <= 220 else t[:217].rsplit(" ", 1)[0] + "..."
        extra += "\n\n## Project case studies (real Living Water jobs, with before and after photos)\n- [All case studies](" + SITE + "/projects/)\n" + "\n".join(f"- [{p['title']}]({SITE}/projects/{p['slug']}/)" + (f": {_one(p.get('description'))}" if p.get('description') else "") for p in _PJ)
    extra += f"\n\n## Full content\n- [llms-full.txt]({SITE}/llms-full.txt)\n"
    open(OUT + "/llms.txt", "a").write(extra)
