# Case-study project pages from tools/projects/*.json (created by add_photos.py). Executed in gen.py namespace.
import glob as _glob

PROJECTS = []
for _f in sorted(_glob.glob(os.path.join(HERE, "projects", "*.json"))):
    _p = json.load(open(_f))
    _p["pairs"] = [x for x in _p.get("pairs", []) if x[0] in M and x[1] in M]
    _p["photos"] = [x for x in _p.get("photos", []) if x in M]
    _p["videos"] = [v for v in _p.get("videos", []) if v.get("poster") in M]
    if _p["pairs"] or _p["photos"] or _p["videos"]:
        PROJECTS.append(_p)
# "added" (YYYY-MM-DD) keeps new jobs first when the completion date is not known
PROJECTS.sort(key=lambda p: p.get("added") or p.get("date", ""), reverse=True)


def projects_for(service=None, location=None):
    out = []
    for p in PROJECTS:
        if service and p.get("service") == service: out.append(p)
        elif location and location.lower() in (p.get("location") or "").lower(): out.append(p)
    return out


def cover(p):
    return p["pairs"][0][1] if p["pairs"] else (p["photos"][0] if p["photos"] else p["videos"][0]["poster"])


def video_tag(v, title):
    return (f'<figure class="vid"><video controls {"" if v.get("audio") else "muted "}playsinline preload="none" poster="{best(v["poster"], 640)}" width="{v["w"]}" height="{v["h"]}" aria-label="{esc(title)} video">'
            f'<source src="{v["src"]}" type="video/mp4"></video><figcaption>{esc(title)} — video ({v["duration"]}s)</figcaption></figure>')


def video_ld(p, v, i):
    return {"@context": "https://schema.org", "@type": "VideoObject", "name": f'{p["title"]} — video {i}', "description": p.get("description") or p["title"],
            "thumbnailUrl": SITE + best(v["poster"]), "uploadDate": (p.get("date") or "2026-11") + "-01" if len(p.get("date","")) == 7 else (p.get("date") or TODAY),
            "contentUrl": SITE + v["src"], "duration": f'PT{v["duration"]}S', "publisher": {"@id": ORG_ID}}


def project_card(p):
    k = cover(p)
    meta = " · ".join(x for x in [SERVICES.get(p.get("service"), {}).get("nav", ""), p.get("location", ""), p.get("date", "")] if x)
    return (f'<article class="card">{img(k, "(max-width: 640px) 100vw, 33vw")}<div class="body"><span class="tag">Case study</span>'
            f'<h3><a href="/projects/{p["slug"]}/">{esc(p["title"])}</a></h3><p>{esc(meta)}</p><span class="more">View project →</span></div></article>')


def projects_section(service=None, location=None):
    ps = projects_for(service, location)
    if service:
        ps = sorted(ps, key=lambda q: 0 if q.get("location") else 1)  # named, verifiable jobs first
    ps = ps[:6] if len(ps) >= 6 else ps[:3]
    if len(ps) < 3 and PROJECTS:
        # top up with other case studies, rotated per page, so every project gets internal links and pages differ
        import hashlib as _hl
        off = int(_hl.md5((service or location or "x").encode()).hexdigest(), 16) % len(PROJECTS)
        rest = [q for q in PROJECTS[off:] + PROJECTS[:off] if q not in ps]
        ps = (ps + rest)[:3]
    if not ps:
        return ""
    return f'<section><div class="wrap"><div class="section-head"><span class="pill light">Case studies</span><h2>Recent projects</h2></div><div class="grid g3">{"".join(project_card(p) for p in ps)}</div></div></section>'


def meta_desc(p, svc, summary):
    where = f"in {p['location']}" if p.get("location") else "across the GTA"
    n = len(p["pairs"]) + len(p["photos"]); v = len(p["videos"])
    media = (f"{len(p['pairs'])} before & after comparison{'s' if len(p['pairs']) > 1 else ''}" if p["pairs"] else f"{n} job photo{'s' if n != 1 else ''}") + (f" and {v} video{'s' if v > 1 else ''}" if v else "")
    base = summary.rstrip(".") + "."
    for tail in (f" See {media} from Living Water {where}. Free quotes.", f" See {media} from Living Water {where}.", f" See {media}.", ""):
        if len(base + tail) <= 158:
            return base + tail
    return base[:155].rsplit(" ", 1)[0] + "…"


