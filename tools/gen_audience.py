# Audience landing pages: condo/property managers and elevator service companies. Executed in gen.py namespace.
COND_URL = "/condo-property-manager-pressure-washing-toronto/"
ELEV_URL = "/elevator-company-pit-cleaning-subcontractor-gta/"

COND_FAQS = [
    ("What services do you provide to condo corporations and property managers?",
     "Garage and podium washing, entrance and walkway cleaning, facade and brick washing, graffiti removal, elevator pit cleaning and emergency water cleanup, scheduled to suit your building and your residents."),
    ("Do you provide insurance and WSIB documents?",
     "Yes. We provide a $5M liability Certificate of Insurance and WSIB clearance for your files before work starts, and follow your contractor sign-in and safety rules."),
    ("Can work be done after hours or on weekends?",
     "Yes. We schedule around residents and building operations, including evenings and weekends where the property allows."),
    ("Can you set up a regular maintenance schedule?",
     "Yes. Many buildings book a spring wash after the salt season and a fall clean before winter, with extra visits for entrances and high-traffic areas. We can quote a recurring program."),
    ("How much does elevator pit cleaning cost?",
     "Published starting prices are $1,500 for a single pit (up to 4 inches of water), $2,500 for a double, $3,500 for a triple and $4,500 for four pits, each including full cleaning and sanitizing ready for paint, before HST."),
    ("Do you handle emergency water or flooding in garages and pits?",
     "Yes. Our 24/7 emergency line is (647) 833-4343 for water removal and cleanup in garages, mechanical areas and elevator pits."),
    ("How do you quote for a board or property manager?",
     "A free assessment or photo review, then a fixed written price you can take to the board for approval."),
]
ELEV_FAQS = [
    ("Do you work as a subcontractor for elevator companies?",
     "Yes. We clean elevator pits for elevator service and maintenance companies, coordinated with your mechanics so the unit is locked out and secured by you before we enter."),
    ("What does your elevator pit cleaning include?",
     "Removal of water and debris, full cleaning and sanitizing of the pit, ready for paint. Published starting prices begin at $1,500 for a single pit with up to 4 inches of water, before HST."),
    ("Do you provide insurance and WSIB?",
     "Yes. We provide a $5M liability Certificate of Insurance and WSIB clearance, and follow your safety and lock-out procedures."),
    ("Can you handle emergency pump-outs?",
     "Yes. Call our 24/7 line at (647) 833-4343."),
    ("Do you offer pricing for multiple pits?",
     "Yes. Published starting prices cover single, double, triple and four-pit jobs, and we can quote multi-building or recurring programs."),
    ("Which areas do you cover?",
     "Toronto and the GTA, including Mississauga, Vaughan, Markham, Brampton, Oakville, Burlington, Hamilton and Barrie."),
]


def _aud_page(path, trail, pill, h1, lead, hero, answer, sections, figs, faqs, title, desc, related):
    photos = "".join(photo(k) for k in figs)
    rel = "".join(f'<a href="{u}">{t} →</a>' for u, t in related)
    body = f'''
<section class="page-hero"><picture>{hero_img(hero, "100vw", eager=True, alt="")}</picture>
<div class="wrap">{crumbs_html(trail)}<span class="pill">{esc(pill)}</span><h1>{h1}</h1><p>{esc(lead)}</p>
<div class="cta-row" style="justify-content:flex-start"><a class="btn" href="/contact/#quote">Get a Free Quote</a><a class="btn ghost" href="tel:{PHONE_MAIN[0]}">Call {PHONE_MAIN[1]}</a></div></div></section>
<section><div class="wrap layout"><article class="prose"><p class="answer">{esc(answer)}</p>{reviewed_line()}{sections}
<h2>Recent work</h2><div class="grid g3">{photos}</div></article>
<aside class="side">{quote_aside()}<div><h2 class="h3">Related</h2><nav class="related" aria-label="Related pages">{rel}</nav></div></aside></div></section>
{faq_block(faqs, "FAQ")}
{areas_block()}
{cta_block()}'''
    svc = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + path + "#service", "name": h1.replace("&amp;", "&"),
           "description": answer, "url": SITE + path, "provider": {"@id": ORG_ID}, "image": SITE + best(hero),
           "areaServed": [{"@type": "City", "name": a} for a in AREAS]}
    page(path, title, desc, body, schema=[svc, crumbs_ld(trail), faq_ld(faqs)], preload=hero, priority="0.8", crumbs=True)


