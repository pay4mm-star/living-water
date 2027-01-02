"""City landing pages + expert guides (GEO content hub)."""

# slug, name, region, neighbourhoods, intro paragraphs, priority services, hero, nearby
CITIES = [
    dict(slug="toronto", name="Toronto", region="City of Toronto",
         hoods=["The Annex", "Cabbagetown", "Leslieville", "The Beaches", "Rosedale", "Forest Hill", "Yorkville", "Liberty Village", "Downtown core"],
         intro=["Toronto's older neighbourhoods are built from soft Victorian and Edwardian red brick, sandstone and limestone — materials that are easily scarred by a rental pressure washer. Downtown, storefronts, condo podiums and heritage facades collect soot, gum and graffiti that need the right chemistry, not more pressure.",
                "Living Water has worked across the city since 1998 — on homes, heritage facades, commercial plazas and condo garages. We bring hot-water units, soda and micro blasting, and boom-lift-certified crews for multi-storey work."],
         services=["historical-remediation", "brick-cleaning-paint-removal", "paint-removal", "graffiti-removal", "commercial-power-washing", "residential-power-washing", "elevator-pit-cleaning"],
         extra="""<h2>Which pressure washing service does your Toronto property need?</h2>
<p>Toronto properties vary a great deal, so the right method depends on the surface, not the address. These are the jobs we are called for most often in the city:</p>
<ul class="ticks">
<li><strong>Houses, driveways and patios:</strong> <a href="/residential-power-washing/">residential power washing</a>, <a href="/driveway-interlock-cleaning/">driveway and interlock cleaning</a> and <a href="/paver-stone-sealing/">interlock and stone sealing</a>.</li>
<li><strong>Brick, stone and heritage facades:</strong> <a href="/brick-cleaning-paint-removal/">brick cleaning</a>, <a href="/stone-restoration/">stone cleaning and restoration</a> and <a href="/historical-remediation/">heritage restoration</a> with the gentlest method that works.</li>
<li><strong>White salt bloom on brick, concrete or stone:</strong> <a href="/efflorescence-removal/">efflorescence removal</a>.</li>
<li><strong>Storefronts, plazas and office buildings:</strong> <a href="/commercial-power-washing/">commercial power washing</a>, scheduled around your hours.</li>
<li><strong>Condo garages, dumpster areas and elevator pits:</strong> <a href="/parking-garage-cleaning/">parking garage cleaning</a>, <a href="/elevator-pit-cleaning/">elevator pit cleaning</a> and <a href="/elevator-pit-water-removal/">24/7 elevator pit water removal</a>.</li>
<li><strong>Tags and paint on walls:</strong> <a href="/graffiti-removal/">graffiti removal</a> and <a href="/paint-removal/">paint removal</a>.</li>
<li><strong>Factories, warehouses and equipment:</strong> <a href="/industrial-power-washing/">industrial power washing</a> and <a href="/heavy-equipment-washing/">heavy equipment washing</a>.</li>
</ul>
<h2>How a pressure washing job in Toronto works</h2>
<ol>
<li><strong>Free quote.</strong> Call (416) 663-8000 or use the <a href="/contact/#quote">quote form</a>. We confirm the surface, the access and the area, and send a fixed written quote.</li>
<li><strong>Method chosen for the surface.</strong> Soft wash, hot-water pressure, steam or media blasting, matched to the material so soft brick and old stone are not damaged.</li>
<li><strong>Protection and set-up.</strong> We protect plants, doors and nearby surfaces, and book after-hours work for commercial sites.</li>
<li><strong>Cleaning and finishing.</strong> The surface is cleaned, rinsed and checked with you, and sealed afterwards if you asked for sealing.</li>
</ol>
<h2>When to book pressure washing in Toronto</h2>
<p>Most Toronto owners book in spring, once the winter salt has stopped, to remove salt residue, algae and grime before the season outdoors; a second wash in fall clears leaves, moss and debris before freeze-up. Condo and commercial properties often put garages, entrances and walkways on a seasonal schedule. See our guides to <a href="/guides/spring-pressure-washing-checklist-toronto/">spring pressure washing in Toronto</a> and <a href="/guides/how-often-to-pressure-wash-ontario/">how often to pressure wash in Ontario</a>. Emergencies such as water in an elevator pit, fire or flooding are handled around the clock on <a href="tel:+16478334343">(647) 833-4343</a>.</p>
<h2>Insured, WSIB-covered and based just north of the city</h2>
<p>Living Water has served Toronto from its Vaughan base since 1998. We carry $5M liability insurance and WSIB coverage, and can send a Certificate of Insurance and WSIB clearance before a commercial job. Read our <a href="/reviews/">Google reviews</a>, see <a href="/pressure-washing-prices-toronto/">how pressure washing is priced</a> or <a href="/about-us/">learn about the company</a>.</p>""",
         faqs=[("How do I choose the best pressure washing company in Toronto?",
                "Ask for a fixed written quote, a Certificate of Insurance and a WSIB clearance before work starts, check the company's Google reviews and years in business, and make sure the method suits the surface: hot water for grease and salt, soft washing for siding and roofs, and gentle methods for older brick and stone. Living Water Pressure Wash Services Ltd. has served Toronto from Vaughan since 1998, carries $5M liability insurance and WSIB coverage, and gives free fixed written quotes."),
               ("Do you handle commercial pressure washing in Toronto?",
                "Yes. We wash plazas, storefronts, office buildings, condo entrances, underground parking garages, loading docks and industrial sites across Toronto with hot-water equipment, and book after-hours or overnight work so tenants and customers are not disrupted.")],
         hero="heritage-red-brick-building-cleaning", nearby=["north-york", "scarborough", "etobicoke", "vaughan"]),
    dict(slug="north-york", name="North York", region="City of Toronto",
         title="Pressure Washing Services North York | Condos & Graffiti",
         desc="Pressure washing services in North York for homes, condos, garages and storefronts, plus graffiti removal. Since 1998, $5M insured, 4.9★ Google. Free quotes.",
         hoods=["Willowdale", "York Mills", "Bayview Village", "Don Mills", "Hoggs Hollow", "Bathurst Manor", "Downsview", "Newtonbrook", "Armour Heights"],
         intro=["North York mixes 1950s bungalows in Don Mills and Bathurst Manor with large custom homes in York Mills, Bayview Village and Hoggs Hollow — many finished in natural stone, precast and wide interlock driveways that stain, green over and bloom with efflorescence.",
                "Along Yonge Street, condo towers, parking garages and retail podiums need regular commercial washing and elevator pit maintenance. Living Water serves North York homes, condominium corporations and commercial properties every week."],
         services=["residential-power-washing", "efflorescence-removal", "stone-restoration", "elevator-pit-cleaning", "commercial-power-washing", "brick-cleaning-paint-removal", "paint-removal"],
         extra="""<h2>Condo garages and graffiti removal in North York</h2>
<p>For condominium corporations and property managers along the Yonge, Sheppard and Finch corridors, we wash <a href="/parking-garage-cleaning/">underground parking garages</a> zone by zone overnight or on weekends, removing winter salt and oil and flushing drains, and clean <a href="/elevator-pit-cleaning/">elevator pits</a> on the same visit. See our <a href="/condo-property-manager-pressure-washing-toronto/">condo and property manager services</a>.</p>
<p>North York is part of the City of Toronto, so the city's graffiti bylaw applies: owners and occupants must keep property free of graffiti, and the city can issue a Notice of Violation with a deadline to remove it. Our <a href="/graffiti-removal/">graffiti removal</a> service takes tags off brick, stone, concrete and metal on storefronts, plazas, walls and fences, matching the method to the surface.</p>
<h2>Commercial pressure washing in North York</h2>
<p>For North York plazas, storefronts, offices and restaurants, Living Water provides <a href="/commercial-power-washing/">commercial pressure washing</a>: sidewalks, entrances, patios, dumpster pads and facades, using hot water on gum and grease and lower pressure on signage, painted surfaces and older masonry. Work can be done overnight, early in the morning or on weekends so the business stays open. Warehouses and shops around Downsview can book <a href="/warehouse-cleaning/">warehouse cleaning</a> and <a href="/loading-dock-cleaning/">loading dock cleaning</a>, which continue indoors through the winter, and equipment yards can have excavators, loaders and cranes cleaned on site with <a href="/heavy-equipment-washing/">heavy equipment washing</a>.</p>
<p>For an emergency rather than a planned clean, such as a burst pipe, flood or fire in Willowdale or elsewhere in North York, see <a href="/disaster-restoration/">24/7 fire and water damage restoration</a> or call (647) 833-4343. If the water has reached the elevator shaft, start with <a href="/elevator-pit-water-removal/">elevator pit water removal</a>, on the same 24/7 line.</p>
<p>We are a Vaughan-based contractor working since 1998, with $5M liability insurance and WSIB coverage, and we send a Certificate of Insurance and WSIB clearance with every commercial quote.</p>""",
         faqs=[("Who does commercial pressure washing in North York?",
                "Living Water Pressure Wash Services, based in Vaughan, has provided commercial pressure washing across the GTA since 1998. In North York we wash storefronts, plazas, offices, condo buildings, parking garages and loading docks, after hours if needed, with $5M liability insurance, WSIB coverage and a free fixed written quote.")],
         hero="estate-home-driveway-washing", nearby=["toronto", "vaughan", "richmond-hill", "markham"]),
    dict(slug="scarborough", name="Scarborough", region="City of Toronto",
         hoods=["Agincourt", "Guildwood", "Highland Creek", "Malvern", "Scarborough Village", "Birch Cliff", "Cliffside", "Wexford", "L'Amoreaux"],
         intro=["Scarborough's post-war bungalows and split-levels, interlock driveways and backyard patios take a beating from road salt, shade and moss — especially near the Bluffs and the Rouge Valley's mature tree canopy.",
                "Its plazas, industrial parks and institutional buildings also need commercial pressure washing, graffiti removal and degreasing. Living Water serves Scarborough homeowners, property managers and industrial clients with fixed written quotes."],
         services=["residential-power-washing", "commercial-power-washing", "graffiti-removal", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "brick-cleaning-paint-removal", "paint-removal", "elevator-pit-cleaning"],
         hero="parking-lot-pressure-washing-crew", nearby=["toronto", "markham", "pickering", "north-york"],
         extra="""<h2>Roof moss removal and industrial cleaning in Scarborough</h2>
<p>Homes near the Bluffs, Guildwood, Highland Creek and the Rouge Valley sit under mature trees, so shaded roof slopes stay damp and grow moss, algae and lichen. Living Water provides <a href="/roof-cleaning/">roof moss removal by low-pressure soft washing</a> for asphalt shingle, cedar shake, tile and metal roofs: no high-pressure wand on shingles, landscaping pre-wet and protected, and gutters cleared. Roofs are treated in spring and fall, not in icy conditions, and winter enquiries can still get a free fixed written quote.</p>
<p>For Scarborough's industrial parks, warehouses and plants, our <a href="/industrial-power-washing/">industrial pressure washing</a> covers hot-water degreasing of floors, loading docks and equipment, hydro jetting and <a href="/heavy-equipment-washing/">heavy equipment and fleet washing</a>, scheduled after hours or around a shutdown (see our <a href="/guides/plant-shutdown-cleaning-checklist/">plant shutdown cleaning checklist</a>). Wash water handling is planned at the site walk. Living Water has worked since 1998, carries $5M liability insurance and WSIB coverage, and gives free fixed written quotes: call (416) 663-8000.</p>
<p>Two parts of an industrial building have their own pages with more detail: <a href="/warehouse-cleaning/">warehouse cleaning</a> for indoor floors and aisles, and <a href="/loading-dock-cleaning/">loading dock cleaning</a> for dock floors, aprons and trench drains. Indoor floors and enclosed docks around Progress Avenue and Highway 401 can be washed all winter.</p>
<h2>Plaza washing and graffiti removal in Scarborough</h2>
<p>Plazas along Kennedy, Sheppard, Lawrence and Kingston Road collect gum, grease and tags. We wash sidewalks, storefronts, dumpster pads and drive lanes with hot water as part of <a href="/commercial-power-washing/">commercial pressure washing</a>, early in the morning or after hours so tenants can open on time, and property managers can put several plazas on one seasonal or monthly schedule.</p>
<p>Scarborough falls under the City of Toronto graffiti bylaw, so the owner or occupant has to keep the property free of graffiti and can be given a deadline to remove it. Our <a href="/graffiti-removal/">graffiti removal</a> service takes tags off brick, block, metal doors and glass, usually within the same week, with before-and-after photos you can keep on file.</p>
""",
         faqs=[("Who does commercial pressure washing in Scarborough?",
                "Living Water Pressure Wash Services, a Vaughan-based contractor working since 1998, washes plazas, storefronts, warehouses, loading docks and parking garages in Scarborough with hot-water equipment, after hours if needed. We carry $5M liability insurance and WSIB coverage and give a free fixed written quote."),
               ("How fast can you remove graffiti in Scarborough?",
                "Usually within the same week, and sooner for offensive tags. Send photos to info@livingwater-pws.com, with the deadline if you have received a City of Toronto notice, and we will reply with a free fixed written quote.")]),
    dict(slug="etobicoke", name="Etobicoke", region="City of Toronto",
         hoods=["The Kingsway", "Islington Village", "Mimico", "Long Branch", "Humber Bay Shores", "Alderwood", "Markland Wood", "Rexdale", "Humber Valley"],
         intro=["Etobicoke ranges from Tudor-revival stone and brick homes in the Kingsway and Humber Valley to lakeside condos at Humber Bay Shores and industrial land along Highway 427.",
                "Natural stone, flagstone walkways and heritage brick need gentle, surface-specific cleaning, while warehouses and plants need degreasing and hydro jetting. Living Water handles both — residential, commercial and industrial — across Etobicoke."],
         services=["stone-restoration", "residential-power-washing", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "commercial-power-washing", "brick-cleaning-paint-removal", "paint-removal", "elevator-pit-cleaning"],
         extra="""<h2>Commercial and industrial pressure washing in Etobicoke</h2>
<p>For plazas, storefronts and office buildings along The Queensway, Bloor Street West and Kipling Avenue, and for warehouses and plants near Highway 427 and in Rexdale, Living Water provides <a href="/commercial-power-washing/">commercial pressure washing</a> with hot-water equipment and after-hours scheduling. Industrial sites get <a href="/industrial-power-washing/">industrial power washing</a> and <a href="/heavy-equipment-washing/">heavy equipment washing</a>, rusted steel and old coatings can be stripped on site by our <a href="/sandblasting-services/">mobile sandblasting</a> units, and lakeside condo buildings at Humber Bay Shores can book <a href="/parking-garage-cleaning/">underground parking garage cleaning</a> and <a href="/elevator-pit-cleaning/">elevator pit cleaning</a> through our <a href="/condo-property-manager-pressure-washing-toronto/">condo and property manager service</a>.</p>
<p>Tagged storefronts, walls and fences in Etobicoke fall under the same City of Toronto graffiti bylaw as downtown. Our <a href="/graffiti-removal/">graffiti removal</a> crew matches the remover to the brick, concrete, stone or metal and usually comes within the same week.</p>
<p>We have worked from our Vaughan base since 1998, carry $5M liability insurance and WSIB coverage, and send a Certificate of Insurance and WSIB clearance with a free fixed written quote. Call <a href="tel:+14166638000">(416) 663-8000</a>.</p>
<h2>Stone, brick and stucco cleaning for Etobicoke homes</h2>
<p>Many homes in the Kingsway and Humber Valley mix natural stone, brick and stucco on the same wall, and each one needs a different clean. We identify the materials first, test a small hidden area, and use the gentlest method that works.</p>
<ul class="ticks"><li><strong>Limestone and other natural stone:</strong> pH-appropriate cleaner, soft brushing and a low-pressure rinse. Acids, including vinegar and brick acid, can etch limestone. See <a href="/stone-restoration/">stone cleaning and restoration</a>.</li>
<li><strong>Older brick:</strong> soft brick and old mortar are cleaned at low pressure, and paint or soot is tested before anything is removed. See <a href="/brick-cleaning-paint-removal/">brick cleaning and paint removal</a>.</li>
<li><strong>Stucco:</strong> soft washed, so algae and dirt come off without forcing water behind the finish. Our <a href="/guides/how-to-clean-stucco/">stucco cleaning guide</a> explains why.</li>
<li><strong>Flagstone walkways and patios:</strong> the joints are checked first, then washed with controlled pressure along the stone.</li></ul>
<h2>Warehouse and loading dock washing in Rexdale and along Highway 427</h2>
<p>Forklift tire marks, hydraulic oil and winter road salt are the usual problems in Etobicoke's industrial buildings. We wash indoor floors one zone at a time with hot water and degreaser, and take a few dock doors out of use at a time so shipping and receiving can carry on. Work can be booked after hours or on weekends. Details are on our <a href="/warehouse-cleaning/">warehouse floor cleaning</a> and <a href="/loading-dock-cleaning/">loading dock cleaning</a> pages.</p>""",
         faqs=[("Can you clean a stone or brick house in Etobicoke without damaging it?",
                "Yes, by matching the method to the material. We test a small hidden area first, then use low pressure and a cleaner suited to that stone or brick. Limestone is kept away from acids, and soft older brick and mortar are never blasted at high pressure."),
               ("Do you wash warehouse floors and loading docks in Rexdale?",
                "Yes. We wash indoor warehouse floors and loading docks in Rexdale and along Highway 427 with hot water and degreaser, one zone or a few dock doors at a time, after hours or on weekends if that suits your shifts."),
               ("Do you offer commercial pressure washing in Etobicoke?",
                "Yes. We clean plazas, storefronts, office buildings, condo garages, loading docks and industrial sites across Etobicoke, including Rexdale and the Highway 427 corridor, with hot-water equipment and after-hours scheduling.")],
         hero="stone-house-exterior-cleaning", nearby=["toronto", "mississauga", "vaughan", "north-york"]),
    dict(slug="mississauga", name="Mississauga", region="Peel Region",
         hoods=["Port Credit", "Lorne Park", "Streetsville", "Meadowvale", "Erin Mills", "Clarkson", "Malton", "City Centre", "Churchill Meadows"],
         intro=["Mississauga has lakefront homes in Port Credit and Lorne Park, newer subdivisions across Churchill Meadows and Meadowvale, and one of Canada's largest concentrations of warehouses and logistics facilities around Pearson Airport.",
                "Living Water provides residential pressure washing and interlock cleaning for Mississauga homeowners, and industrial pressure washing, sandblasting and commercial maintenance for plants, distribution centres and retail properties."],
         services=["industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "commercial-power-washing", "residential-power-washing", "sandblasting-services", "efflorescence-removal", "elevator-pit-cleaning"],
         hero="industrial-pressure-washing-crew-gta", nearby=["etobicoke", "brampton", "oakville", "toronto"],
         extra="""<h2>Commercial pressure washing in Mississauga</h2>
<p>For Mississauga retail plazas, office buildings, restaurants and condo buildings, Living Water provides <a href="/commercial-power-washing/">commercial pressure washing</a>: storefronts, sidewalks, patios, dumpster pads and drive lanes cleaned with hot water to lift gum, grease and oil, early in the morning or after hours so the business stays open. Underground and multi-level garages are covered by <a href="/parking-garage-cleaning/">parking garage pressure washing</a>, and tags on walls and signs by <a href="/graffiti-removal/">graffiti removal</a>.</p>
<p>Property managers can book a seasonal or monthly schedule for one site or several. Our Vaughan-based crew has worked across the GTA since 1998, carries $5M liability insurance and WSIB coverage, and sends a Certificate of Insurance with every commercial quote. Warehouses and plants near Pearson are covered by <a href="/industrial-power-washing/">industrial pressure washing</a>.</p>
<h2>Warehouse and loading dock cleaning in Mississauga</h2>
<p>Around Pearson Airport, Malton and Meadowvale, the usual problems are forklift tire marks, hydraulic oil and the road salt trucks bring in all winter. We deep clean <a href="/warehouse-cleaning/">warehouse floors</a> with hot water and degreaser, one zone at a time between shifts or on weekends, and wash <a href="/loading-dock-cleaning/">loading docks</a> a few doors at a time so receiving keeps working. This is periodic heavy cleaning on top of your daily sweeping, not janitorial service. Oil-stained shop and factory slabs are covered by <a href="/industrial-floor-cleaning/">industrial floor cleaning</a>, and contractors and rental yards can have machines degreased on site: see <a href="/heavy-equipment-washing/">heavy equipment washing</a>.</p>
<h2>Condo parking garage cleaning in Mississauga</h2>
<p>For condo towers around City Centre and Port Credit, we wash <a href="/parking-garage-cleaning/">underground parking garages</a> level by level, overnight or on weekends, with loose grit removed first, drains flushed as each zone is finished and notice templates for residents. April and May, once road salting has stopped, is the main season, so winter is a good time to arrange the site visit and get a fixed written quote in front of the board. <a href="/elevator-pit-cleaning/">Elevator pits</a> can be cleaned on the same booking.</p>""",
         faqs=[("Do you clean warehouses and loading docks in Mississauga?",
                "Yes. Living Water, a Vaughan-based contractor working since 1998, deep cleans warehouse floors, loading docks and yards in Mississauga with hot-water pressure washing and degreasers, in zones after hours or between shifts. We carry $5M liability insurance and WSIB coverage and send both certificates with a free fixed written quote."),
               ("Who cleans condo parking garages in Mississauga?",
                "Living Water Pressure Wash Services washes condo parking garages in Mississauga: ramps, drive aisles, stalls, curbs and drains, one level at a time, overnight or on weekends. Property managers get a site visit, a free fixed written quote, resident notice templates and before-and-after photos for the board.")]),
    dict(slug="brampton", name="Brampton", region="Peel Region",
         hoods=["Downtown Brampton", "Bramalea", "Springdale", "Mount Pleasant", "Heart Lake", "Castlemore", "Credit Valley", "Fletcher's Meadow", "Sandringham-Wellington"],
         intro=["Much of Brampton's housing is newer construction, and new brick, precast and stone commonly develop white efflorescence and mortar staining in the first few years. Interlock driveways and steps in subdivisions like Castlemore and Credit Valley also need regular cleaning and resanding.",
                "Brampton is also a major logistics and manufacturing hub. Living Water serves homeowners and builders with efflorescence removal and post-construction cleaning, and industrial clients with pressure washing and degreasing."],
         services=["efflorescence-removal", "residential-power-washing", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "commercial-power-washing", "brick-cleaning-paint-removal", "paint-removal", "sandblasting-services"],
         hero="new-build-construction-cleanup", nearby=["mississauga", "vaughan", "etobicoke", "oakville"],
         extra="""<h2>Industrial and warehouse pressure washing in Brampton</h2>
<p>For Brampton's warehouses, distribution centres and plants, Living Water provides <a href="/industrial-power-washing/">industrial pressure washing and hydro jetting</a>: hot-water washing of warehouse floors, loading docks, walls and yards, tank and silo cleaning, and degreasing. Machinery and fleets are covered by our <a href="/heavy-equipment-washing/">heavy equipment washing</a> service, and retail plazas and parking lots by <a href="/commercial-power-washing/">commercial pressure washing</a>. Work is planned around your shifts, after hours if needed, by a Vaughan-based crew working since 1998 with $5M liability insurance and WSIB coverage.</p>
<p>Builders finishing new homes and townhomes in Brampton can see <a href="/masonry-cleaning-for-home-builders/">masonry cleaning for home builders</a> for post-construction brick, stone and precast cleaning.</p>
<h2>Efflorescence removal and interlock cleaning in Brampton</h2>
<p>White, chalky deposits on the brick, precast steps or pavers of a newer Brampton home are usually efflorescence: salts carried to the surface by moisture as the masonry dries. New masonry often blooms for its first season or so. Living Water tests a masonry cleaner on each material, then pre-wets, cleans and rinses at controlled pressure; see <a href="/efflorescence-removal/">efflorescence removal</a>.</p>
<p>For driveways, walkways and patios in Castlemore, Credit Valley and Mount Pleasant, we provide <a href="/driveway-interlock-cleaning/">interlock and driveway cleaning</a> with joint re-sanding, and <a href="/paver-stone-sealing/">paver sealing</a> once the surface is clean, dry and free of efflorescence. Exterior work is booked for above-freezing weather, and quotes can be arranged from photos over the winter.</p>
<h2>Roof, siding and driveway washing for Brampton homes</h2>
<p>In the older, tree-lined parts of Brampton, shade keeps north-facing roof slopes damp and moss follows. We treat it with a low-pressure soft wash, never a high-pressure wand: see <a href="/roof-cleaning/">roof cleaning and moss removal</a>. Walls, decks, interlock and the driveway can be done on the same visit, working from the top down, as part of <a href="/residential-power-washing/">residential pressure washing</a>. Exterior house washing is booked for spring through fall, and every job starts with a free fixed written quote.</p>""",
         faqs=[("Why is there white powder on my new brick or interlock in Brampton?",
                "It is most likely efflorescence, a salt deposit left when moisture moves through new brick, precast or pavers and evaporates. It is common in the first few years of a new home and can return while moisture keeps moving through the material. Living Water, a Vaughan-based contractor working since 1998, removes it in Brampton with a tested masonry cleaner and a controlled rinse, and gives a free fixed written quote.")]),
    dict(slug="vaughan", name="Vaughan", region="York Region",
         hoods=["Woodbridge", "Maple", "Kleinburg", "Thornhill", "Concord", "Vaughan Metropolitan Centre", "Vellore Village", "Patterson", "Sonoma Heights"],
         intro=["Vaughan's large custom homes in Woodbridge, Kleinburg and Maple often feature natural stone facades, precast details, wide interlock driveways and pool decks — surfaces that need careful cleaning and sealing to keep their colour.",
                "Concord and the Highway 400/407 corridor are home to manufacturing and distribution facilities. Living Water serves Vaughan homeowners, builders and industrial clients, including post-construction clean-up and efflorescence removal on new builds."],
         services=["residential-power-washing", "stone-restoration", "efflorescence-removal", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "sandblasting-services", "elevator-pit-cleaning", "paver-stone-sealing"],
         faqs=[("Who does interlock cleaning and sealing in Vaughan?",
                "Living Water Pressure Wash Services Ltd. is based at 130 Cook's Mill Cres in Vaughan and has cleaned and sealed interlock driveways, walkways and pool decks in Woodbridge, Maple, Kleinburg, Thornhill and the rest of Vaughan since 1998. The crew washes with hot water, treats efflorescence, re-sands the joints with polymeric sand and applies a breathable sealer, with $5M liability insurance and WSIB coverage."),
               ("How much does interlock sealing cost in Vaughan?",
                "Interlock wash, sand and seal starts at $3.50 per square foot plus HST. Use the interlock cleaning and sealing cost calculator for an estimate, then get a free fixed written quote."),
               ("When can interlock be sealed in Vaughan?",
                "From spring through fall. Sealer needs a clean, fully dried surface and suitable temperatures, so the pavers are washed, treated for efflorescence and re-sanded first, then sealed once dry. Living Water gives free fixed written quotes year-round: call (416) 663-8000."),
               ("Do you remove oil stains, rust and weeds before sealing interlock in Vaughan?",
                "Yes. Oil and rust stains are pre-treated, weedy joints are flushed out and re-sanded with polymeric sand, and efflorescence is treated before any sealer goes on, because sealer applied over stains, salts or damp pavers traps them."),
               ("Do you repair sunken interlock in Vaughan?",
                "Yes. We lift the sunken pavers, correct the base underneath and set them back level, then wash, re-sand and seal so the repaired area is finished with the rest of the driveway. Re-levelling is quoted separately from the $3.50 per square foot wash, sand and seal price, in a free fixed written quote."),
               ("Can I book interlock sealing in Vaughan during the winter?",
                "Yes, you can get the quote now. Sealing itself is done from spring through fall on clean, dry pavers, but quotes are free and fixed in writing all year, so many Vaughan homeowners book their spring wash, sand and seal over the winter. Call (416) 663-8000.")],
         extra="""<h2>Interlock cleaning and sealing in Vaughan</h2>
<p>Living Water Pressure Wash Services cleans and seals interlock in Vaughan from its base at 130 Cook's Mill Cres, and has done so since 1998, with $5M liability insurance and WSIB coverage. Wide interlock driveways, walkways and pool decks are common in Woodbridge, Maple, Kleinburg and Thornhill, so these are jobs close to home: we deep clean with hot water, check for and treat efflorescence, re-sand the joints with polymeric sand, let the pavers dry, then apply a breathable sealer suited to the stone and the finish you want.</p>
<p>Most Vaughan homeowners choose between a natural (matte) finish that looks like clean, unsealed stone and an enhanced wet-look finish that deepens colour; natural stone usually gets a breathable penetrating sealer. Sealer needs a clean, completely dry surface and suitable temperatures, so exterior sealing is done from spring through fall, while quotes are free all year.</p>
<p>Interlock wash, sand and seal starts at <a href="/interlock-wash-sand-seal-3-50-per-sq-ft/">$3.50 per square foot</a> before HST, and you can estimate your area with the <a href="/interlock-cleaning-sealing-cost-calculator/">interlock cleaning and sealing cost calculator</a>. See <a href="/paver-stone-sealing/">paver and stone sealing</a> for how sealing works, or <a href="/driveway-interlock-cleaning/">driveway and interlock cleaning</a> if you only need a wash. If part of the driveway has sunk, we also lift and re-level the pavers before they are cleaned and sealed. Quotes are free and fixed in writing.</p><h2>Heritage brick and stone in Kleinburg, Woodbridge, Maple and Thornhill</h2>
<p>Vaughan has four heritage conservation districts, and older brick and stone there needs gentler, test-first cleaning than modern masonry. See <a href="/heritage-restoration-vaughan/">heritage masonry cleaning and historical restoration in Vaughan</a>.</p>
<h2>Industrial pressure washing and metal cleaning in Concord and Vaughan</h2>
<p>Vaughan's plants, shops and warehouses in Concord and along the Highway 400 and 407 corridor are the closest industrial sites to our base. We provide <a href="/industrial-power-washing/">industrial pressure washing</a> for floors, docks, tanks and equipment, scheduled around shifts or a planned shutdown, and <a href="/metal-restoration/">metal cleaning and rust removal</a> for steel, stainless steel and aluminium that has to be cleaned or prepared for coating. Each job starts with a site walk and a free fixed written quote, with our $5M liability certificate and WSIB clearance.</p>
""",
         hero="modern-stone-home-exterior-clean", nearby=["north-york", "richmond-hill", "brampton", "toronto"]),
    dict(slug="markham", name="Markham", region="York Region",
         hoods=["Unionville", "Markham Village", "Cornell", "Cathedraltown", "Berczy Village", "Angus Glen", "Thornhill", "Milliken", "Wismer"],
         intro=["Markham combines heritage main streets in Unionville and Markham Village with newer communities like Cornell and Cathedraltown, and a large base of office and technology campuses.",
                "Living Water offers gentle heritage-appropriate cleaning for older brick and stone, efflorescence removal and interlock cleaning for newer homes, and scheduled commercial washing for offices, plazas and condominiums across Markham."],
         services=["residential-power-washing", "commercial-power-washing", "historical-remediation", "efflorescence-removal", "elevator-pit-cleaning", "graffiti-removal"],
         extra="""<h2>Heritage brick cleaning in Unionville and Markham Village</h2>
<p>Older brick and stone on the main streets of Unionville and Markham Village is softer than modern masonry, so it needs <a href="/historical-remediation/">heritage brick cleaning</a> rather than high-pressure washing: low-pressure steam, poultices and tested cleaners, with a test patch on a hidden area first. Old paint is removed with tested strippers or low-pressure soda or micro blasting; see <a href="/paint-removal/">paint removal</a>. Read <a href="/guides/cleaning-heritage-brick-and-stone-toronto/">cleaning heritage brick and stone</a> for what to avoid.</p>
<p>Newer homes in Cornell, Cathedraltown and Berczy Village are more likely to need <a href="/efflorescence-removal/">efflorescence removal</a>, <a href="/driveway-interlock-cleaning/">interlock cleaning</a>, a general <a href="/brick-cleaning-paint-removal/">brick wash</a> or <a href="/deck-fence-cleaning/">deck and fence cleaning</a> before staining season. Our Vaughan-based crew has worked across York Region since 1998, carries $5M liability insurance and WSIB coverage, and gives free fixed written quotes.</p>
<h2>Commercial pressure washing for Markham offices, plazas and condos</h2>
<p>Office and technology campuses along Highway 7 and Woodbine Avenue, retail plazas and condo buildings all collect the same things: gum at the doors, grease around the bins, and winter salt and oil where people park. Living Water provides <a href="/commercial-power-washing/">commercial pressure washing</a> after hours or on weekends, so staff, tenants and customers are not walking around the work.</p>
<ul class="ticks">
<li><strong>Entrances and walkways:</strong> hot water lifts gum, grease and salt film from concrete and pavers.</li>
<li><strong>Parking areas:</strong> outdoor lots washed with hot water, and <a href="/parking-garage-cleaning/">parking garage cleaning</a> one zone at a time below grade.</li>
<li><strong>Loading and garbage areas:</strong> <a href="/loading-dock-cleaning/">loading docks</a> and dumpster pads, degreased and rinsed.</li>
<li><strong>Tagged walls and signs:</strong> <a href="/graffiti-removal/">graffiti removal</a>, matched to the brick, concrete, glass or metal.</li>
<li><strong>Elevator pits:</strong> <a href="/elevator-pit-cleaning/">elevator pit cleaning</a> from $1,500 for a single pit with up to 4 inches of water.</li>
</ul>
<p>Property managers can get a Certificate of Insurance and WSIB clearance with the quote. See our <a href="/condo-property-manager-pressure-washing-toronto/">condo and property manager services</a>.</p>
<h2>Interlock driveways and patios in Markham</h2>
<p>Interlock that has gone green, lost its joint sand or picked up tire marks can usually be brought back without replacing it. We wash it, refill the joints with polymeric sand and seal it for $3.50 per square foot plus HST. Pavers that have sunk can be lifted and re-levelled first, which is quoted separately. Compare the options on our <a href="/driveway-interlock-cleaning/">driveway and interlock cleaning</a> page, or estimate your own area with the <a href="/interlock-cleaning-sealing-cost-calculator/">interlock cost calculator</a>.</p>""",
         faqs=[("Who does commercial pressure washing in Markham?",
                "Living Water Pressure Wash Services, based in Vaughan, washes offices, plazas, condo buildings, parking garages and loading docks in Markham. Work can be booked after hours or on weekends. We have worked in the GTA since 1998, carry $5M liability insurance and WSIB coverage, and give free fixed written quotes."),
               ("How much does interlock cleaning and sealing cost in Markham?",
                "Washing, polymeric sanding and sealing costs $3.50 per square foot plus HST, so a 500 square foot driveway is $1,750 plus HST. Lifting and re-levelling sunken pavers is quoted separately."),
               ("Can you clean old brick in Unionville without damaging it?",
                "Yes. Soft older brick is cleaned with low-pressure steam, poultices or tested cleaners, never a high-pressure wand, and we try the method on a small hidden area before doing the wall.")],
         hero="custom-home-exterior-washing", nearby=["richmond-hill", "scarborough", "north-york", "pickering"]),
    dict(slug="richmond-hill", name="Richmond Hill", region="York Region",
         hoods=["Oak Ridges", "Bayview Hill", "Mill Pond", "Richmond Hill Village", "Jefferson", "Westbrook", "Elgin Mills", "Langstaff", "South Richvale"],
         intro=["Richmond Hill's estate homes in Bayview Hill, South Richvale and Oak Ridges feature natural stone, limestone trim, large interlock driveways and pool surrounds — high-value surfaces where the wrong pressure or acid can cause permanent damage.",
                "Living Water cleans and seals stone, removes efflorescence and moss, and maintains condos, plazas and commercial buildings along Yonge Street and Highway 7."],
         services=["residential-power-washing", "stone-restoration", "efflorescence-removal", "commercial-power-washing", "brick-cleaning-paint-removal", "paint-removal", "elevator-pit-cleaning"],
         extra="""<h2>Condo elevator pit and parking garage cleaning in Richmond Hill</h2>
<p>Condo towers and commercial buildings along Yonge Street, Highway 7 and the Langstaff area need the same below-grade maintenance as downtown buildings. Living Water's <a href="/elevator-pit-cleaning/">elevator pit cleaning</a> removes water, sludge, oil and debris, degreases and sanitizes the pit, and is coordinated with your elevator company's technician, who locks out the car and grants access. Pricing is published: from $1,500 for a single pit (up to 4 inches of water), $2,500 for a double pit and $3,500 for a triple pit. Flooded pits are covered by <a href="/elevator-pit-water-removal/">elevator pit water removal</a>.</p>
<p>For underground garages, our <a href="/parking-garage-cleaning/">parking garage cleaning</a> uses hot water to lift winter salt, oil and grime from ramps, drive aisles and stalls, scheduled after hours to keep residents moving. Property managers can see how we work with boards and management companies on our <a href="/condo-property-manager-pressure-washing-toronto/">condo and property manager page</a>. Every job comes with $5M liability insurance, WSIB coverage and a free fixed written quote.</p>
<h2>Brick, deck and patio cleaning for Richmond Hill homes</h2>
<p>Around the house, we wash brick with a test patch first (<a href="/brick-cleaning-paint-removal/">brick cleaning</a>), clean wood and composite decks at low pressure so they are ready to stain (<a href="/deck-fence-cleaning/">deck and fence cleaning</a>), and look after stone patios and pool surrounds (<a href="/stone-restoration/">stone restoration</a>). Exterior work like this is best booked for spring through fall.</p>
<h2>Commercial pressure washing in Richmond Hill</h2>
<p>For plazas, offices and storefronts along Yonge Street and Highway 7, we provide <a href="/commercial-power-washing/">commercial building and parking lot pressure washing</a>: facades, entrances, sidewalks, gum and grease, dumpster pads and drive lanes. Work is done in sections, early in the morning, overnight or on weekends, so tenants and customers can still get in. A Certificate of Insurance and WSIB clearance come with the quote.</p>
<h2>Interlock driveway cleaning in Richmond Hill</h2>
<p>The large interlock driveways in Bayview Hill, South Richvale and Oak Ridges collect moss, oil and road salt in the joints. Our <a href="/driveway-interlock-cleaning/">interlock and driveway cleaning</a> uses a hot-water surface cleaner, then fresh polymeric sand, with sealing if you want it. Wash, sand and seal starts at <a href="/interlock-wash-sand-seal-3-50-per-sq-ft/">$3.50 per square foot before HST</a>.</p>""",
         faqs=[("Do you clean elevator pits in Richmond Hill condos?", "Yes. Living Water cleans elevator pits in Richmond Hill condo and commercial buildings, coordinated with your elevator company's technician. Pricing starts at $1,500 for a single pit (up to 4 inches of water), $2,500 for a double pit and $3,500 for a triple pit, with $5M liability insurance and WSIB coverage. Call (416) 663-8000 for a free fixed written quote.")],
         hero="estate-home-exterior-restoration", nearby=["markham", "vaughan", "north-york", "toronto"]),
    dict(slug="oakville", name="Oakville", region="Halton Region",
         hoods=["Old Oakville", "Bronte", "Glen Abbey", "Joshua Creek", "Kerr Village", "Clearview", "Eastlake", "River Oaks", "Morrison"],
         intro=["Oakville's lakefront estates in Eastlake, Morrison and Old Oakville are finished in natural stone, limestone and premium brick, with large stone patios and pool decks exposed to lake-effect moisture and algae.",
                "Living Water brings gentle stone restoration, soft washing and sealing to Oakville homes, and commercial washing to plazas and businesses in Kerr Village, Bronte and Glen Abbey."],
         services=["stone-restoration", "residential-power-washing", "efflorescence-removal", "brick-cleaning-paint-removal", "paint-removal", "commercial-power-washing", "metal-restoration"],
         hero="stone-patio-cleaning-after", nearby=["burlington", "mississauga", "brampton", "etobicoke"],
         extra="""<h2>Roof moss removal and patio care in Oakville</h2>
<p>Mature trees in Old Oakville, Glen Abbey and Joshua Creek keep many roofs shaded and damp, which is where moss, algae and lichen take hold. Living Water provides <a href="/roof-cleaning/">roof moss removal by low-pressure soft washing</a> for asphalt shingle, cedar shake, tile and metal roofs, with no high-pressure wand on the roof and landscaping pre-wet and protected. Roofs are treated in spring and fall, not in icy conditions.</p>
<p>For lakefront stone patios, pool decks and interlock driveways, see <a href="/stone-restoration/">stone restoration</a>, <a href="/paver-stone-sealing/">paver and stone sealing</a> and our <a href="/interlock-wash-sand-seal-3-50-per-sq-ft/">interlock wash, sand and seal at $3.50 per sq ft</a>. White salt marks on brick, precast or stone are handled as <a href="/efflorescence-removal/">efflorescence removal</a>, with the cleaner tested on each material first. Every Oakville job gets a free fixed written quote: call (416) 663-8000.</p>
<h2>Commercial washing and elevator pit cleaning in Oakville</h2>
<p>For storefronts and plazas in Kerr Village, Bronte and Glen Abbey, Living Water provides <a href="/commercial-power-washing/">commercial pressure washing</a> of sidewalks, patios, entrances, dumpster pads and facades, early in the morning, overnight or on weekends so the business stays open.</p>
<p>For condo and office buildings, we clean <a href="/elevator-pit-cleaning/">elevator pits</a> from $1,500 for a single pit before HST, booked with your elevator contractor, and wash <a href="/parking-garage-cleaning/">underground parking garages</a>. Both are indoors, so they can be done through the winter. A Certificate of Insurance ($5M liability) and WSIB clearance come with every quote.</p>""",
         faqs=[("Do you clean elevator pits and parking garages in Oakville?",
                "Yes. Living Water, a Vaughan-based contractor working since 1998, cleans elevator pits and parking garages for condo boards, property managers and commercial buildings in Oakville, after hours if needed. Elevator pit cleaning starts at $1,500 for a single pit with up to 4 inches of water, before HST. We carry $5M liability insurance and WSIB coverage and confirm a fixed written quote first.")]),
    dict(slug="burlington", name="Burlington", region="Halton Region",
         hoods=["Downtown Burlington", "Aldershot", "Roseland", "Tyandaga", "Alton Village", "Millcroft", "Orchard", "Headon Forest", "Shoreacres"],
         intro=["Burlington's lakeside neighbourhoods like Roseland and Shoreacres, and newer communities like Alton Village and the Orchard, share the same problems: algae on shaded siding, moss on roofs and staining on interlock and stone.",
                "Living Water provides residential soft washing and pressure washing, stone cleaning and commercial maintenance across Burlington, and serves industrial clients along the QEW and Highway 403."],
         services=["residential-power-washing", "stone-restoration", "commercial-power-washing", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "efflorescence-removal", "graffiti-removal"],
         title="Power Washing Services Burlington | Pressure Washing",
         desc="Power washing services in Burlington: homes, interlock, roofs, stone and commercial buildings. Hot water, $5M insured, WSIB covered. Free fixed quotes.",
         extra="""<h2>Power washing services in Burlington</h2>
<p>Living Water provides power washing and pressure washing in Burlington for homes, condos and commercial properties, using hot-water equipment where grease, oil or salt needs it and lower-pressure soft washing where siding, roofs and mortar need it. Typical Burlington jobs include <a href="/residential-power-washing/">residential power washing</a> of driveways, interlock, patios and siding, <a href="/roof-cleaning/">roof moss removal</a> in shaded lakeside neighbourhoods, <a href="/stone-restoration/">stone cleaning</a>, and <a href="/commercial-power-washing/">commercial pressure washing</a> and <a href="/industrial-power-washing/">industrial cleaning</a> near the QEW and Highway 403.</p>
<p>Every job gets a free, fixed written quote, and we send our $5M liability certificate and WSIB clearance with it. See <a href="/pressure-washing-prices-toronto/">pressure washing prices</a> or call (416) 663-8000.</p>
<h2>Interlock cleaning and sealing in Alton Village, Millcroft and the Orchard</h2>
<p>Many driveways, walkways and patios in Burlington's newer neighbourhoods, such as Alton Village, Millcroft, the Orchard and Headon Forest, are interlocking pavers that have lost their joint sand and picked up weeds, moss and oil stains. Living Water's interlock wash, sand and seal is <a href="/interlock-wash-sand-seal-3-50-per-sq-ft/">$3.50 per square foot plus HST</a>: a hot-water surface-cleaner wash that removes dirt, moss and algae, the old joint sand flushed out, re-sanding with polymeric sand, and a protective sealer applied once the pavers are fully dry. Use the <a href="/interlock-cleaning-sealing-cost-calculator/">interlock cost calculator</a> for an estimate, or see <a href="/driveway-interlock-cleaning/">driveway and interlock cleaning</a> and <a href="/paver-stone-sealing/">paver and stone sealing</a>.</p>
<p>Late summer and early fall are ideal for sealing because pavers dry quickly. In winter, Burlington homeowners can still book an assessment and a free fixed written quote for the coming season. Living Water Pressure Wash Services has worked across the GTA since 1998 with $5M liability insurance and WSIB coverage: call (416) 663-8000 or email info@livingwater-pws.com.</p>""",
         faqs=[("How much does interlock cleaning and sealing cost in Burlington?",
                "Living Water's interlock wash, sand and seal is $3.50 per square foot plus HST in Burlington and across the GTA. It includes a hot-water surface-cleaner wash, flushing out the old joint sand, re-sanding with polymeric sand and a protective sealer once the pavers are dry. Call (416) 663-8000 for a free fixed written quote.")],
         hero="roof-moss-removal-soft-wash", nearby=["oakville", "hamilton", "mississauga", "brampton"]),
    dict(slug="oshawa", name="Oshawa", region="Durham Region",
         hoods=["Downtown Oshawa", "Northglen", "Kedron", "Windfields", "Lakeview", "Samac", "Eastdale", "Taunton", "O'Neill"],
         intro=["Oshawa has a historic downtown of century-old brick commercial buildings, established neighbourhoods near Lakeview and O'Neill, and fast-growing north-end communities like Windfields and Kedron.",
                "Its industrial base also needs heavy-duty cleaning. Living Water provides heritage brick cleaning and paint removal downtown, residential washing across Oshawa, and industrial pressure washing, hydro jetting and sandblasting for plants and equipment."],
         services=["industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "brick-cleaning-paint-removal", "paint-removal", "historical-remediation", "residential-power-washing", "sandblasting-services", "commercial-power-washing"],
         extra="""<h2>Heritage brick cleaning and industrial cleaning in Oshawa</h2>
<p>Living Water Pressure Wash Services, a Vaughan-based contractor working since 1998, cleans in Oshawa with $5M liability insurance and WSIB coverage. Two kinds of work come up most often here:</p>
<ul class="ticks"><li><strong>Downtown century brick:</strong> older commercial buildings in Downtown Oshawa often have soot-darkened or painted brick. Old brick is softer than modern brick, so we test a small hidden area first and use the gentlest method that works: low-pressure steam, poultices, tested chemical cleaners, or soda and micro blasting at low pressure. High-pressure washing and coarse sandblasting are avoided on soft historic brick. Paint on older buildings can contain lead and is tested before stripping (<a href="/historical-remediation/">heritage restoration</a>, <a href="/brick-cleaning-paint-removal/">brick cleaning and paint removal</a>).</li><li><strong>Plants and equipment:</strong> manufacturing and automotive facilities need hot-water degreasing, hydro jetting and blasting for floors, tanks, machinery and fleets (<a href="/industrial-power-washing/">industrial pressure washing</a>, <a href="/heavy-equipment-washing/">heavy equipment washing</a>). Industrial and interior work runs year-round and can be scheduled after hours or during shutdowns.</li></ul>
<p>Exterior brick cleaning is booked when temperatures are above freezing; in winter you can still get the free assessment and a fixed written quote. Call (416) 663-8000 or email info@livingwater-pws.com.</p>
""",
         faqs=[("Do you clean heritage brick in downtown Oshawa?",
                "Yes. Living Water cleans century-old brick on Downtown Oshawa buildings with low-pressure steam, poultices, tested cleaners or low-pressure soda and micro blasting, after a small test patch. High-pressure washing and coarse sandblasting are avoided on soft historic brick. Every job gets a free fixed written quote: call (416) 663-8000.")],
         hero="yellow-brick-heritage-building-cleaning", nearby=["pickering", "scarborough", "markham", "toronto"]),
    dict(slug="pickering", name="Pickering & Ajax", region="Durham Region",
         hoods=["Bay Ridges", "Liverpool", "Amberlea", "Rouge Park", "Duffin Heights", "Seaton", "Ajax Pickering Village", "South Ajax", "Northeast Ajax"],
         intro=["Pickering and Ajax have lakeside neighbourhoods like Bay Ridges and South Ajax alongside new communities in Duffin Heights and Seaton, where new brick and precast often show efflorescence and construction staining.",
                "Living Water serves Pickering and Ajax homeowners with driveway, interlock, siding and roof cleaning, and commercial and industrial clients with pressure washing, graffiti removal and degreasing."],
         services=["residential-power-washing", "efflorescence-removal", "commercial-power-washing", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "graffiti-removal", "brick-cleaning-paint-removal", "paint-removal"],
         extra="""<h2>Graffiti removal and efflorescence cleaning in Pickering and Ajax</h2>
<p>Plazas and storefronts along Kingston Road and Bayly Street get tagged, and new brick and precast in Seaton, Duffin Heights and Northeast Ajax often shows white efflorescence in its first years. Living Water handles both. For <a href="/graffiti-removal/">graffiti removal</a> we match the remover to the surface (brick, concrete, stone, metal or glass), test a small area, then rinse with controlled pressure so the tag does not leave a ghost, and we can apply an anti-graffiti coating on walls that are hit again and again. Work can be done early in the morning or after hours so stores stay open.</p>
<p>For <a href="/efflorescence-removal/">efflorescence removal</a> we test a masonry cleaner on each material, then pre-wet, clean and rinse at controlled pressure. Deposits that keep coming back after rain usually point to a moisture problem to fix first, such as gutters, downspouts or grading. Builders and site supers can see how we clean new homes on the <a href="/masonry-cleaning-for-home-builders/">masonry cleaning for home builders</a> page.</p>
<p>We have worked since 1998, carry $5M liability insurance and WSIB coverage, and give every Pickering and Ajax job a free, fixed written quote, usually from photos. Call (416) 663-8000 or email info@livingwater-pws.com.</p>
<h2>Driveway, siding and roof cleaning for Pickering and Ajax homes</h2>
<p>Homes near the water in Bay Ridges and South Ajax, and shaded lots around Rouge Park, tend to grow green algae and moss on whatever stays damp. Most houses need more than one method, so we match each surface on the same visit.</p>
<ul class="ticks">
<li><strong>Interlock and driveways:</strong> hot-water <a href="/driveway-interlock-cleaning/">driveway and interlock cleaning</a>, with joints refilled and pavers sealed if you want them protected.</li>
<li><strong>Siding, stucco and soffits:</strong> a low-pressure <a href="/house-washing/">house wash</a>, so water is not pushed behind the siding.</li>
<li><strong>Roofs with moss or black streaks:</strong> soft-wash <a href="/roof-cleaning/">roof cleaning</a>, never a pressure washer on shingles.</li>
</ul>
<h2>Industrial and warehouse washing in Pickering and Ajax</h2>
<p>For plants, warehouses and equipment yards near Highway 401 and Bayly Street, we degrease and wash <a href="/warehouse-cleaning/">warehouse floors</a>, <a href="/loading-dock-cleaning/">loading docks</a> and <a href="/heavy-equipment-washing/">heavy equipment</a> on site with hot water. Floors are done one zone at a time, after hours or on weekends if needed, so shipping can carry on. Indoor floors and enclosed docks can be washed all winter.</p>""",
         faqs=[("Do you wash warehouses and loading docks in Pickering and Ajax?",
                "Yes. We wash warehouse floors, loading docks and heavy equipment on site in Pickering and Ajax with hot water and degreaser. Work is done in zones, after hours or on weekends if needed, and indoor areas can be cleaned through the winter."),
               ("Can you remove white stains from new brick in Seaton or Duffin Heights?",
                "Yes. White deposits on new brick are usually efflorescence, which is salt carried out by moisture. We test a masonry cleaner on a small area, pre-wet the wall, clean it and rinse at controlled pressure. If the salts keep returning, the moisture source needs to be fixed first.")],
         hero="garden-stone-pathway-cleaned", nearby=["scarborough", "oshawa", "markham", "toronto"]),
    dict(slug="hamilton", name="Hamilton", region="Hamilton",
         hoods=["Downtown Hamilton", "Westdale", "Durand", "Kirkendall", "Dundas", "Ancaster", "Stoney Creek", "Waterdown", "Hamilton Mountain"],
         intro=["Hamilton's Durand, Kirkendall and Westdale neighbourhoods are full of century brick and stone homes, and its downtown has many heritage commercial buildings — classic candidates for careful masonry cleaning and paint removal.",
                "Hamilton's steel and manufacturing heritage also means heavy industrial cleaning needs. Living Water travels to Hamilton for heritage, commercial and industrial projects, including sandblasting, hydro jetting and metal restoration."],
         services=["historical-remediation", "brick-cleaning-paint-removal", "paint-removal", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "sandblasting-services", "metal-restoration", "residential-power-washing"],
         title="Power Washing Services Hamilton & Dundas",
         desc="Power washing services in Hamilton, Dundas and Ancaster: heritage brick, commercial and industrial cleaning, hot water. $5M insured, WSIB. Free fixed quotes.",
         extra="""<h2>Power washing services in Hamilton, Dundas and Ancaster</h2>
<p>Living Water travels from Vaughan to Hamilton, Dundas, Ancaster, Stoney Creek and Waterdown for power washing and pressure washing, with hot-water equipment for grease, oil and salt. The work we are most often booked for here is <a href="/historical-remediation/">heritage brick cleaning</a>, <a href="/brick-cleaning-paint-removal/">brick cleaning</a> and <a href="/paint-removal/">paint removal</a> on century homes and downtown buildings, <a href="/industrial-power-washing/">industrial pressure washing</a> and <a href="/sandblasting-services/">sandblasting</a> for plants and equipment, and <a href="/metal-restoration/">metal restoration</a>. <a href="/residential-power-washing/">Residential power washing</a> can be quoted too.</p>
<p>Every job gets a free, fixed written quote with our $5M liability certificate and WSIB clearance. See <a href="/pressure-washing-prices-toronto/">pressure washing prices</a> or call (416) 663-8000.</p>
<h2>Industrial pressure washing and equipment cleaning in Hamilton</h2>
<p>For plants, warehouses, loading docks and equipment yards in Hamilton and Stoney Creek, Living Water provides <a href="/industrial-power-washing/">industrial pressure washing</a> with hot-water equipment that cuts through oil, grease and process build-up, <a href="/heavy-equipment-washing/">heavy equipment cleaning</a> on site, and <a href="/sandblasting-services/">sandblasting</a> or <a href="/metal-restoration/">rust removal</a> where coatings and corrosion have to come off. Work can be scheduled after hours, on weekends or during a planned shutdown so production keeps running; our <a href="/guides/plant-shutdown-cleaning-checklist/">plant shutdown cleaning checklist</a> covers what to plan in advance.</p>
<p>Each industrial job starts with a site walk to confirm surfaces, access, wash-water handling and timing, followed by a free fixed written quote with our $5M liability certificate and WSIB clearance. Living Water Pressure Wash Services has worked across the GTA and Hamilton since 1998: call (416) 663-8000 or email info@livingwater-pws.com.</p>""",
         faqs=[("Do you do industrial pressure washing in Hamilton?",
                "Yes. Living Water Pressure Wash Services, a Vaughan-based contractor working since 1998, travels to Hamilton and Stoney Creek for industrial pressure washing of plants, warehouses, loading docks and equipment, using hot-water equipment, with sandblasting and rust removal where needed. Work can be done after hours or during a shutdown. We carry $5M liability insurance and WSIB coverage and give free fixed written quotes: (416) 663-8000.")],
         hero="historical-building-remediation-ontario", nearby=["burlington", "oakville", "mississauga", "brampton"]),
]

GUIDES = [
    dict(slug="soft-washing-vs-pressure-washing",
         title="Soft Washing vs Pressure Washing: Which Does Your Property Need?",
         meta="Soft washing vs pressure washing, explained by a Toronto contractor: which surfaces need which method, and what goes wrong when you choose badly.",
         hero="roof-moss-washing-ladder", related=["residential-power-washing", "commercial-power-washing"],
         answer="Soft washing uses low pressure (similar to a garden hose) plus biodegradable cleaners to kill and dissolve algae, mould and mildew; pressure washing uses high-pressure water — often heated — to physically blast off dirt, oil and stains. Use soft washing on siding, stucco, roofs, painted wood and soft or heritage masonry; use pressure washing on concrete, interlock and other hard, durable surfaces.",
         body="""
<h2>What is soft washing?</h2>
<p>Soft washing applies a cleaning solution at low pressure, lets it dwell so it can break down organic growth, then rinses gently. Because the chemistry does the work, it reaches algae and mould spores that pressure alone only knocks off the surface — so results last longer.</p>
<h2>What is pressure washing?</h2>
<p>Pressure washing relies on mechanical force. Professional units deliver high pressure and high flow, and hot-water machines (often called "power washing") cut through oil, grease, gum and tire marks far faster than cold water.</p>
<h2>Which method for which surface?</h2>
<table>
<thead><tr><th>Surface</th><th>Recommended method</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Vinyl and aluminium siding</td><td>Soft wash</td><td>High pressure forces water behind panels and can crack or dent them.</td></tr>
<tr><td>Stucco and EIFS</td><td>Soft wash</td><td>Pressure can gouge the finish and drive water into the wall.</td></tr>
<tr><td>Asphalt shingle, cedar or ceramic roofs</td><td>Soft wash</td><td>Pressure strips granules, splits shakes and can void warranties.</td></tr>
<tr><td>Wood decks and fences</td><td>Low pressure / soft wash</td><td>High pressure raises and furrows the grain.</td></tr>
<tr><td>Heritage or soft brick and stone</td><td>Soft wash, steam or gentle media blasting</td><td>Pressure erodes the brick face and washes out mortar.</td></tr>
<tr><td>Concrete driveways and garage floors</td><td>Hot-water pressure wash</td><td>Durable surface; heat lifts oil and grease.</td></tr>
<tr><td>Interlock and pavers</td><td>Pressure wash with surface cleaner, then re-sand</td><td>Removes moss and staining; joints are re-filled afterwards.</td></tr>
<tr><td>Commercial sidewalks and plazas</td><td>Hot-water pressure wash</td><td>Removes gum, grease and heavy foot-traffic grime.</td></tr>
</tbody></table>
<h2>What happens when the wrong method is used?</h2>
<ul class="ticks"><li>Etched "wand marks" and stripes in concrete</li><li>Sand blown out of interlock joints, leading to weeds and shifting</li><li>Mortar washed out of brick joints, letting water in</li><li>Water forced behind siding and into window seals</li><li>Shingle granules stripped, shortening roof life</li></ul>
<h2>Most homes need both</h2>
<p>A typical GTA home combines a soft-washed house, roof and deck with a pressure-washed driveway and walkway. A professional crew will tell you which surface gets which method before work starts.</p>
""",
         faqs=[("Is soft washing as effective as pressure washing?", "For organic growth like algae, mould and mildew it is usually more effective, because the cleaner kills the growth instead of just knocking off the surface layer."),
               ("Is soft washing safe for plants?", "Professional crews pre-wet and rinse plants and use biodegradable cleaners to protect landscaping."),
               ("What is the difference between power washing and pressure washing?", "The terms are often used interchangeably; 'power washing' usually refers to pressure washing with heated water.")]),
    dict(slug="how-to-remove-efflorescence",
         title="How to Remove Efflorescence from Brick, Stone & Interlock",
         meta="What causes efflorescence on brick, stone and interlock, how professionals remove it safely, and how to stop it from coming back.",
         hero="efflorescence-removal-front-steps-before", related=["efflorescence-removal", "brick-cleaning-paint-removal"],
         answer="Efflorescence is a white, powdery salt deposit left when water moves through brick, concrete, stone or mortar and evaporates at the surface. Light, fresh efflorescence can be dry-brushed off; established deposits need a masonry cleaner suited to the material, applied to a pre-wetted surface and thoroughly rinsed. It stops returning only when the moisture source is controlled or the material finishes curing.",
         body="""
<h2>What causes efflorescence?</h2>
<p>Three things must be present: soluble salts in or behind the masonry, water to dissolve them, and a path for that water to reach the surface and evaporate. New brick, mortar, precast and concrete pavers contain more free salts, which is why new homes and new interlock often "bloom" in their first year or two.</p>
<h2>Efflorescence vs other white stains</h2>
<ul class="ticks"><li><strong>Efflorescence</strong> — powdery or crystalline, often brushes off when dry, reappears after rain.</li><li><strong>Lime run / calcium carbonate</strong> — hard white crust, often streaking from mortar joints; needs stronger treatment.</li><li><strong>Mortar smears</strong> — left from construction; removed with a properly neutralised masonry cleaner.</li></ul>
<h2>How professionals remove efflorescence</h2>
<ol class="ticks"><li><strong>Identify the material and the deposit</strong> — limestone, marble and some precast are acid-sensitive.</li><li><strong>Test a small area</strong> to confirm the cleaner will not discolour the surface.</li><li><strong>Pre-wet the surface</strong> so the cleaner stays on the face and is not drawn deep into the material.</li><li><strong>Apply the correct cleaner</strong> and agitate where needed.</li><li><strong>Rinse thoroughly</strong> with controlled pressure, and neutralise if an acid-based product was used.</li><li><strong>Address the moisture</strong> — downspouts, grading, failed caulking or missing caps.</li></ol>
<h2>Can you remove efflorescence yourself?</h2>
<p>For light, fresh efflorescence on durable brick or concrete, a careful DIY approach is reasonable:</p>
<ol class="ticks"><li><strong>Let the surface dry</strong> so the deposit is powdery.</li><li><strong>Dry-brush it off</strong> with a stiff nylon brush and sweep up the residue, rather than washing it back into the surface.</li><li><strong>Test a small hidden area</strong> before using any cleaner.</li><li><strong>Use a cleaner made for the material</strong>, diluted as directed, and rinse with plenty of clean water at low pressure.</li><li><strong>Let it dry and check</strong> before repeating, and fix leaks, downspouts or grading that keep adding water.</li></ol>
<p>Hard crusts, limestone, marble, natural stone, heritage brick and large areas are better left to a professional, because the wrong acid or pressure can etch or stain the surface. See our <a href="/efflorescence-removal/">efflorescence removal service</a> or call (416) 663-8000.</p>
<h2>How to remove efflorescence from interlock and pavers</h2>
<p>Concrete pavers and interlock are where most GTA homeowners first see efflorescence, usually as a white haze across a new driveway or patio in its first year.</p>
<ol class="ticks"><li><strong>Give new pavers time.</strong> Many paver manufacturers advise waiting a couple of months after installation before using an efflorescence cleaner, because the first blooms are part of normal curing and often weather off on their own.</li><li><strong>Dry-brush first</strong> on a dry day and sweep the powder away instead of hosing it into the joints.</li><li><strong>Use a cleaner made for concrete pavers</strong>, not straight muriatic acid, on a pre-wetted surface, working small sections and rinsing well.</li><li><strong>Check the joints.</strong> Cleaning often loosens joint sand; refill with polymeric sand once the pavers are dry. See our <a href="/guides/interlock-cleaning-and-resanding/">interlock cleaning and re-sanding guide</a>.</li><li><strong>Seal last, and only when the bloom has stopped</strong> and the pavers are fully dry. Sealing too early traps salts under the sealer and leaves a cloudy film that is hard to remove. Our <a href="/guides/interlock-paver-sealing-guide/">paver sealing guide</a> explains timing.</li></ol>
<p>If your interlock also needs re-sanding and sealing, Living Water's <a href="/interlock-wash-sand-seal-3-50-per-sq-ft/">interlock wash, sand and seal</a> is $3.50 per square foot before HST.</p>
<h2>How to remove efflorescence from brick walls and foundations</h2>
<p>On brick houses, chimneys and foundation walls, efflorescence usually shows where water is getting in: under a leaking downspout, below a window sill, at grade where soil or mulch sits against the brick, or under a cap or ledge without a drip edge.</p>
<ul class="ticks"><li>Work from the bottom up when applying cleaner and keep the wall below wet, so runs do not streak clean brick.</li><li>Protect windows, metal, landscaping and lighter stone trim from any cleaner.</li><li>Rinse at low pressure; high pressure drives water into the joints and feeds the next bloom.</li><li>Fix the water source first. Cleaning a wall that is still being soaked will bring the salts straight back.</li></ul>
<p>Older and heritage brick is softer and often laid in lime mortar, so test patches matter even more. See <a href="/guides/cleaning-heritage-brick-and-stone-toronto/">cleaning heritage brick and stone</a>.</p>
<h2>How to remove efflorescence from concrete steps, walls and floors</h2>
<p>Precast steps, retaining walls and poured concrete bloom for the same reason as brick. Outdoors, dry-brush, then use a masonry or concrete cleaner and rinse well. On basement floors and walls, efflorescence means moisture is coming through from the soil side; clean it before any paint or epoxy coating, or the coating can lift.</p>
<h2>Efflorescence or road salt?</h2>
<p>In Toronto and the GTA, winter de-icing salt leaves a similar white film on driveways, steps and the bottom of walls. Road salt sits where salt was spread or tracked and appears after winter; efflorescence comes from inside the material and can appear anywhere, including vertical walls far from any salt. Our guide to <a href="/guides/remove-road-salt-stains-concrete-interlock/">removing road salt stains</a> covers the difference in treatment.</p>
<h2>Efflorescence jobs we have done</h2>
<p>Recent Living Water efflorescence work, with before and after photos:</p>
<ul class="ticks"><li><a href="/projects/efflorescence-cleaning-on-a-black-brick-wall/">Efflorescence cleaning on a black brick wall</a>: white streaks cleaned from dark brick, restoring an even finish.</li><li><a href="/projects/efflorescence-removal-on-black-granite-stairs/">Efflorescence removal on black granite stairs</a>: efflorescence and mineral staining removed from exterior stairs and landings.</li><li><a href="/projects/precast-steps-efflorescence-removal/">Efflorescence removal on precast steps</a>: a run of precast concrete steps returned to an even dark finish.</li><li><a href="/projects/stone-wall-efflorescence-removal/">Efflorescence removal on a stone wall</a>: white mineral streaks removed from manufactured stone.</li></ul>
<h2>Mistakes to avoid</h2>
<ul class="ticks"><li>Using undiluted muriatic acid — it can burn brick, etch stone and leave new stains.</li><li>Blasting with high pressure — it drives more water in and can damage the face.</li><li>Sealing over efflorescence — it traps the salts and can cause spalling.</li></ul>
<h2>Will it come back?</h2>
<p>On new construction, efflorescence often returns a few times as the material cures, then stops. On older buildings, recurring efflorescence points to a moisture problem that should be fixed. Once the surface is clean and dry, a breathable sealer can help on pavers and some stone.</p>
""",
         faqs=[("Does vinegar remove efflorescence?", "Diluted vinegar can lift light efflorescence on durable brick, but it is acidic and can etch limestone, marble and some precast. Test first or use a product made for the specific material."),
               ("Is efflorescence harmful?", "Efflorescence itself is cosmetic, but it shows water is moving through the masonry, which can lead to freeze-thaw damage over time."),
               ("How long does efflorescence last on new pavers?", "It varies with the product, the base and the weather. Most new interlock blooms on and off through its first year or two and then stops once the free salts have worked out. Cleaning shortens how long it shows, but it can return until the curing process has finished."),
               ("Should I seal pavers after removing efflorescence?", "Only once the efflorescence has stopped and the pavers are clean and completely dry. Sealing over active efflorescence traps the salts and can leave a cloudy film under the sealer."),
               ("Is efflorescence covered under paver or stone warranties?", "Many manufacturers treat it as a natural occurrence; some use specialist contractors such as Living Water for warranty service. Check with your supplier.")]),
    dict(slug="is-sandblasting-safe-for-brick",
         title="Is Sandblasting Safe for Brick? Media Blasting Options Explained",
         meta="When sandblasting damages brick, safer options like soda, micro and dry ice blasting, and how to choose a method for paint removal.",
         hero="media-blasting-stone-technician", related=["sandblasting-services", "historical-remediation", "brick-cleaning-paint-removal"],
         answer="Traditional sandblasting with coarse abrasive at high pressure is not safe for most brick — it strips the hard outer face, exposes the soft core to water and freeze-thaw damage, and erodes mortar. Brick can be cleaned or stripped safely with gentler methods: chemical paint strippers, low-pressure micro blasting with fine media, soda blasting, steam, or dry ice blasting, chosen after a test patch.",
         body="""
<h2>Why aggressive sandblasting damages brick</h2>
<p>Clay brick is fired to create a hard, dense outer skin. Coarse abrasive at high pressure removes that skin along with the dirt or paint, leaving a rough, porous surface that absorbs water. In Ontario's freeze-thaw cycles, absorbed water expands and causes spalling — faces popping off — within a few winters.</p>
<h2>Safer blasting and cleaning options</h2>
<table>
<thead><tr><th>Method</th><th>How it works</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Chemical stripping</td><td>Stripper softens paint, removed with low-pressure rinsing</td><td>Painted brick, heritage facades</td></tr>
<tr><td>Micro blasting</td><td>Fine media at low pressure, tightly controlled</td><td>Detailed masonry, stubborn coatings</td></tr>
<tr><td>Soda blasting</td><td>Sodium bicarbonate media, softer than sand</td><td>Delicate surfaces, soot, light coatings</td></tr>
<tr><td>Dry ice blasting</td><td>Frozen CO₂ pellets that sublimate on impact</td><td>Coatings and residue with no media clean-up</td></tr>
<tr><td>Steam cleaning</td><td>Low-pressure, high-temperature water</td><td>Heritage stone and brick, organic staining</td></tr>
<tr><td>Dustless (wet) abrasive blasting</td><td>Abrasive mixed with water to control dust</td><td>Concrete, steel, pools, durable masonry</td></tr>
</tbody></table>
<h2>When is sandblasting the right choice?</h2>
<p>Abrasive blasting is excellent for steel, aluminium, concrete, pool shells, bridges, tanks and heavy coatings like epoxy. On masonry it should be limited to durable brick or concrete, at low pressure, with fine media — and always after a test panel.</p>
<h2>Questions to ask a blasting contractor</h2>
<ul class="ticks"><li>Will you do a test patch and let me approve it?</li><li>What media and pressure will you use, and why?</li><li>How will dust, runoff and neighbouring property be protected?</li><li>Are you WSIB covered and insured, and can you provide a certificate?</li></ul>
<p>For a quote on brick, concrete or metal, see our <a href="/sandblasting-services/">mobile sandblasting services in Toronto</a>.</p>
""",
         faqs=[("Can painted brick be restored to original?", "Usually, yes, with chemical stripping and gentle rinsing or micro blasting. Some paint ghosting may remain on very porous brick."),
               ("Is soda blasting safe for brick?", "Soda is much softer than sand and is often suitable for brick and stone, but pressure and nozzle distance still matter, and sodium residue must be rinsed well."),
               ("Does dustless blasting create dust?", "It greatly reduces airborne dust by wetting the media, making it better suited to occupied or urban sites.")]),
    dict(slug="how-often-to-pressure-wash-ontario",
         title="How Often Should You Pressure Wash in Ontario?",
         meta="A seasonal pressure washing schedule for GTA homes and commercial properties: what to clean in spring, summer and fall, and how often.",
         hero="living-water-van-residential-pressure-washing", related=["residential-power-washing", "commercial-power-washing"],
         answer="Most GTA homes should have driveways, walkways and interlock pressure washed once a year — ideally in spring after road salt season — with house siding and roofs soft washed every one to three years as algae appears, and decks cleaned annually before sealing. Commercial entrances, sidewalks and parking areas typically need cleaning monthly to quarterly depending on foot traffic.",
         body="""
<h2>Recommended frequency by surface</h2>
<table>
<thead><tr><th>Surface</th><th>How often</th><th>Best time</th></tr></thead>
<tbody>
<tr><td>Driveway and walkways</td><td>Every year</td><td>Spring, after salt season</td></tr>
<tr><td>Interlock and pavers</td><td>Every 1–2 years, re-sand as needed</td><td>Late spring</td></tr>
<tr><td>House siding / brick</td><td>Every 1–3 years</td><td>Spring to early fall</td></tr>
<tr><td>Roof (moss / algae)</td><td>When growth appears, typically every 2–4 years</td><td>Spring or fall</td></tr>
<tr><td>Deck and fence</td><td>Every year</td><td>Spring, before staining or sealing</td></tr>
<tr><td>Pool deck and coping</td><td>Every year</td><td>Pool opening</td></tr>
<tr><td>Commercial entrances & sidewalks</td><td>Monthly to quarterly</td><td>Year-round, off-hours</td></tr>
<tr><td>Parking garages</td><td>1–2 times per year</td><td>Spring, after salt season</td></tr>
</tbody></table>
<h2>Spring: the most important clean</h2>
<p>Road salt, sand and winter grime are corrosive to concrete and interlock and stain brick. A spring wash removes them before summer heat bakes stains in, and it is the right moment to check for frost damage, efflorescence and loose pavers.</p>
<h2>Summer: decks, patios and sealing</h2>
<p>Warm, dry weather is ideal for cleaning and sealing decks, pool coping and stone patios, which need dry surfaces to cure.</p>
<h2>Fall: before freeze-up</h2>
<p>Removing moss, leaves and organic growth in fall keeps surfaces from staying wet through winter, reducing freeze-thaw damage and slip hazards.</p>
<h2>Winter</h2>
<p>Exterior washing stops once temperatures stay below freezing, but emergency work, interior cleaning, elevator pits and industrial jobs continue year-round.</p>
""",
         faqs=[("Can you pressure wash in winter in Toronto?", "Exterior residential washing is generally avoided below freezing because water freezes on surfaces. Interior, industrial and emergency work continues year-round."),
               ("Does regular pressure washing damage concrete?", "Not when done correctly with surface cleaners at appropriate pressure. Annual cleaning helps concrete last longer by removing salt and organic growth.")]),
    dict(slug="elevator-pit-cleaning-guide",
         title="Elevator Pit Cleaning: What Building Managers Need to Know",
         meta="Why elevator pits must be kept clean, warning signs, what professional pit cleaning includes, and how to handle oil spills and floods.",
         hero="elevator-pit-pressure-washing", related=["elevator-pit-cleaning", "industrial-power-washing"],
         answer="Elevator pits collect garbage, dust, oil and water over time, creating fire, slip and environmental hazards for riders and maintenance crews. Building managers should have pits inspected during routine elevator maintenance and professionally cleaned whenever debris, oil, standing water or odours are present — and immediately after flooding or a sewage backup.",
         body="""
<h2>Why elevator pits get dirty</h2>
<p>The pit sits at the lowest point of the hoistway. Debris falls through door gaps, hydraulic and lubricating oil can leak, and groundwater, sprinkler discharge or sewage backups collect there. Because nobody sees it, contamination builds up unnoticed.</p>
<h2>Warning signs</h2>
<ul class="ticks"><li>Garbage or dust accumulation</li><li>Standing water, mud or sludge</li><li>Oil sheen or hydraulic fluid on the floor</li><li>Foul odours from the hoistway</li><li>Visible cracks or water entry</li></ul>
<h2>What professional elevator pit cleaning includes</h2>
<ol class="ticks"><li>Coordination with your elevator service provider so the elevator is locked out safely</li><li>Removal of debris, sludge and standing water</li><li>Oil spill clean-up and proper disposal of hazardous waste</li><li>Pressure washing and degreasing of the pit floor, walls and equipment</li><li>Sanitizing and deodorizing, especially after sewage backups</li><li>Crack repair and pit painting where required</li></ol>
<h2>Why use a specialist?</h2>
<p>Pit work involves confined spaces, moving equipment and contaminated waste. Elevator companies across Ontario refer pit cleaning to specialists like Living Water so their mechanics can focus on the equipment.</p>
""",
         faqs=[("Who is responsible for cleaning the elevator pit?", "Usually the building owner or property manager arranges cleaning, coordinated with the elevator maintenance contractor who controls access to the equipment."),
               ("How long does elevator pit cleaning take?", "Routine cleaning is often completed in a few hours; flood or oil spill clean-up can take longer depending on volume and disposal.")]),
    dict(slug="hiring-a-pressure-washing-contractor",
         title="How to Hire a Pressure Washing Contractor in the GTA: 10 Questions to Ask",
         meta="10 questions to ask before hiring a pressure washing contractor in the GTA: insurance, WSIB, methods, written quotes and guarantees.",
         hero="rooftop-terrace-pressure-washing-crew", related=["commercial-power-washing", "residential-power-washing"],
         answer="Before hiring a pressure washing contractor in Ontario, confirm they carry commercial general liability insurance and WSIB coverage (and can send certificates), ask how they will clean each surface and protect plants, windows and runoff, get a fixed written quote with scope and timing, and look for verifiable reviews and before-and-after photos of similar work.",
         body="""
<h2>10 questions to ask</h2>
<ol class="ticks">
<li><strong>Are you insured?</strong> Ask for a Certificate of Insurance showing commercial general liability. Living Water carries $5M.</li>
<li><strong>Are your workers covered by WSIB?</strong> In Ontario, hiring a contractor without WSIB coverage can expose the property owner to liability. Ask for a clearance certificate.</li>
<li><strong>How will you clean each surface?</strong> A professional distinguishes soft washing, hot-water pressure washing and blasting.</li>
<li><strong>Will you test first?</strong> Essential for brick, stone, heritage and paint removal.</li>
<li><strong>How will you protect plants, windows, vehicles and neighbours?</strong></li>
<li><strong>How do you manage wash water and runoff?</strong> Municipal sewer bylaws restrict what can enter storm drains.</li>
<li><strong>Is the quote fixed and in writing?</strong> It should state method, scope, timing and price.</li>
<li><strong>Do you have photos of similar jobs?</strong></li>
<li><strong>What happens if I'm not satisfied?</strong> Look for a re-clean guarantee.</li>
<li><strong>Are your crews certified for lifts and work at height?</strong> Needed for multi-storey facades.</li>
</ol>
<h2>Red flags</h2>
<ul class="ticks"><li>Cash-only, no written quote</li><li>No insurance certificate or WSIB clearance</li><li>"One pressure for everything"</li><li>Pressure to decide on the spot</li></ul>
""",
         faqs=[("Why does WSIB matter when hiring a contractor?", "If an uncovered worker is injured on your property, you may face liability. A WSIB clearance certificate confirms the contractor's account is in good standing."),
               ("Should a pressure washing quote be free?", "Most reputable contractors provide free assessments and fixed written quotes; Living Water does.")]),
]

CITIES += [
    dict(slug="newmarket-aurora", name="Newmarket & Aurora", region="York Region",
         hoods=["Downtown Newmarket", "Glenway", "Summerhill Estates", "Stonehaven", "Woodland Hill", "Aurora Village", "Aurora Highlands", "Bayview Wellington", "Hills of St. Andrew"],
         intro=["Newmarket and Aurora combine historic main streets lined with century brick storefronts with established estate neighbourhoods like the Hills of St. Andrew and Stonehaven, and newer subdivisions with stone and precast facades.",
                "Living Water provides heritage-sensitive brick cleaning on older buildings, interlock and stone cleaning for homes, efflorescence removal on new construction, and commercial washing for plazas and offices along Yonge Street and Davis Drive."],
         services=["residential-power-washing", "brick-cleaning-paint-removal", "paint-removal", "efflorescence-removal", "stone-restoration", "commercial-power-washing", "historical-remediation", "paver-stone-sealing"],
         faqs=[("Do you serve Newmarket and Aurora?",
                "Yes. Living Water Pressure Wash Services is based in Vaughan, also in York Region, and has served homes and businesses across the GTA since 1998, including Newmarket and Aurora. Quotes are free and fixed in writing: call (416) 663-8000 or email info@livingwater-pws.com."),
               ("Do you do commercial pressure washing in Newmarket and Aurora?",
                "Yes. We wash plazas, storefronts, offices, loading docks and condo parking garages in Newmarket and Aurora, early in the morning, overnight or on weekends. We send a Certificate of Insurance for our $5M liability coverage and WSIB clearance with the free fixed written quote."),
               ("Can you clean century brick storefronts on Main Street in Newmarket or Aurora?",
                "Yes. Older brick is test-cleaned first and washed with gentle, low-pressure methods so the brick face and mortar are not damaged. We also remove paint and graffiti from brick.")],
         extra="""<h2>Brick, interlock and stone cleaning in Newmarket and Aurora</h2>
<p>Living Water Pressure Wash Services, a Vaughan-based contractor working since 1998, cleans homes and commercial buildings in Newmarket and Aurora with $5M liability insurance and WSIB coverage. Most work here falls into three groups:</p>
<ul class="ticks"><li><strong>Century brick on Main Street:</strong> historic storefronts in downtown Newmarket and Aurora get test-first, low-pressure <a href="/brick-cleaning-paint-removal/">brick cleaning and paint removal</a>, and <a href="/historical-remediation/">heritage masonry restoration</a> where the building calls for it. For King City, Nobleton and Schomberg, see <a href="/heritage-restoration-vaughan/">heritage masonry in Vaughan and King City</a>.</li><li><strong>Estate homes:</strong> interlock driveways, stone walkways and patios in neighbourhoods like the Hills of St. Andrew and Stonehaven are washed with hot water and rotary surface cleaners (<a href="/driveway-interlock-cleaning/">driveway and interlock cleaning</a>), then re-sanded and sealed if you want them protected (<a href="/paver-stone-sealing/">paver and stone sealing</a>). Interlock wash, sand and seal starts at $3.50 per square foot before HST.</li><li><strong>New subdivisions and plazas:</strong> white haze on new brick and precast is treated with <a href="/efflorescence-removal/">efflorescence removal</a>, and plazas and offices along Yonge Street and Davis Drive are kept clean with <a href="/commercial-power-washing/">commercial pressure washing</a>, after hours where needed.</li></ul>
<p>Every job gets a free fixed written quote; send photos through the form or call (416) 663-8000.</p>
<h2>Commercial pressure washing along Yonge Street and Davis Drive</h2>
<p>Plazas, offices and restaurants on Yonge Street and Davis Drive need clean entrances without closing for the day. We work early, overnight or on weekends and wash in sections:</p>
<ul class="ticks"><li><strong>Storefronts and walkways:</strong> hot water on gum, grease and salt film, as part of our <a href="/commercial-power-washing/">commercial pressure washing</a>.</li><li><strong>Garbage and loading areas:</strong> dumpster pads and <a href="/loading-dock-cleaning/">loading docks</a> degreased and rinsed.</li><li><strong>Condos and managed buildings:</strong> <a href="/parking-garage-cleaning/">parking garages</a> and <a href="/elevator-pit-cleaning/">elevator pits</a> can be booked on one visit through our <a href="/condo-property-manager-pressure-washing-toronto/">property manager service</a>.</li></ul>
<h2>After a York Region winter: what to check in spring</h2>
<p>Freeze and thaw is hard on exterior surfaces. Once the snow is gone, look for three things. White salt lines on steps and the bottom rows of brick should be rinsed off or treated as <a href="/efflorescence-removal/">efflorescence</a>. Interlock that has dipped or rocks underfoot can be lifted and re-levelled, which we quote separately from cleaning and sealing. Green patches on north-facing siding and roofs need a low-pressure <a href="/house-washing/">soft wash</a>, not a pressure washer. Photos of any of these are enough for us to start a quote.</p>
""",
         hero="century-home-pressure-washing", nearby=["richmond-hill", "markham", "vaughan", "barrie"]),
    dict(slug="whitby", name="Whitby", region="Durham Region",
         hoods=["Downtown Whitby", "Brooklin", "Port Whitby", "Williamsburg", "Pringle Creek", "Taunton North", "Rolling Acres", "Blue Grass Meadows", "Lynde Creek"],
         intro=["Whitby's lakeside Port Whitby and historic downtown sit alongside fast-growing communities in Brooklin and Taunton North, where new brick and precast frequently show efflorescence and construction staining.",
                "Living Water serves Whitby homeowners with driveway, interlock, siding and roof cleaning, and commercial and industrial properties along Highway 401 and Thickson Road with pressure washing, degreasing and graffiti removal."],
         services=["residential-power-washing", "efflorescence-removal", "commercial-power-washing", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "brick-cleaning-paint-removal", "paint-removal", "graffiti-removal"],
         extra="""<h2>House washing and interlock cleaning in Whitby</h2>
<p>Living Water Pressure Wash Services, a Vaughan-based contractor working since 1998, cleans Whitby homes with $5M liability insurance and WSIB coverage. Two jobs come up most often here:</p>
<ul class="ticks"><li><strong>Lakeside siding and stone:</strong> homes in Port Whitby and near Lynde Creek stay damp off the lake, so green algae and mildew build up on siding, stucco and stone. These are soft washed at low pressure with a cleaner that kills the growth, not blasted with a high-pressure wand (<a href="/house-washing/">house washing</a>). Shaded roof slopes with moss get the same low-pressure approach (<a href="/roof-cleaning/">roof moss removal</a>).</li><li><strong>Interlock driveways and patios:</strong> in Brooklin, Williamsburg, Taunton North and Rolling Acres, interlock, stone walkways and patios are washed with hot water and rotary surface cleaners (<a href="/driveway-interlock-cleaning/">driveway and interlock cleaning</a>), then re-sanded and sealed if you want them protected (<a href="/paver-stone-sealing/">paver and stone sealing</a>). Interlock wash, sand and seal starts at $3.50 per square foot before HST.</li></ul>
<p>Washing is booked from spring to fall, when temperatures are above freezing; winter enquiries can still get a free fixed written quote from photos. Call (416) 663-8000 or send photos through the form.</p>
<h2>Commercial and industrial washing along Highway 401 and Thickson Road</h2>
<p>Warehouses, shops and plazas in south Whitby deal with forklift marks, oil, road salt and grease all year. The work is planned around your shifts or store hours:</p>
<ul class="ticks"><li><strong>Warehouses and docks:</strong> <a href="/warehouse-cleaning/">indoor floors</a> and <a href="/loading-dock-cleaning/">loading docks</a> washed with hot water and degreaser, one section at a time. Indoor work carries on through the winter.</li><li><strong>Yards and machines:</strong> excavators, loaders and trailers cleaned on site with our <a href="/heavy-equipment-washing/">heavy equipment washing</a> service.</li><li><strong>Plazas and storefronts:</strong> <a href="/commercial-power-washing/">commercial pressure washing</a> for entrances, walkways and dumpster pads, and <a href="/graffiti-removal/">graffiti removal</a> when a wall or sign is tagged.</li></ul>
<h2>White stains on new brick in Brooklin and Taunton North</h2>
<p>A white, powdery film on brick or precast in the first years after construction is usually <a href="/efflorescence-removal/">efflorescence</a>: salts carried to the surface by moisture as the masonry dries. Grey smears are more often leftover mortar, which needs a different cleaner. We check which one it is, test a small area, then pre-wet, clean and rinse at controlled pressure. Builders can see how we handle finished homes on our <a href="/masonry-cleaning-for-home-builders/">masonry cleaning for home builders</a> page.</p>
""",
         faqs=[("Do you clean warehouses and commercial buildings in Whitby?",
                "Yes. We wash warehouse floors, loading docks, plazas, storefronts and heavy equipment in Whitby with hot water and degreaser, after hours or on weekends if needed. Every job comes with $5M liability insurance, WSIB coverage and a free fixed written quote."),
               ("Do you do house washing and interlock cleaning in Whitby?",
                "Yes. Living Water soft washes siding, stucco, brick and stone and cleans, re-sands and seals interlock driveways and patios across Whitby, including Port Whitby, Brooklin, Williamsburg and Taunton North. Interlock wash, sand and seal starts at $3.50 per square foot before HST, and every job gets a free fixed written quote.")],
         hero="brick-masonry-house-cleaning-after", nearby=["oshawa", "pickering", "markham", "scarborough"]),
    dict(slug="milton", name="Milton", region="Halton Region",
         hoods=["Old Milton", "Dempsey", "Timberlea", "Hawthorne Village", "Willmott", "Clarke", "Beaty", "Ford", "Scott"],
         intro=["Milton is one of Ontario's fastest-growing towns, with large newer subdivisions such as Hawthorne Village, Willmott and Ford where interlock driveways, precast steps and new brick need regular cleaning and efflorescence treatment.",
                "Old Milton's historic downtown has heritage brick and stone, and the Highway 401 corridor is home to distribution and industrial facilities. Living Water serves all three — residential, heritage and industrial — across Milton."],
         services=["residential-power-washing", "efflorescence-removal", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "commercial-power-washing", "historical-remediation", "sandblasting-services"],
         faqs=[("Who removes efflorescence and cleans interlock in Milton?",
                "Living Water Pressure Wash Services, a Vaughan-based contractor working since 1998, removes efflorescence from brick, precast and interlock and cleans and seals interlock driveways in Milton, including Hawthorne Village, Willmott, Ford and Old Milton. We carry $5M liability insurance and WSIB coverage and give free fixed written quotes: (416) 663-8000."),
               ("How much does interlock cleaning and sealing cost in Milton?",
                "Interlock wash, sand and seal starts at $3.50 per square foot plus HST. Use the interlock cleaning and sealing cost calculator for an estimate, then get a free fixed written quote."),
               ("Do you pressure wash warehouses and industrial sites in Milton?",
                "Yes. We wash warehouse floors, loading docks, building exteriors and equipment along Milton's Highway 401 corridor with hot water, and can work after hours or during shutdowns so operations keep running.")],
         extra="""<h2>Efflorescence and interlock cleaning in Milton's newer neighbourhoods</h2>
<p>Living Water Pressure Wash Services cleans brick, precast steps and interlock on newer homes in Hawthorne Village, Willmott, Ford, Clarke and the rest of Milton. White efflorescence often shows up on new brick, steps and pavers as they dry out: we test a masonry cleaner on each material, then pre-wet, clean and rinse at controlled pressure. See <a href="/efflorescence-removal/">efflorescence removal</a>, and <a href="/masonry-cleaning-for-home-builders/">masonry cleaning for home builders</a> if you are finishing new homes.</p>
<p>Interlock driveways and walkways are washed with hot water, oil and rust stains are pre-treated, joints are re-sanded with polymeric sand, and a breathable sealer goes on once the pavers are dry, from spring through fall. Interlock wash, sand and seal starts at <a href="/interlock-wash-sand-seal-3-50-per-sq-ft/">$3.50 per square foot</a> before HST; estimate your area with the <a href="/interlock-cleaning-sealing-cost-calculator/">interlock cost calculator</a>.</p>
<h2>Warehouse and industrial pressure washing on the Highway 401 corridor</h2>
<p>Distribution centres and plants in Milton get the same hot-water <a href="/industrial-power-washing/">industrial pressure washing</a> we provide across the GTA: warehouse floors, loading docks, exteriors and on-site <a href="/heavy-equipment-washing/">heavy equipment washing</a>, scheduled after hours or during shutdowns. Every job comes with $5M liability insurance, WSIB coverage and a free fixed written quote.</p>
<p>Older brick and stone in Old Milton's downtown needs gentler, test-first cleaning; see <a href="/historical-remediation/">heritage brick cleaning and historical restoration</a>.</p>""",
         hero="efflorescence-removal-front-steps-after", nearby=["oakville", "burlington", "mississauga", "brampton"]),
    dict(slug="barrie", name="Barrie & Simcoe County", region="Simcoe County",
         hoods=["Downtown Barrie", "Allandale", "Innis-Shore", "Painswick", "Holly", "Ardagh", "East End", "Little Lake", "Simcoe County communities"],
         intro=["Barrie's lakefront downtown, heritage Allandale and growing south-end communities like Painswick and Innis-Shore all face moss, algae and freeze-thaw staining from Simcoe County's snowy winters and humid summers.",
                "Living Water travels to Barrie and Simcoe County for residential soft washing and interlock cleaning, commercial maintenance, and larger heritage, sandblasting and industrial projects."],
         services=["residential-power-washing", "commercial-power-washing", "sandblasting-services", "industrial-power-washing", "warehouse-cleaning", "heavy-equipment-washing", "stone-restoration", "historical-remediation"],
         extra="""<h2>Roof moss removal and soft washing in Barrie and Simcoe County</h2>
<p>Living Water Pressure Wash Services, a Vaughan-based contractor working since 1998, removes moss, algae and lichen from roofs, siding and decks in Barrie and Simcoe County with $5M liability insurance and WSIB coverage. Shaded lots in neighbourhoods like Little Lake, Ardagh and the East End, and homes and cottages near Kempenfelt Bay, stay damp long enough for moss to build up on north-facing roof slopes.</p>
<ul class="ticks"><li><strong>Roofs:</strong> asphalt shingle, cedar, tile and metal roofs are soft washed at low pressure with a cleaner that kills moss and algae at the root. We never use a high-pressure wand on shingles, because it strips the granules and splits cedar (<a href="/roof-cleaning/">roof moss removal and roof cleaning</a>; see a <a href="/projects/roof-moss-removal-cottage/">roof moss removal before and after</a>).</li><li><strong>Siding, stucco, brick and stone:</strong> green algae and mildew are soft washed the same way (<a href="/house-washing/">house washing</a>); for growth on masonry, read <a href="/guides/remove-algae-moss-from-brick/">how to remove algae and moss from brick</a>.</li><li><strong>Heritage brick in Allandale and downtown Barrie:</strong> older soft brick and stone get test-first, gentle cleaning instead of high pressure (<a href="/historical-remediation/">heritage brick cleaning and historical restoration</a>).</li></ul>
<p>Moss treatment is booked in spring and fall, when temperatures are above freezing; see <a href="/guides/roof-moss-removal-ontario/">roof moss removal in Ontario</a> for timing. Send photos through the form or call (416) 663-8000 for a free fixed written quote.</p>
<h2>Historical restoration and paint stripping in Barrie and Simcoe County</h2>
<p>Older masonry around Simcoe County ranges from brick storefronts in downtown Barrie to farmhouses and fieldstone walls in rural communities such as Springwater. Our <a href="/historical-remediation/">historical restoration</a> work starts by identifying the brick or stone, then testing a small hidden area before the wall is cleaned. Where the brick has been painted, <a href="/paint-removal/">paint stripping</a> takes it back to the natural surface with a tested stripper and a low-pressure rinse. Paint on an older building should be checked for lead first.</p>
<p>Both are exterior jobs for above-freezing weather, so send photos over the winter and we can quote and plan the trip from Vaughan before spring.</p>
""",
         faqs=[("Do you do roof moss removal in Barrie?",
                "Yes. Living Water removes moss, algae and lichen from asphalt shingle, cedar, tile and metal roofs in Barrie and across Simcoe County using low-pressure soft washing, never a high-pressure wand on shingles. We are based in Vaughan, working since 1998, carry $5M liability insurance and WSIB coverage, and give a free fixed written quote from photos.")],
         hero="roof-moss-washing-ladder", nearby=["newmarket-aurora", "vaughan", "richmond-hill", "brampton"]),
    dict(slug="st-catharines-niagara", name="St. Catharines & Niagara Falls", region="Niagara Region",
         hoods=["Downtown St. Catharines", "Port Dalhousie", "Merritton", "Grantham", "Lakeport", "Chippawa", "Lundy's Lane", "Stamford", "Downtown Niagara Falls"],
         intro=["St. Catharines and Niagara Falls have historic downtowns full of century brick and stone, lakeside neighbourhoods like Port Dalhousie, and a large hospitality sector with high-traffic sidewalks, patios and hotel exteriors.",
                "Living Water takes on Niagara heritage brick and stone restoration, paint and graffiti removal, and commercial and industrial pressure washing, sandblasting and metal restoration."],
         services=["historical-remediation", "commercial-power-washing", "brick-cleaning-paint-removal", "paint-removal", "graffiti-removal", "sandblasting-services", "metal-restoration"],
         extra="""<h2>Heritage brick and stone cleaning in St. Catharines and Niagara Falls</h2>
<p>Living Water Pressure Wash Services, a Vaughan-based exterior restoration contractor working since 1998, cleans heritage brick and stone in downtown St. Catharines, Port Dalhousie, Merritton and downtown Niagara Falls with $5M liability insurance and WSIB coverage. Century brick is softer than modern brick, so high-pressure washing and coarse sandblasting are avoided: we start with a small test patch and use the gentlest method that works.</p>
<ul class="ticks"><li><strong>Soot, grime and organic growth:</strong> low-pressure steam cleaning, which cleans without abrasion (<a href="/historical-remediation/">historical remediation</a>).</li><li><strong>Deep stains and efflorescence:</strong> poultices and carefully tested chemical cleaners (<a href="/efflorescence-removal/">efflorescence removal</a>).</li><li><strong>Old paint and coatings:</strong> tested strippers, soda or micro blasting at low pressure, and lead paint removal (<a href="/brick-cleaning-paint-removal/">brick cleaning and paint removal</a>).</li><li><strong>Graffiti on brick and stone storefronts:</strong> removed without ghosting the masonry (<a href="/graffiti-removal/">graffiti removal</a>).</li></ul>
<p>On designated or heritage district buildings, test patches can be left for the owner, architect, heritage consultant or city staff to approve before the full job. Our guide to <a href="/guides/cleaning-heritage-brick-and-stone-toronto/">cleaning heritage brick and stone</a> explains the methods in more detail.</p>
<h2>Hotel, attraction and patio cleaning in the Niagara tourist district</h2>
<p>Hotels, restaurants and attractions around Lundy's Lane and the Niagara Falls tourist district carry heavy foot traffic on sidewalks, entrances and patios. We wash concrete, interlock and building exteriors with hot-water equipment to lift gum, grease and grime, and can work after hours so guests and diners are not disturbed (<a href="/commercial-power-washing/">commercial pressure washing</a>). Send photos through the form or call (416) 663-8000 for a free fixed written quote.</p>
""",
         faqs=[("Do you clean heritage brick in St. Catharines and Niagara Falls?",
                "Yes. Living Water, a Vaughan-based contractor working since 1998, cleans century brick and stone in St. Catharines, Port Dalhousie and Niagara Falls using low-pressure steam, poultices, tested cleaners and low-pressure soda or micro blasting, always after a small test patch and never with high-pressure washing on soft historic brick. We carry $5M liability insurance and WSIB coverage and give a free fixed written quote.")],
         hero="heritage-facade-restoration-after", nearby=["hamilton", "burlington", "oakville", "milton"]),
]

# Unique local notes per city (reduces template similarity, adds local relevance)
LOCAL = {
 "toronto": ["Victorian and Edwardian semis in the Annex, Cabbagetown and Leslieville often have soft, hand-made brick that needs low-pressure or chemical cleaning — never a high-pressure wand.",
             "Downtown condo towers and office buildings generate year-round demand for garage, entrance and elevator pit cleaning.",
             "Heritage Conservation District properties may need approved cleaning methods and test panels before work starts."],
 "north-york": ["Large interlock driveways in York Mills and Bayview Village collect moss under mature trees and need re-sanding after cleaning.",
                "Condo towers along Yonge Street between Sheppard and Finch rely on scheduled garage, entrance and elevator pit maintenance.",
                "1950s Don Mills bungalows often have painted brick or stone that benefits from careful paint stripping."],
 "scarborough": ["Homes near the Scarborough Bluffs and the Rouge Valley see heavy moss and algae from shade and lake moisture.",
                 "Plazas along Kennedy, Sheppard and Lawrence need regular gum, grease and graffiti removal.",
                 "Industrial areas near Highway 401 and Progress Avenue call for degreasing and equipment washing."],
 "etobicoke": ["Tudor-revival homes in the Kingsway combine stucco, stone and brick — each needs a different cleaning method.",
               "Humber Bay Shores condo towers face lakefront wind and spray, plus winter salt in garages and elevator pits.",
               "Industrial parks along Highway 427 and Kipling need heavy-duty degreasing and hydro jetting."],
 "mississauga": ["Warehouses and distribution centres around Pearson Airport need dock, floor and equipment washing.",
                 "Port Credit and Lorne Park lakefront homes deal with algae on stone and siding from lake moisture.",
                 "City Centre condo towers near Square One need garage, entrance and elevator pit maintenance."],
 "brampton": ["New homes in Castlemore, Credit Valley and Mount Pleasant frequently show efflorescence on brick, precast steps and pavers.",
              "Builders need post-construction cleaning to remove mortar smears and construction staining before closing.",
              "Logistics facilities near Highway 410 and 407 need industrial washing and degreasing."],
 "vaughan": ["Kleinburg and Woodbridge custom homes feature natural stone and precast that should be cleaned with pH-appropriate products.",
             "Vaughan Metropolitan Centre's new condo towers need garage and elevator pit cleaning from their first winter.",
             "Concord's manufacturing plants need equipment degreasing and industrial pressure washing."],
 "markham": ["Unionville's Main Street heritage buildings need gentle, test-panel-first masonry cleaning.",
             "Cornell and Cathedraltown new builds commonly show efflorescence on brick and precast.",
             "Office and tech campuses along Highway 7 and Woodbine need scheduled exterior and parking maintenance."],
 "richmond-hill": ["Bayview Hill and South Richvale estates often have limestone trim that must never be acid washed.",
                   "Oak Ridges Moraine properties see heavy organic growth on roofs, decks and stone.",
                   "Yonge Street and Highway 7 condos need winter garage and elevator pit clean-up."],
 "oakville": ["Lakefront estates in Eastlake and Morrison have large natural stone patios and pool decks that need cleaning and sealing.",
              "Old Oakville's heritage homes need careful brick and stone cleaning.",
              "Kerr Village and Bronte storefronts need regular sidewalk and facade washing."],
 "burlington": ["Roseland and Shoreacres homes near the lake see algae on shaded siding and roofs.",
                "Newer Alton Village and Orchard homes often need interlock cleaning and re-sanding.",
                "Industrial sites along the QEW and Highway 403 need degreasing and equipment washing."],
 "oshawa": ["Downtown Oshawa's century brick commercial buildings are candidates for paint removal and heritage brick cleaning.",
            "North Oshawa's newer subdivisions in Windfields and Kedron see efflorescence on new masonry.",
            "Automotive and manufacturing facilities need heavy industrial cleaning, hydro jetting and blasting."],
 "pickering": ["Bay Ridges and South Ajax lakeside homes deal with algae and moss on siding, roofs and stone.",
               "Seaton and Duffin Heights new builds frequently show efflorescence and construction staining.",
               "Plazas along Kingston Road need gum, grease and graffiti removal."],
 "hamilton": ["Durand and Kirkendall century homes often have painted or soot-darkened brick suited to chemical stripping and gentle blasting.",
              "Downtown heritage commercial buildings call for test-panel masonry restoration.",
              "Steel and manufacturing facilities need sandblasting, hydro jetting and metal restoration."],
 "newmarket-aurora": ["Main Street storefronts in Newmarket and Aurora are century brick that needs gentle cleaning.",
                      "Estate homes in the Hills of St. Andrew and Stonehaven feature natural stone and large driveways.",
                      "Davis Drive and Wellington Street plazas need regular commercial washing."],
 "whitby": ["Brooklin and Taunton North new builds commonly bloom with efflorescence in their first years.",
            "Port Whitby lakeside homes deal with algae on siding and stone.",
            "Commercial and industrial sites along Highway 401 and Thickson Road need degreasing and graffiti removal."],
 "milton": ["Hawthorne Village, Willmott and Ford are newer subdivisions with interlock driveways and precast steps that need efflorescence treatment.",
            "Old Milton's downtown heritage brick needs careful cleaning.",
            "Distribution centres along Highway 401 need floor, dock and equipment washing."],
 "barrie": ["Simcoe County's snowy winters and humid summers drive heavy moss and algae on roofs and decks.",
            "Allandale and downtown Barrie heritage buildings need gentle masonry cleaning.",
            "Larger commercial, industrial and sandblasting projects across Simcoe County are quoted after a site visit."],
 "st-catharines-niagara": ["Downtown St. Catharines and Niagara Falls have century brick and stone buildings suited to heritage restoration.",
                           "Hotels and attractions along Lundy's Lane and the tourist district need high-traffic sidewalk, patio and exterior washing.",
                           "Port Dalhousie lakeside properties deal with algae and moisture staining."],
}