def approach_html(p, svc):
    if not svc or p["service"] not in SERVICE_FACTS:
        return ""
    best_for, methods, clients, avail = SERVICE_FACTS[p["service"]]
    return f"""<h2>How we approach {esc(svc["nav"].lower())} jobs like this</h2>
<p>Every {esc(svc["nav"].lower())} job starts with an on-site assessment of the surface and the soiling, followed by a test patch in an inconspicuous spot so the method and pressure are proven before the full clean. {esc(svc["answer"])}</p>
<div class="glance"><dl>
<div><dt>Surfaces</dt><dd>{esc(best_for)}</dd></div>
<div><dt>Methods</dt><dd>{esc(methods)}</dd></div>
<div><dt>Typical clients</dt><dd>{esc(clients)}</dd></div>
<div><dt>Availability</dt><dd>{esc(avail)}</dd></div>
</dl></div>
<p>Have a similar surface? <a href="/{p["service"]}/">Read more about our {esc(svc["nav"].lower())} service</a> or <a href="/contact/#quote">request a free, fixed written quote</a>.</p>"""


def related_html(p):
    c = cat_of_service(p.get("service"))
    rel = [q for q in PROJECTS if q is not p and cat_of_service(q.get("service")) == c][:3]
    if len(rel) < 3:
        rel += [q for q in PROJECTS if q is not p and q not in rel][:3 - len(rel)]
    return f'<section class="soft"><div class="wrap"><div class="section-head"><h2>Related projects</h2></div><div class="grid g3">{"".join(project_card(q) for q in rel)}</div></div></section>'