def audience_pages():
    cond_sections = '''<h2>One contractor for the whole property</h2>
<div class="grid g2"><div><h3>Garages and podiums</h3><p>Hot-water washing of parking levels, ramps, drive lanes and podium decks to remove salt, grit and oil. See <a href="/parking-garage-cleaning/">parking garage cleaning</a> and our <a href="/guides/condo-parking-garage-cleaning-guide/">condo garage guide</a>.</p></div>
<div><h3>Entrances, walkways and facades</h3><p>Safe, material-matched cleaning of brick, stone, precast and metal, with <a href="/graffiti-removal/">graffiti removal</a> when needed. See <a href="/commercial-power-washing/">commercial power washing</a>.</p></div>
<div><h3>Elevator pits</h3><p>Full cleaning and sanitizing, ready for paint, from $1,500 per pit. See <a href="/elevator-pit-cleaning/">elevator pit cleaning</a> and the <a href="/guides/winter-elevator-pit-checklist/">winter checklist</a>.</p></div>
<div><h3>Emergency cleanup</h3><p>24/7 response for water in garages, mechanical rooms and pits via <a href="/elevator-pit-water-removal/">elevator pit water removal</a> and <a href="/disaster-restoration/">disaster restoration</a>.</p></div></div>
<h2>Built for boards and managers</h2>
<ul class="ticks"><li>$5M liability Certificate of Insurance and WSIB clearance for your files</li><li>Fixed written quotes you can take to the board</li><li>Scheduling around residents, including evenings and weekends</li><li>Written scope so you can compare contractors fairly</li><li>Recurring spring and fall programs available</li></ul>
<h2>How it works</h2>
<ol class="steps-list"><li><strong>Tell us about the building.</strong> Address, what needs cleaning and any access limits.</li><li><strong>Assessment and quote.</strong> Free visit or photo review, then a fixed written price.</li><li><strong>Schedule and notice.</strong> We agree dates and help with resident notices.</li><li><strong>Clean and report.</strong> Work completed, site left tidy, documents on file.</li></ol>'''
    _aud_page(COND_URL, [("Home", "/"), ("Industries", "/industries/"), ("Condo & Property Managers", COND_URL)], "For Condo Boards & Property Managers",
              "Pressure Washing for Condos &amp; Property Managers in Toronto",
              "Garages, podiums, entrances, facades and elevator pits for condo corporations and property managers across the GTA.",
              "condo-column-pressure-washing",
              "Living Water cleans condo garages, podiums, entrances, facades and elevator pits for condo corporations and property managers across Toronto and the GTA, with a $5M liability certificate, WSIB clearance, fixed written quotes and scheduling around residents.",
              cond_sections, ["condo-podium-column-cleaning-1", "pressure-washer-set-up-in-a-parking-garage", "condo-elevator-pit-clean-out-after-1", "hot-water-washing-a-condo-terrace-and-planter-wall", "commercial-lobby-entrance-pressure-washing", "condo-elevator-pit-clean-out-1", "new-condo-lobby-brick-cleaning-before|new-condo-lobby-brick-cleaning-after", "new-building-brick-exterior-cleaning-before|new-building-brick-exterior-cleaning-after"],
              COND_FAQS, "Condo & Property Manager Pressure Washing | Toronto GTA",
              "Pressure washing for condo boards and property managers in Toronto & the GTA: garages, podiums, entrances, facades, elevator pits. COI + WSIB, fixed quotes.",
              [("/parking-garage-cleaning/", "Parking garage cleaning"), ("/elevator-pit-cleaning/", "Elevator pit cleaning"), ("/commercial-power-washing/", "Commercial power washing"), ("/pressure-washing-prices-toronto/", "Pricing")])
    elev_sections = '''<h2>Elevator pit cleaning for elevator companies</h2>
<p>When a pit needs cleaning, your mechanics need it done properly and out of the way. Living Water cleans and sanitizes elevator pits so they are ready for paint, working to your lock-out and safety procedures.</p>
<table class="price-table"><caption class="sr-only">Elevator pit cleaning starting prices</caption><thead><tr><th scope="col">Pits</th><th scope="col">Starting price (before HST)</th></tr></thead><tbody><tr><td>Single pit (up to 4 inches of water)</td><td>From $1,500</td></tr><tr><td>Double pit</td><td>From $2,500</td></tr><tr><td>Triple pit</td><td>From $3,500</td></tr><tr><td>Four pits</td><td>From $4,500</td></tr></tbody></table>
<h2>Why elevator companies use a specialist</h2>
<ul class="ticks"><li>Coordinated with your mechanics and lock-out procedures</li><li>Water removal, cleaning and sanitizing in one visit</li><li>$5M liability insurance and WSIB clearance</li><li>24/7 emergency line for urgent pump-outs</li><li>Multi-pit and multi-building programs quoted on request</li></ul>
<p>See the full <a href="/elevator-pit-cleaning/">elevator pit cleaning service</a>, our <a href="/elevator-pit-water-removal/">water removal</a> service and the <a href="/guides/elevator-pit-cleaning-guide/">elevator pit cleaning guide</a>.</p>'''
    _aud_page(ELEV_URL, [("Home", "/"), ("Industries", "/industries/"), ("Elevator Companies", ELEV_URL)], "For Elevator Service Companies",
              "Elevator Pit Cleaning for Elevator Companies in the GTA",
              "A specialist pit-cleaning partner for elevator service and maintenance companies in Toronto and the GTA.",
              "elevator-pit-pressure-washing",
              "Living Water cleans and sanitizes elevator pits as a partner to elevator service companies across Toronto and the GTA, from $1,500 per single pit, coordinated with your mechanics and lock-out procedures, with $5M liability insurance, WSIB clearance and 24/7 emergency response.",
              elev_sections, ["elevator-pit-cleaning-toronto", "elevator-pit-buffer-cleaning", "elevator-pit-springs-cleaned", "condo-elevator-pit-clean-out-before-1", "condo-elevator-pit-clean-out-after-1", "condo-elevator-pit-clean-out-3"],
              ELEV_FAQS, "Elevator Pit Cleaning for Elevator Companies | GTA",
              "Elevator pit cleaning partner for elevator service companies in the GTA. From $1,500 per pit, COI + WSIB, 24/7 emergency response.",
              [("/elevator-pit-cleaning/", "Elevator pit cleaning"), ("/elevator-pit-water-removal/", "Elevator pit water removal"), ("/guides/elevator-pit-cleaning-guide/", "Elevator pit guide"), ("/pressure-washing-prices-toronto/", "Pricing")])


