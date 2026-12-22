# Pressure washing prices page (Toronto & GTA). Only published prices; everything else is quote-based. Executed in gen.py namespace.
PRICE_URL = "/pressure-washing-prices-toronto/"
PRICE_FAQS = [
    ("How much does pressure washing cost in Toronto?",
     "It depends on the surface, area, access and how soiled it is. Living Water gives a free fixed written quote before work starts. Published starting prices: interlock wash, sand and seal at $3.50 per sq ft (before HST), and elevator pit cleaning from $1,500 per single pit."),
    ("Do you charge per square foot?",
     "For interlock wash, sand and seal we price at $3.50 per square foot before HST. Most other work is quoted per job because access, height, surface and soiling vary."),
    ("Are your prices before or after HST?",
     "Prices shown are before 13% HST unless stated, and HST is added to the final invoice."),
    ("Why do quotes for the same size of driveway differ between companies?",
     "Scope differs: some quotes cover only a surface rinse, while others include degreasing, edge detail, polymeric sand and sealing. Ask what is included, what insurance the contractor carries and whether the price is fixed."),
    ("Do you offer free quotes?",
     "Yes. Assessments are free and you get a fixed written price, with our Certificate of Insurance and WSIB clearance, before any work starts."),
    ("What makes a job cost more?",
     "Height or hard access, heavy staining or paint, delicate surfaces that need slower methods, after-hours work, travel distance and added services such as sealing."),
    ("How much does it cost to pressure wash a driveway in Toronto?",
     "A plain driveway wash is quoted per job after we measure the area and see the staining. For interlock driveways that also need re-sanding and sealing, our published price is $3.50 per square foot before HST, and the online calculator gives an instant estimate."),
    ("Is power washing more expensive than pressure washing?",
     "The terms are used for the same kind of work. Hot-water equipment, which we use where grease, oil or salt needs it, is part of the quote rather than a separate charge. Every quote states what is included."),
    ("Do you give free quotes for commercial pressure washing?",
     "Yes. Commercial, condo and industrial jobs get a free assessment, usually with a site walk, and a fixed written quote with our Certificate of Insurance and WSIB clearance."),
    ("Can I get an instant estimate?",
     "For interlock wash, sand and seal, yes: use our online estimator. For other services, send photos and your address for a quick quote."),
]