def project_page(p):
    path = f"/projects/{p['slug']}/"
    trail = [("Home", "/"), ("Projects", "/projects/"), (p["title"], path)]
    svc = SERVICES.get(p.get("service"))
    hero = cover(p)
    pairs = "".join(ba(b, a, "Before & after", "") for b, a in p["pairs"])
    photos = "".join(photo(k) for k in p["photos"])
    facts = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in [
        ("Service", f'<a href="/{p["service"]}/">{esc(svc["nav"])}</a>' if svc else ""),
        ("Location", esc(p.get("location", ""))), ("Completed", esc(p.get("date", "")))] if v)
    loc = f" in {p['location']}" if p.get("location") else ""
    summary = p.get("description") or f"{svc['nav'] if svc else 'Cleaning and restoration'} project{loc} completed by Living Water Pressure Wash Services."
    faqs = (svc["faqs"][:3] if svc else [])
    mate = next((q for q in PROJECTS if q["slug"] == p.get("same_site")), None)
    mate_html = f'<p>We also worked on another part of this property: see the <a href="/projects/{mate["slug"]}/">{esc(mate["title"].lower())} project</a>.</p>' if mate else ""
    faq_html = ('<h2>Common questions about ' + esc(svc["nav"].lower()) + '</h2>' + "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)) if faqs else ""
    body = f"""
<section class="page-hero"><picture>{hero_img(hero)}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">Case study</span><h1>{esc(p["title"])}{esc(loc) if loc and p["location"].lower() not in p["title"].lower() else ""}</h1></div></section>
<section><div class="wrap layout"><article class="prose">
<p class="answer">{esc(summary)}</p>
<div class="facts"><dl>{facts}</dl></div>
{mate_html}
{('<h2>Before &amp; after</h2><div class="grid ' + ('g2' if len(p["pairs"]) > 1 else '') + '">' + pairs + '</div>') if pairs else ""}
{('<h2>On the job</h2><div class="grid g2">' + photos + '</div>') if photos else ""}
{('<h2>Video</h2><div class="grid g2 vids">' + "".join(video_tag(v, p["title"]) for v in p["videos"]) + '</div>') if p["videos"] else ""}
{approach_html(p, svc)}
{faq_html}
</article><aside class="side">{quote_aside()}{('<div><h3>This service</h3><nav class="related"><a href="/' + p["service"] + '/">' + esc(svc["nav"]) + ' →</a></nav></div>') if svc else ""}</aside></div></section>
{related_html(p)}
{cta_block()}"""
    ld_ = {"@context": "https://schema.org", "@type": "CreativeWork", "name": p["title"], "about": svc["service_type"] if svc else "Pressure washing",
           "creator": {"@id": ORG_ID}, "locationCreated": {"@type": "Place", "name": p.get("location") or "Greater Toronto Area"},
           "dateCreated": p.get("date") or None, "image": [SITE + best(k) for pr in p["pairs"] for k in pr] + [SITE + best(k) for k in p["photos"]]}
    ld_ = {k: v for k, v in ld_.items() if v}
    title = f"{p['title']}{loc} | Living Water"
    vlds = [video_ld(p, v, i) for i, v in enumerate(p["videos"], 1)]
    if len(title) > 60: title = f"{p['title']}{loc}"  # keep the location, drop the brand
    if len(title) > 60: title = p["title"][:60]
    page(path, title, meta_desc(p, svc, summary), body, schema=[ld_, crumbs_ld(trail)] + ([faq_ld(faqs)] if faqs else []) + vlds, preload=hero, priority="0.7", crumbs=True)


def projects_hub():
    if not PROJECTS:
        return
    path = "/projects/"
    trail = [("Home", "/"), ("Projects", path)]
    body = f"""
<section class="page-hero"><div class="wrap">{crumbs_html(trail)}<span class="pill">Case studies</span><h1>Recent Projects &amp; Case Studies</h1><p>Real Living Water jobs across Toronto and the GTA — before and after.</p></div></section>
<section><div class="wrap"><h2 class="sr-only">All case studies</h2>{filter_bar([p.get("service") for p in PROJECTS])}<div class="grid g3 filterable">{"".join(project_card(p).replace('<article class="card">', '<article class="card" data-cat="' + cat_of_service(p.get("service")) + '">', 1) for p in PROJECTS)}</div></div></section>
{cta_block()}"""
    page(path, "Projects & Case Studies | Living Water Pressure Washing",
         "Before-and-after case studies of Living Water pressure washing, elevator pit cleaning, brick, stone and heritage restoration projects across the GTA.",
         body, schema=[crumbs_ld(trail)], priority="0.7", page_type="CollectionPage", crumbs=True)
    for p in PROJECTS:
        project_page(p)


# ---------- filters
CATS = [("brick", "Brick & Paint Removal"), ("efflorescence", "Efflorescence"), ("stone", "Stone & Rust Stains"), ("residential", "Residential"),
        ("commercial", "Commercial & Industrial"), ("heritage", "Heritage"), ("elevator", "Elevator Pits")]


def cat_of_service(s):
    s = s or ""
    if "elevator" in s: return "elevator"
    if "historical" in s: return "heritage"
    if "efflorescence" in s: return "efflorescence"
    if "brick" in s or "paint" in s: return "brick"
    if "stone" in s or "metal" in s or "sealing" in s: return "stone"
    if any(x in s for x in ("commercial", "industrial", "garage", "graffiti", "sandblast", "disaster")): return "commercial"
    return "residential"


def cat_of_key(k):
    rules = [("elevator", "elevator"), ("heritage", "heritage"), ("historical", "heritage"), ("efflorescence", "efflorescence"), ("paint", "brick"), ("brick", "brick"),
             ("masonry", "brick"), ("graffiti", "brick"), ("stone", "stone"), ("limestone", "stone"), ("precast", "stone"), ("balcony", "stone"), ("slate", "stone"),
             ("silo", "commercial"), ("tank", "commercial"), ("crane", "commercial"), ("industrial", "commercial"), ("commercial", "commercial"), ("parking", "commercial"),
             ("storefront", "commercial"), ("condo", "commercial"), ("column", "commercial"), ("rooftop", "commercial"), ("sandblasting", "commercial"), ("blasting", "commercial"),
             ("boat", "residential"), ("roof", "residential"), ("home", "residential"), ("house", "residential"), ("driveway", "residential"), ("patio", "residential"), ("deck", "residential")]
    for w, c in rules:
        if w in k: return c
    return "residential"


def filter_bar(present=None, extra=()):
    btn = lambda v, label: f'<button type="button" data-filter="{v}" aria-pressed="{"true" if v == "all" else "false"}">{label}</button>'
    return ('<div class="filters" role="toolbar" aria-label="Filter projects">' + btn("all", "All work") +
            "".join(btn(v, l) for v, l in extra) + "".join(btn(v, l) for v, l in CATS) + "</div>")