audience_pages()

# ---- Local heritage landing page: Vaughan & King City (GSC: "historical restoration vaughan" 43 impr pos 30,
# "heritage masonry restoration vaughan", "historical brick restoration vaughan", "historical restoration king city").
# Municipal facts verified Dec 11 2026 on vaughan.ca (four HCDs; villages amalgamated 1974; KNHCD heritage styles) and king.ca (heritage register, permit process).
HV_URL = "/heritage-restoration-vaughan/"
HV_FAQS = [
    ("Who does heritage masonry cleaning in Vaughan?",
     "Living Water Pressure Wash Services is based in Vaughan and has cleaned and restored brick, stone and historic buildings since 1998. We work in Kleinburg, Woodbridge, Maple, Thornhill and King City with low-pressure steam, poultices, tested cleaners and low-pressure soda or micro blasting, always after a test patch. Call (416) 663-8000."),
    ("Do I need a heritage permit to clean a building in Vaughan?",
     "It depends on the property. Vaughan has four Heritage Conservation Districts (Kleinburg-Nashville, Maple, Thornhill and Woodbridge), and properties in them or individually designated under the Ontario Heritage Act may need approval for exterior changes. Ask the City of Vaughan's heritage planning staff before cleaning or paint removal; we can provide test patches and a written scope for the review."),
    ("What about heritage properties in King City and King Township?",
     "King Township keeps a heritage register of designated and listed properties, and designated properties go through a heritage permit process for alterations. Check with the Township's heritage planning staff, then we can prepare a test patch for approval."),
    ("Who does heritage masonry cleaning in King City?",
     "Living Water Pressure Wash Services, based next door in Vaughan and working since 1998, cleans heritage brick and stone in King City, Nobleton and Schomberg. Work starts with a hidden test patch and uses low-pressure steam, poultices, tested cleaners or low-pressure soda and micro blasting. It is $5M insured and WSIB covered: call (416) 663-8000."),
    ("Is brick restoration the same as brick repair?",
     "No. Restoring brick by cleaning removes soot, paint, salts and growth from masonry that is still sound. Cracked, loose or spalled brick and missing mortar need repair by a mason. Some buildings need both, and we point out damaged areas when we quote the cleaning."),
    ("Can you remove paint from old brick without damaging it?",
     "Usually, yes. We test first, then use paint strippers applied under sheeting, low-pressure rinsing, or low-pressure soda or micro blasting. Paint on older buildings can contain lead, so it is tested before removal and handled with containment."),
    ("Is pressure washing safe for heritage brick?",
     "High-pressure washing and coarse sandblasting are not used on soft historic brick and stone, because they strip the fired face and let water in. Heritage cleaning relies on the gentlest method that works, proven on a hidden test patch."),
    ("How much does heritage restoration cost?",
     "Every heritage job is quoted individually after a site visit or photo review, because the price depends on the surface, the staining or coating, access, the method and any approvals. You get a fixed written price before work starts."),
]