def pricing_page():
    path = PRICE_URL
    trail = [("Home", "/"), ("Services", "/power-washing-services/"), ("Pressure Washing Prices", path)]
    hero = "estate-home-driveway-washing"
    answer = ("Pressure washing in Toronto and the GTA is priced by surface, area, access and how soiled the job is. Living Water publishes starting prices where they are fixed: interlock wash, sand and seal at $3.50 per square foot, "
              "and elevator pit cleaning from $1,500 per single pit. Everything else gets a free, fixed written quote before work starts.")
    article = f'''<article class="prose"><p class="answer">{esc(answer)}</p>{reviewed_line()}
<h2>Published prices</h2>
<table class="price-table"><caption class="sr-only">Living Water published starting prices</caption><thead><tr><th scope="col">Service</th><th scope="col">Starting price (before HST)</th><th scope="col">What is included</th></tr></thead><tbody>
<tr><td><a href="{OFFER_URL}">Interlock wash, sand &amp; seal</a></td><td>$3.50 per sq ft</td><td>Wash, polymeric sand and sealer</td></tr>
<tr><td><a href="/elevator-pit-cleaning/">Elevator pit cleaning, single pit</a></td><td>From $1,500</td><td>Up to 4 inches of water, full clean and sanitize, ready for paint</td></tr>
<tr><td>Double pit</td><td>From $2,500</td><td>Full clean and sanitize, ready for paint</td></tr>
<tr><td>Triple pit</td><td>From $3,500</td><td>Full clean and sanitize, ready for paint</td></tr>
<tr><td>Four pits</td><td>From $4,500</td><td>Full clean and sanitize, ready for paint</td></tr></tbody></table>
<p>Estimate interlock jobs instantly with the <a href="{CALC_URL}">interlock cost calculator</a>.</p>
<h2>Pressure washing cost in Toronto: how each service is priced</h2>
<p>Pressure washing cost and power washing cost are the same question: we use both terms for hot-water cleaning, and the price comes from the job, not the name. This is how each type of work is priced:</p>
<table class="price-table"><caption class="sr-only">How Living Water prices each type of work</caption><thead><tr><th scope="col">Type of work</th><th scope="col">How it is priced</th><th scope="col">What moves the price most</th></tr></thead><tbody>
<tr><td><a href="/interlock-wash-sand-seal-3-50-per-sq-ft/">Interlock wash, sand and seal</a></td><td>Published: $3.50 per sq ft before HST</td><td>Area, joint condition, efflorescence, old sealer</td></tr>
<tr><td><a href="/driveway-interlock-cleaning/">Driveway and patio cleaning</a></td><td>Fixed quote after we measure the area</td><td>Area, staining, oil, moss, access</td></tr>
<tr><td><a href="/house-washing/">House washing</a> and <a href="/roof-cleaning/">roof cleaning</a></td><td>Fixed quote per job</td><td>Height, number of elevations, surface, growth</td></tr>
<tr><td><a href="/commercial-power-washing/">Commercial pressure washing</a></td><td>Fixed quote per site, one-off or scheduled</td><td>Area, grease and gum, after-hours work, wash-water handling</td></tr>
<tr><td><a href="/industrial-power-washing/">Industrial and heavy equipment washing</a></td><td>Fixed quote per job after a site walk</td><td>Size, build-up, access and height, hot water or hydro jetting</td></tr>
<tr><td><a href="/elevator-pit-cleaning/">Elevator pit cleaning</a></td><td>Published: from $1,500 per single pit</td><td>Number of pits, water, sludge and oil</td></tr>
<tr><td><a href="/graffiti-removal/">Graffiti removal</a>, <a href="/paint-removal/">paint removal</a> and <a href="/sandblasting-services/">sandblasting</a></td><td>Fixed quote per job after a test or visit</td><td>Surface, paint or coating type, area, containment</td></tr></tbody></table>
<h2>Services quoted per job</h2>
<p>These vary too much by site to publish one number, so we quote each after a photo review or visit:</p>
<ul class="ticks cols"><li><a href="/residential-power-washing/">Residential power washing</a></li><li><a href="/house-washing/">House washing</a></li><li><a href="/roof-cleaning/">Roof cleaning</a></li><li><a href="/deck-fence-cleaning/">Deck and fence cleaning</a></li><li><a href="/commercial-power-washing/">Commercial power washing</a></li><li><a href="/parking-garage-cleaning/">Parking garage cleaning</a></li><li><a href="/graffiti-removal/">Graffiti removal</a></li><li><a href="/sandblasting-services/">Sandblasting</a></li><li><a href="/efflorescence-removal/">Efflorescence removal</a></li><li><a href="/brick-cleaning-paint-removal/">Brick cleaning and paint removal</a></li></ul>
<h2>What affects the price</h2>
<ul class="ticks"><li>Surface type and condition</li><li>Total area and how many levels or elevations</li><li>Access, height and equipment such as boom lifts</li><li>Staining, paint, graffiti or efflorescence</li><li>Add-ons such as sealing or sanding</li><li>Timing, after-hours work and travel distance</li></ul>
<p>Our guide to <a href="/guides/pressure-washing-cost-factors/">pressure washing cost factors</a> explains these in more detail.</p>
<h2>Is pressure washing priced per square foot?</h2>
<p>Flat surfaces such as interlock, driveways and parking areas are usually priced by the square foot, while house washing, roofs, decks and commercial work are priced per job because height, access and detail matter more than area. Our interlock wash, sand and seal is a published per-square-foot price; for a driveway pressure washing cost or any other job, we measure the area and give you one fixed number.</p>
<h2>Price examples at our published rates</h2>
<p>Worked examples using Living Water's two published prices, with 13% HST shown. Everything else is quoted per job.</p>
<table><caption>Interlock wash, sand and seal at $3.50 per sq ft</caption><thead><tr><th>Area</th><th>Price before HST</th><th>HST (13%)</th><th>Total</th></tr></thead><tbody><tr><td>300 sq ft</td><td>$1,050</td><td>$136.50</td><td><strong>$1,186.50</strong></td></tr><tr><td>500 sq ft</td><td>$1,750</td><td>$227.50</td><td><strong>$1,977.50</strong></td></tr><tr><td>800 sq ft</td><td>$2,800</td><td>$364</td><td><strong>$3,164</strong></td></tr><tr><td>1,200 sq ft</td><td>$4,200</td><td>$546</td><td><strong>$4,746</strong></td></tr></tbody></table>
<p>For your own measurements, use the <a href="/interlock-cleaning-sealing-cost-calculator/">interlock cost calculator</a>. Not sure of the area? Length times width of each section, added together, is close enough for an estimate.</p>
<table><caption>Elevator pit cleaning, starting prices</caption><thead><tr><th>Pits</th><th>Before HST</th><th>HST (13%)</th><th>Total</th></tr></thead><tbody><tr><td>Single pit</td><td>From $1,500</td><td>$195</td><td><strong>From $1,695</strong></td></tr><tr><td>Double pit</td><td>From $2,500</td><td>$325</td><td><strong>From $2,825</strong></td></tr><tr><td>Triple pit</td><td>From $3,500</td><td>$455</td><td><strong>From $3,955</strong></td></tr><tr><td>Four pits</td><td>From $4,500</td><td>$585</td><td><strong>From $5,085</strong></td></tr></tbody></table>
<p>Starting prices cover up to 4 inches of water and a full clean and sanitize, ready for paint. Deeper water, sludge or oil is quoted after we see the pit. See <a href="/elevator-pit-cleaning/">elevator pit cleaning</a>.</p>
<h2>Ways to keep the cost down</h2>
<ul class="ticks"><li><strong>Send clear photos and rough measurements</strong> with your request, so the quote is accurate the first time.</li><li><strong>Combine surfaces in one visit</strong> (driveway, walkway, steps and patio together), since setup and travel happen once.</li><li><strong>Clear the area</strong> of cars, furniture and planters before the crew arrives.</li><li><strong>Fix the cause</strong> where you can: a leaking downspout or blocked gutter brings back staining, moss and efflorescence.</li><li><strong>Clean before build-up gets heavy.</strong> Light, regular cleaning takes less time than removing years of oil, moss or salt. Our guide on <a href="/guides/how-often-to-pressure-wash-ontario/">how often to pressure wash</a> gives typical intervals.</li></ul>
<h2>What to check before you accept a pressure washing quote</h2>
<p>Two quotes for the same driveway or building can differ because they do not cover the same work. Before you compare prices, ask:</p>
<ul class="ticks"><li>Is the price fixed and in writing, or hourly?</li><li>Does it include hot water, degreasing, edge detail, re-sanding or sealing?</li><li>Does the contractor carry liability insurance and WSIB, and will they send certificates?</li><li>How will wash water be handled?</li><li>What happens if the result is not what was agreed?</li></ul>
<p>Our guide on <a href="/guides/how-to-choose-a-pressure-washing-company-toronto/">how to choose a pressure washing company</a> covers this in more detail, and <a href="/guides/power-washing-vs-pressure-washing/">power washing vs pressure washing</a> explains the equipment difference.</p>
<h2>How to get a power washing quote</h2>
<p>Send photos and the address through our <a href="/contact/#quote">quote form</a>, WhatsApp or (416) 663-8000. We reply with a fixed written quote, and larger commercial or condo jobs get a site visit first.</p>
<h2>What you get with every quote</h2>
<ul class="ticks"><li>Free assessment and a fixed written price</li><li>$5M liability insurance certificate and WSIB clearance</li><li>28 years of experience across the GTA</li></ul>
<p>Serving <a href="/pressure-washing-toronto/">Toronto</a> and the wider GTA: see all <a href="/service-areas/">service areas</a>.</p></article>'''
    body = f'''
<section class="page-hero"><picture>{hero_img(hero, "100vw", eager=True, alt="")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">Pricing</span><h1>Pressure Washing Prices in Toronto &amp; the GTA</h1><p>Published starting prices, what affects cost, and free fixed written quotes.</p>
<div class="cta-row" style="justify-content:flex-start"><a class="btn" href="/contact/#quote">Get a Free Quote</a><a class="btn ghost" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a></div></div></section>
<section><div class="wrap layout">{article}<aside class="side">{quote_aside()}</aside></div></section>
{faq_block(PRICE_FAQS, "Pressure Washing Prices FAQ")}
{areas_block()}
{cta_block()}'''
    page(path, "Pressure Washing & Power Washing Cost Toronto | Prices",
         "Pressure washing and power washing cost in Toronto & the GTA: how each job is priced, $3.50/sq ft interlock sealing, elevator pits from $1,500. Free quotes.",
         body, schema=[crumbs_ld(trail), faq_ld(PRICE_FAQS)], preload=hero, priority="0.9", crumbs=True)


pricing_page()