def heritage_vaughan_page():
    sections = '''<h2>Vaughan's four heritage conservation districts</h2>
<p>The City of Vaughan grew out of historic villages that were brought together in 1974. Four of them are now Heritage Conservation Districts under the Ontario Heritage Act: <strong>Kleinburg-Nashville, Maple, Thornhill and Woodbridge</strong>. Their buildings range from early 1800s Georgian houses to Victorian Gothic Revival homes, with farmhouses and barns in the countryside around them.</p>
<p>Most of that masonry is softer and more porous than modern brick and stone. Its fired outer face is what keeps water out, so the cleaning method matters more than the cleaning power.</p>
<h2>How we clean heritage brick and stone</h2>
<ul class="ticks"><li><strong>Test patch first</strong> on a hidden area, so you, your architect or heritage consultant, or city staff can approve the method and the result before the full wall</li>
<li><strong>Low-pressure steam</strong> for soot, grime and organic growth, with no abrasion</li>
<li><strong>Poultices and tested masonry cleaners</strong> for staining, applied to a pre-wetted wall and rinsed thoroughly</li>
<li><strong>Low-pressure soda or micro blasting</strong> only for coatings that cleaners will not remove</li>
<li><strong>Lead-safe paint removal</strong>: older paint is tested, then removed with containment and proper disposal</li></ul>
<p>High-pressure washing and coarse sandblasting are not used on historic masonry. For the full background, read our guide to <a href="/guides/cleaning-heritage-brick-and-stone-toronto/">cleaning heritage brick and stone</a> and see our main <a href="/historical-remediation/">heritage and historical restoration</a> service.</p>
<h2>Heritage permits and approvals in Vaughan and King</h2>
<p>If a property is individually designated (Part IV of the Ontario Heritage Act) or sits inside a Heritage Conservation District (Part V), exterior alterations can need a heritage permit. Whether cleaning or paint removal counts depends on the work and the property, so ask the City of Vaughan's heritage planning staff, or King Township's heritage planning staff for King City, Nobleton and Schomberg, before work starts. We support that review with a test patch, before-and-after photos and a written scope and method with your quote.</p>
<h2>Heritage masonry in King City and King Township</h2>
<p>King City, Nobleton and Schomberg are a short drive from our Vaughan base, so we can visit the property, look at the wall and set up a test patch without a long lead time. On older country properties, the brick house is often only part of the job. Stone foundations, garden walls, steps, chimneys and outbuildings age differently, and each may need its own method.</p>
<p>If the property is designated, or you are not sure whether it is on the Township's heritage register, ask King Township's heritage planning staff before any exterior work. We can then plan the test patch around what they need to see.</p>
<h2>Brick restoration or brick repair: which does your wall need?</h2>
<p>People use "brick restoration" for two different jobs. A quick look at the wall usually tells you which one to ask for, and some buildings need both.</p>
<table><thead><tr><th>What you see</th><th>What it needs</th></tr></thead><tbody>
<tr><td>Black soot, grime, moss or algae on sound brick</td><td>Heritage cleaning: steam or a tested cleaner at low pressure</td></tr>
<tr><td>Peeling or old paint over brick</td><td><a href="/paint-removal/">Paint removal</a>, with a lead test first</td></tr>
<tr><td>White, powdery salts</td><td><a href="/efflorescence-removal/">Efflorescence removal</a>, plus finding where the water gets in</td></tr>
<tr><td>Crumbling or missing mortar</td><td>Repointing by a mason, with a lime mortar soft enough for old brick</td></tr>
<tr><td>Cracked, loose or impact-damaged brick, or faces popping off</td><td>Repair or replacement by a heritage mason</td></tr>
</tbody></table>
<p>Where a wall needs both, cleaning often comes before repointing so the new mortar can be matched to the clean colour. The exception is a wall with open joints, where water could get inside: those are dealt with first. We point out loose or damaged areas during the quote so you can plan the order.</p>
<h2>When to book heritage masonry cleaning</h2>
<p>Exterior wet cleaning of soft historic brick waits for above-freezing weather, because water left in the wall can freeze and break the face. Use the winter for the assessment, photos, lead testing and any heritage approval, so the work can start in spring. Interior brick, such as fireplaces and exposed walls, can be cleaned year-round.</p>
<h2>What affects the cost of heritage restoration</h2>
<ul class="ticks"><li><strong>Material and condition</strong>: soft brick, fieldstone and cut stone each limit how the work can be done</li><li><strong>What is coming off</strong>: soot is simpler than several layers of paint, and lead paint needs containment</li><li><strong>Height and access</strong>, including lifts or scaffolding</li><li><strong>Test patches and approvals</strong> the owner, consultant or municipality asks for</li></ul>
<p>Send photos of each side of the building with a close-up of the problem, and we will reply with the next step towards a free fixed written quote. To see how a finished job looks, visit our <a href="/projects/limestone-mansion-restoration/">limestone mansion</a> and <a href="/projects/victorian-red-brick-house-exterior-cleaning/">Victorian red brick house</a> projects.</p>
<h2>What we restore</h2>
<ul class="ticks cols"><li>Heritage brick homes and storefronts</li><li>Fieldstone and cut-stone walls and foundations</li><li>Churches, halls and institutional buildings</li><li>Painted brick returned to bare masonry</li><li>Efflorescence and salt staining</li><li>Soot, carbon and biological growth</li><li>Stone steps, sills and monuments</li><li>Metal railings, fences and ironwork</li></ul>
<p>Related services: <a href="/paint-removal/">paint removal</a>, <a href="/brick-cleaning-paint-removal/">brick cleaning</a>, <a href="/efflorescence-removal/">efflorescence removal</a>, <a href="/stone-restoration/">stone restoration</a> and <a href="/metal-restoration/">metal restoration</a>.</p>
<h2>Close to home in Vaughan</h2>
<p>Our office is at 130 Cook's Mill Crescent in Vaughan, so Kleinburg, Woodbridge, Maple, Thornhill, Concord and King City are short trips for site visits, test patches and follow-ups. We also clean heritage masonry in <a href="/pressure-washing-richmond-hill/">Richmond Hill</a>, <a href="/pressure-washing-markham/">Markham</a>, <a href="/pressure-washing-newmarket-aurora/">Newmarket and Aurora</a> and across <a href="/pressure-washing-toronto/">Toronto</a>. See all <a href="/pressure-washing-vaughan/">pressure washing services in Vaughan</a>.</p>'''
    figs = ["heritage-facade-restoration-after", "yellow-brick-heritage-building-cleaning", "brick-heritage-building-with-arched-door",
            "limestone-wall-hand-cleaning", "heritage-red-brick-building-cleaning", "heritage-building-contained-blasting"]
    _aud_page(HV_URL,
              [("Home", "/"), ("Services", "/power-washing-services/"), ("Historical Remediation", "/historical-remediation/"), ("Vaughan & King City", HV_URL)],
              "Heritage Restoration · Vaughan",
              "Heritage Masonry &amp; Historical Restoration in Vaughan and King City",
              "Test-first cleaning and restoration for heritage brick and stone in Kleinburg, Woodbridge, Maple, Thornhill and King City.",
              "heritage-facade-restoration-after",
              "Living Water Pressure Wash Services, based in Vaughan and working since 1998, cleans and restores heritage brick, stone and historic buildings in Vaughan's Kleinburg-Nashville, Maple, Thornhill and Woodbridge heritage districts and in King City, using test patches, low-pressure steam, poultices, tested masonry cleaners and low-pressure soda or micro blasting instead of high pressure. $5M insured, WSIB covered, free fixed written quotes.",
              sections, figs, HV_FAQS,
              "Heritage Restoration Vaughan & King City | Masonry Cleaning",
              "Heritage masonry cleaning and historical brick restoration in Vaughan, Kleinburg and King City. Test patch first, low-pressure methods, free fixed quotes.",
              [("/historical-remediation/", "Heritage & historical restoration"), ("/guides/cleaning-heritage-brick-and-stone-toronto/", "Heritage cleaning guide"),
               ("/paint-removal/", "Paint removal"), ("/pressure-washing-vaughan/", "Pressure washing in Vaughan"), ("/projects/limestone-mansion-restoration/", "Limestone mansion case study")])


heritage_vaughan_page()

# ---- Outdoor venue & event clean-up landing page (owner request Dec 14 2026: large outdoor venue event clean-ups,
# concerts, festivals). Framed as a service; no claims of specific past events. Scheduling (overnight/weekends),
# hot water, gum/grease removal, COI + WSIB, drainage planning are existing stated facts on the site.
EV_URL = "/outdoor-event-venue-cleanup/"
EV_FAQS = [
    ("Who does pressure washing for outdoor event clean-up in Toronto?",
     "Living Water Pressure Wash Services pressure washes outdoor venues and event sites across Toronto and the GTA, before events and after them: plazas, patios, walkways, concourses, seating areas and parking lots. Based in Vaughan, working since 1998, $5M insured and WSIB covered. Call (416) 663-8000 for a free fixed written quote."),
    ("Can you clean between days of a multi-day festival or concert series?",
     "Yes, that can be planned. Work can be scheduled overnight, early in the morning or on weekends, so paved areas can be washed down between event days. Tell us the event dates and the access windows when you ask for a quote."),
    ("What do you remove after an event?",
     "Spilled food and drink, grease around food vendor and barbecue areas, gum, sticky residue and ground-in dirt from foot traffic on concrete, pavers, interlock, stone and asphalt. Hot water is used for grease, and the pressure is matched to each surface."),
    ("Where does the wash water go?",
     "Grease and cleaning residue must not run into storm drains. We plan how wash water will be directed or recovered during the site walk, based on the site's drainage and the local rules."),
    ("Do you provide insurance and WSIB paperwork for event sites?",
     "Yes. We carry $5 million in commercial general liability insurance and WSIB coverage, and supply a Certificate of Insurance and WSIB clearance with the quote."),
    ("How is event clean-up pressure washing priced?",
     "Each site is quoted individually: the area and surfaces, how heavily they are soiled, the access windows, water supply, drainage and time on site. You get a fixed written price before work starts."),
]


def event_cleanup_page():
    sections = '''<h2>Outdoor venues and event sites we clean</h2>
<ul class="ticks cols"><li>Outdoor concert venues and amphitheatres</li><li>Festival and fair grounds</li><li>Stadium, arena and civic plazas</li><li>Public squares and street-event areas</li><li>Wedding and banquet venues with outdoor space</li><li>Golf and country clubs</li><li>Wineries and estate venues</li><li>Restaurant and hotel patios</li></ul>
<h2>Before the event: get the site guest-ready</h2>
<ul class="ticks"><li><strong>Plazas, patios and walkways</strong> washed of dirt, algae and staining</li>
<li><strong>Entrances, steps and building fronts</strong> in brick, stone or concrete</li>
<li><strong>Concrete seating, stairs and concourses</strong></li>
<li><strong>Parking lots and drop-off areas</strong></li>
<li><strong>Interlock and pavers</strong> cleaned, and re-sanded and sealed where needed (see <a href="/paver-stone-sealing/">paver sealing</a>)</li>
<li><strong>Graffiti</strong> removed from walls and hard surfaces (see <a href="/graffiti-removal/">graffiti removal</a>)</li></ul>
<h2>After the event: wash-down and clean-up</h2>
<p>Once the crowd has gone and the litter has been picked up, what is left on the ground is the hard part: spilled drinks and food, grease around food vendors and barbecues, gum, sticky residue and a film of dirt from thousands of feet. Left in place it stains, smells and becomes a slip hazard.</p>
<ul class="ticks"><li><strong>Hot-water pressure washing</strong> to cut grease and sugary residue</li>
<li><strong>Gum removal</strong> from high-traffic paving</li>
<li><strong>Surface-matched pressure</strong> for concrete, pavers, natural stone and asphalt, so joints and soft stone are not damaged</li>
<li><strong>Wash-downs between event days</strong>, scheduled overnight or early in the morning</li></ul>
<h2>Planned around your event calendar</h2>
<p>Work can be scheduled overnight, early in the morning or on weekends, so it does not clash with set-up, performances or guests. When you ask for a quote, tell us:</p>
<ul class="ticks"><li>The event dates and the time windows when the site is free</li><li>The areas and surfaces to be cleaned, with a site plan or photos if you have them</li><li>Where water can be drawn from, and where the drains are</li><li>Any access limits, such as stages, fencing or vendor set-ups that stay in place</li></ul>
<h2>Wash water, drainage and paperwork</h2>
<p>Grease and cleaning residue must not run into storm drains, so we plan how wash water will be directed or recovered during the site walk. Every job comes with a fixed written quote, a Certificate of Insurance ($5 million commercial general liability) and WSIB clearance.</p>
<h2>Across Toronto and the GTA</h2>
<p>Living Water is based in Vaughan and works across <a href="/pressure-washing-toronto/">Toronto</a> and the GTA, including <a href="/pressure-washing-mississauga/">Mississauga</a>, <a href="/pressure-washing-brampton/">Brampton</a>, <a href="/pressure-washing-markham/">Markham</a>, <a href="/pressure-washing-vaughan/">Vaughan</a>, <a href="/pressure-washing-oakville/">Oakville</a> and <a href="/pressure-washing-hamilton/">Hamilton</a>. For year-round property work, see <a href="/commercial-power-washing/">commercial pressure washing</a> and <a href="/parking-garage-cleaning/">parking garage cleaning</a>.</p>'''
    figs = ["crew-washing-a-plaza", "paver-plaza-during-washing", "paver-plaza-after-pressure-washing",
            "sidewalk-and-bench-steam-cleaning", "storefront-sidewalk-hot-water-cleaning-1", "large-patterned-paver-patio-with-raised-steps-after-cleaning"]
    _aud_page(EV_URL,
              [("Home", "/"), ("Services", "/power-washing-services/"), ("Commercial Pressure Washing", "/commercial-power-washing/"), ("Outdoor Event & Venue Clean-Up", EV_URL)],
              "Outdoor Venues · Events",
              "Outdoor Event &amp; Venue Clean-Up Pressure Washing in Toronto",
              "Plazas, patios, walkways and seating areas washed before guests arrive and after the crowd leaves, for concerts, festivals and outdoor events.",
              "hot-water-washing-of-a-plaza",
              "Living Water Pressure Wash Services, based in Vaughan and working since 1998, pressure washes outdoor venues and event sites across Toronto and the GTA, before events and after them. Crews clean plazas, patios, walkways, concourses, concrete seating and parking lots, and wash down spilled food and drink, grease and gum with hot-water equipment, scheduled overnight, early in the morning or on weekends around the event calendar. $5M insured, WSIB covered, free fixed written quotes.",
              sections, figs, EV_FAQS,
              "Event Clean-Up Pressure Washing Toronto | Outdoor Venues",
              "Pressure washing for outdoor venues and events in Toronto and the GTA: plazas, patios and seating washed before guests arrive and after the crowd leaves.",
              [("/commercial-power-washing/", "Commercial pressure washing"), ("/graffiti-removal/", "Graffiti removal"), ("/paver-stone-sealing/", "Paver sealing"),
               ("/parking-garage-cleaning/", "Parking garage cleaning"), ("/contact/", "Get a free quote")])


event_cleanup_page()
