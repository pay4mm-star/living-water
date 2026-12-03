# Living Water – Growth Log (running record)

Session routine: 1) check Search Console (queries, pages, indexing) 2) check competitors for core keywords 3) rank backlog by ranking potential > commercial value > probability > speed 4) execute top items, verify live 5) update this log.

## Baseline (2026-11-27, GSC last 28 days; data starts Nov 20)
Clicks 9 · Impressions 1.04K · Avg position 27.9 · Indexed 98 · Not indexed 53 (21 staging noindex, 15 redirects, 5 old 404s, 6 crawled-not-indexed, 6 other) · Pages 112 · Backlinks/reviews: not measured

## Completed
- 2026-11-26: interlock calculator + $3.50 offer page; elevator pit pricing; image audit on 19 service pages + extra FAQs; builders page; client logos; WhatsApp button; pricing page; condo + elevator-company pages; 6 new guides; mobile tap targets, hover/focus polish; Pricing in nav; city-page cost FAQs; case-study rotation.
- 2026-11-27 (later): GBP verified—website link already https+UTM; added services 'Interlock cleaning, sanding and sealing' and 'Paver and stone sealing' (pending Google review); 39 Google reviews seen; new guides: power vs pressure washing, interlock/paver sealing.
- 2026-11-27: honest dateModified/lastmod registry; new titles (industrial, cost guide, home description); full reassessment doc.

## Findings to fix (needs owner)
- NAP inconsistency: BBB listing shows 11 Wedgewood Dr, North York; Toronto Jobs shows 637 Petrolia Rd; Hotfrog/Indeed/ConstructConnect old listings. Claim and correct to 130 Cook's Mill Cres, Vaughan, (416) 663-8000.
- Instagram bio says 'over 20 years'; site says since 1998 (28 years); GBP says 'over 25 years'. Align.

## Backlog (ranked)
(GBP post submitted 2026-11-27)
1. GBP: products added 2026-11-27 (done). Still to do: post about winter elevator pit / spring interlock offer – high value
2. Reviews: Google + HomeStars follow-up process – high value
3. Directory/citation profiles: HomeStars, BBB, Houzz, Yellow Pages – needs user accounts
4. Lock staging.livingwater-pws.com – needs DNS/hosting access
5. Request indexing for 6 crawled-not-indexed pages – GSC (user session)
6. Refresh pages with impressions but no clicks (industrial, roof, deck, cost guide) using GSC query data – next session once data accrues
7. Case-study pages with real job details (2) – needs job facts from user
8. Guides: stone sealing, heritage brick, spring interlock maintenance
9. Backlink outreach list (condo/property-manager groups, builder groups, manufacturers)
10. Monthly AI-answer check (ChatGPT, Perplexity, Google AIO, Copilot)
11. GA4: mark generate_lead + whatsapp_click as key events (needs GA admin)

## Open questions for owner
Confirm: HST extra, "from" pricing, re-clean guarantee, 2–5 day booking, 2–4 yr reseal, elevator-company subcontracting. $3.50/sq ft is at the high end of third-party ranges. Missing client logos.

## 2026-11-27 — Google Business Profile products
- Added 2 GBP products using site photos (submitted; Google shows them within ~30 min):
  1. Elevator Pit Cleaning - Single Pit, $1,500 CAD (from, before HST), category "Elevator Pit Cleaning", links to /elevator-pit-cleaning/.
  2. Interlock Wash, Sand & Seal, $3.50 per sq ft before HST, category "Interlock Cleaning and Sealing", links to the $3.50 page.
- Landing URLs carry UTM (utm_campaign=gbp-products) for GA4 tracking.
- Next: verify products are live; GBP post for winter elevator-pit / spring interlock; possible condo garage cleaning product (quote-based).

## 2026-11-27 (later) — Search Console first query data + anchor fix
- GBP: both products confirmed in the products list; post (winter elevator pit + spring interlock, UTM-tagged button) submitted, pending Google review.
- GSC (6 days of data): top queries "pressure washing toronto" 92 impr pos 23; "power washing toronto" 52 pos 11; "commercial pressure washing" 46 pos 23; homepage is 417 impr, pos 15.9; Industrial page 117 impr pos 27.
- Finding: for "commercial pressure washing" Google served the Industrial page (pos 25) and Commercial page ranked ~62. All internal anchors said "Commercial Power Washing".
- Fix (live, IndexNow pinged): nav/anchor text now "Commercial Pressure Washing" and "Industrial Pressure Washing"; autolink for those exact phrases. Re-check in ~2 weeks whether Commercial page overtakes Industrial for that query.
- Watch: queries with pos 3-5 but 0 clicks ("power washing companies toronto", "pressure washer near toronto") — likely personalized/tiny samples; revisit when volume grows.
- Next: refresh roof/deck/cost-guide pages (pos 50-75), homepage for "pressure washing toronto" pos 23.

## 2026-11-27 (midday)
- Roof and deck pages deepened (identification, timing, process, 3 new FAQs each, internal links); roof title now leads with "Roof Moss Removal" (GSC: pos ~70-75).
- Titles: homepage adds "Power Washing" (query pos 11); pricing page adds "Cost".
- GSC "Request indexing" done for Commercial, Roof and Home pages (works from the Chrome session; ~10/day limit).
- GSC indexing review: the 53 non-indexed are legacy WP/staging URLs (wildcards, feeds, plugins); real redirects (/testimonials/, /power-washing-services-2/, sitemap_index.xml) already 301 correctly. The pricing page is already indexed.
- New guide: cleaning heritage brick and stone in Toronto (supports Historical Remediation page).
- Re-check GSC around Dec 10 for: Commercial vs Industrial page for "commercial pressure washing"; roof/deck positions.

## 2026-11-27 (afternoon)
- New guide: remove oil and rust stains from concrete and pavers (homeowner-intent, links to driveway/sealing/power-vs-pressure).
- Homepage title shortened to 54 chars ("Pressure Washing & Power Washing Toronto | Living Water").
- GBP: uploaded 5 job photos (interlock walkway, condo terrace hot-water wash, roof moss after, rust stain removal after, commercial lobby); 3+ visible as Pending Google review (grid lazy-loads, count unconfirmed).
- Content-depth scan: no thin pages (smallest real pages ~400 words, case studies).
- Note: Cloudflare Pages deploy time varies 1–8 min; check via `gh api .../check-runs` before verifying live.
- Still open for owner: Cloudflare login is signed out in Chrome (not needed unless deploys fail); GBP description says "over 25 years" vs site "since 1998".
- 2026-11-27: Decision (owner delegated): standard wording is "since 1998" (specific, verifiable, never goes stale). GBP description rewritten with "since 1998", $5M insured/WSIB, full service list incl. interlock sealing and roof moss; submitted, pending Google review (opening date already June 1998). Remaining: Instagram bio still says "over 20 years" -> change to "Since 1998" (needs Instagram login).
- 2026-11-27: PageSpeed (mobile, lab): home perf 98 / a11y 96 / BP 100 / SEO 100 (LCP 2.3s, CLS 0, TBT 30ms). Fixed WhatsApp button contrast (#0a7d4a) and unique aria-labels on "View case study" links; Commercial page now a11y 100. Remaining unscored: caption track on 1 hospital video (no captions file exists; job footage).
- Process: working continuously within a turn; stop only on a real blocker (login, owner decision).
- 2026-11-27: Review-request kit (docs/REVIEW-REQUEST-KIT.md) + /review short link live. Backlink and citation target list researched (docs/BACKLINK-TARGETS.md): CCI Toronto, ACMO, municipal heritage contractor lists (Markham/Oakville/Caledon), BOMA Toronto, Vaughan Chamber, York Region directory; nothing contacted.

## 2026-11-27 — Homepage hero redesign (before/after slider)
- Homepage banner rebuilt to match owner's mockup: full-width draggable before/after slider (stone wall efflorescence pair, framing matches exactly), dark-gradient headline panel, 4-icon trust row, CTA buttons, benefits strip.
- Original hero kept for revert: set `HERO_STYLE = "classic"` in tools/gen.py and regenerate. Also saved in docs/hero-backup/ and git branch `hero-classic-backup`.
- Hero preload now points to the slider's before image (LCP). Re-check PageSpeed mobile on the homepage.
- Third-party listings: Cylex claim submitted (waiting on moderator, email goes to navidlivingwater@gmail.com); Yellow Pages account exists but login email unknown; BBB/HomeStars/ZoomInfo not started. Backlink and NAP findings listed in the earlier reply.

## 2026-11-28 — SEO/GEO/GUI round
- New guide: how to choose a pressure washing company in Toronto (insurance/WSIB, method, written quote, red flags; 5 FAQs). Commercial page gained a "Choosing a commercial pressure washing company" section + 4th FAQ; autolinks added for "choose/hiring a pressure washing company".
- Titles: cost guide now "What Affects Pressure Washing Cost in Toronto?" (separates from the pricing page, avoids cannibalization); roof title "Roof Moss Removal & Cleaning Toronto & GTA".
- GBP review count updated to 39 in schema; mobile tap targets enlarged (nav, crumbs, tel/mail links).
- Hero LCP: after-image set to fetchpriority low and hero srcset capped at 1280w. PageSpeed mobile home: 95 (LCP 2.7s) -> 97 (LCP 2.5s), a11y/BP/SEO 100, CLS 0. Earlier baseline 98 / 2.3s before the slider hero.
- Site: 117 indexable pages; IndexNow pinged.
- 2026-11-28 (later): Homepage gained a section covering "pressure washing company", cost, "near you" and how-to-choose intent (links to pricing page, cost guide, 10 city pages, choose guide, commercial/condo pages). GSC 28-day: 1.25K impressions, 9 clicks; top queries "pressure washing toronto" 111, "power washing toronto" 56, "commercial pressure washing" 47. New guide: spring pressure washing checklist (seasonal). Site now 118 pages, IndexNow pinged.
- 2026-11-28 (audit): 118 pages checked: all have one H1, alt text, unique titles (two are 61 chars), 150+ words; JSON-LD valid on every page; llms.txt, robots.txt (AI crawlers allowed) and sitemap current. Homepage pricing copy corrected to "published starting prices". Metricool: new Living Water account created (separate from Pure Catering login); no networks connected yet, waiting on Navid's login details. Free Metricool = 1 brand, 20 posts/month.
- 2026-11-28 (evening): Efflorescence guide gained a DIY removal section (GSC: guide ~45 impressions). General FAQ (homepage, FAQ page, about, services, schema) gained 4 intent questions: cost in Toronto, power vs pressure washing, "near me", how often. Yellow Pages login attempt failed (owner dropped it); email is self-hosted cPanel webmail at mail.livingwater-pws.com:2096.
- 2026-11-28 (evening 2): Competitor check for "pressure washing Toronto": top pages use price tables, method-vs-surface comparisons and neighbourhood detail. We cannot publish invented price ranges, so added a factual "Which method suits which surface?" table to the power vs pressure washing guide (live, IndexNow pinged).

## 2026-11-30 — Audit and growth round
- GSC (28 days): 1.86K impressions (was 1.04K), 10 clicks, 304 distinct queries, indexed pages 115 (was 98). Top queries: pressure washing toronto 139, power washing toronto 75, pressure washing cost 64, commercial pressure washing 63, roof moss removal 61. New long-tail themes: graffiti removal Toronto/North York (~40), parking garage pressure washing (19), heavy equipment pressure washing (18), roof demossing (18), power washing Hamilton/Burlington/Dundas (~46).
- New service page /heavy-equipment-washing/ (child of Industrial; cranes, tracks, undercarriages, engine bays; only claims already on the site). Roof page now includes "roof demossing". Indexing requested in GSC; IndexNow pinged (119 URLs).
- Footer credit and backlink to purewebgrowth.ca added on every page.
- Re-check ~Dec 10: heavy equipment page indexing, graffiti/garage queries, Commercial vs Industrial for "commercial pressure washing".
- 2026-11-30 (GUI/CWV): PageSpeed mobile on /roof-cleaning/ showed CLS 0.11 (over Google's 0.1 limit) caused by the hero buttons and text reflowing when web fonts loaded. Fixed with size-adjusted fallback fonts and stacked hero CTAs on mobile. Re-test: Performance 100 / Accessibility 100 / Best Practices 100 / SEO 100, CLS 0.001, LCP 1.8s. Local late-font simulation: CLS <= 0.015 on service, city, guide and home pages.
- 2026-12-01: Graffiti removal page (GSC: ~40 impressions for graffiti removal Toronto/North York) gained a Toronto bylaw section (Municipal Code Ch. 485: owner/occupant must keep property free of graffiti; Notice of Violation with deadline no sooner than 72 hours; mural exemption process; sources toronto.ca), a 4-step removal process, and 2 FAQs. Live, IndexNow pinged. Vaughan city page PSI mobile 99/100/100/100, CLS 0. Outreach drafts saved to project doc claude/outreach-drafts.md (not sent).
- 2026-12-01 (round 2): Query-matched titles: 18 city pages now "Pressure & Power Washing {City} | Living Water" (GSC: "power washing services hamilton/burlington/dundas"; Toronto city page unchanged to avoid competing with homepage); heritage page "Heritage & Historical Restoration Toronto & Vaughan" ("historical restoration vaughan"); parking garage "Parking Garage Pressure Washing Toronto | Condos & GTA". Efflorescence page gained "Commercial masonry cleaning and efflorescence removal" section ("commercial masonry cleaning efflorescence removal" 17 impr). Broken-link scan: 0. GSC Request Indexing: graffiti, efflorescence, parking garage, heritage. IndexNow pinged.

## 2026-12-01 — Keyword research and gap round
- Keyword map: 115 target keywords in 10 clusters (Core, Commercial, Industrial, Condo, Residential, Masonry, Graffiti, Restoration, Cost, Local, Questions), from 600 GSC queries (90 days) plus industry research. Saved as Sheet "Living Water SEO & GEO Keyword Map" (https://claude.ai/artifact/AWonkc5ZvudNFNUKepinT9).
- Biggest finding: "high pressure water jet(ting)" + Toronto neighbourhood queries (~250 impressions) land on the Industrial page; also AI-style questions ("who offers reliable commercial pressure washing services in toronto?") at positions 2-4.
- Changes (live): titles for Industrial (Hydro Jetting), Driveway (Driveway Pressure Washing), Deck (Pressure Washing), House (Soft Washing); new H2 sections on Industrial (water jetting; warehouse/factory), Commercial (storefront/sidewalk/sign), Driveway (patio/paver), Deck, Brick, Parking garage (underground), Roof (demossing), Graffiti (anti-graffiti; North York); pricing page per-square-foot and quote sections; homepage H2; GEO FAQs answering the exact AI-style questions. Not targeted: "affordable" (price positioning), deck staining (not offered).
- IndexNow pinged; GSC Request Indexing: industrial, commercial, driveway, home.
- 2026-12-01 (afternoon): Before/after slider banners (real job photos) on Efflorescence, Brick Cleaning & Paint Removal and Residential pages. Slider bar/labels now move with transforms, so the load sweep causes no layout shift. Residential PSI mobile 97/100/100/100, LCP 2.3s, CLS 0.027 (was 79 / LCP 5.0s right after the banner went in). llms.txt now lists all 20 services plus pricing, condo, builders and guides pages.
- 2026-12-01 (1:40 pm): Schema knowsAbout broadened (power washing, hot water, high-pressure water jetting, interlock sealing, roof moss, parking garage, equipment degreasing, anti-graffiti, stone, rust). Structured data audit: LocalBusiness (geo, hours, credentials, 19-service offer catalog, 32 areas, sameAs), Service, Breadcrumb, FAQ and WebPage speakable all present. City pages already carry neighbourhood-specific content. Inbox: "7 Best Graffiti Removal Services in Toronto" invite is a directory sales pitch (Maps "radar" upsell), not pursued.
- 2026-12-01 (2 pm): Guides hub reorganised (6 topics, real publish dates, read time, sticky filter bar with search/sort; guide pages and Article schema carry real datePublished). 7 new guides targeting audit gaps: hydro jetting vs pressure washing, commercial pressure washing guide for property managers, heavy equipment degreasing, deck cleaning before staining, patio and paver pressure washing, gum removal from sidewalks/storefronts, warehouse floor and loading dock washing. Site now 126 pages.
- 2026-12-01 (2:28 pm): Condo outreach batch 4 sent (Provincial, Shiu Pong, REM Leaders, ICC); all 19 intro emails sent and confirmed in Sent; no opt-outs. One follow-up due ~Dec 15. GSC Request Indexing done for hydro jetting and commercial property-manager guides (daily quota then reached; remaining 5 new guides tomorrow).
- 2026-12-02 (10 am): All 7 new guides confirmed indexed in Google (URL inspection: 'URL is on Google') within a day of publishing. Inbox: no replies, opt-outs or bounces yet from the 19 condo managers. Inbox note for owner: Metrolinx bid opportunity 'Provision of Parking Lot Power Sweeping Services for Stations' (PT-2026-LCLO-351), not acted on.
- 2026-12-02: Daily scheduled tasks set up (owner request): SEO/GEO run 1 at 12:47 pm (service pages from GSC data), new guide at 5:08 pm, SEO/GEO run 2 at 7:16 pm (technical, AI-search checks, local). Each ~20 min, deploys live, logs here.
- 2026-12-02 (run 1, service pages): GSC 28d: 2.98K impressions, 17 clicks, avg pos 36.6. Optimized /residential-power-washing/ ("residential pressure washing" pos 15-17, "power washing your home" 25; page 22 impr, pos 28.7) and /disaster-restoration/ ("fire and water damage restoration" 31, wind/storm damage restoration 23-54; page 49 impr, pos 34.7). Residential: title "Residential Pressure Washing Toronto & GTA", new H1/meta, answer-first summary, surface-by-surface, when-to-wash, visit process, price factors ($3.50/sq ft interlock only), GTA city links, 3 FAQs (cost, siding/brick safety, before selling). Disaster: title "Fire, Water & Wind Damage Restoration Toronto | 24/7", H1 adds storm, answer-first summary, first-hours steps, buildings section, cost factors (no numbers), GTA links, 3 FAQs (mitigation vs restoration, wind/tree damage, smoke and soot), related services. Build 126 pages; QA clean (one H1, unique titles/descriptions, valid JSON-LD, no broken links). Deployed (Cloudflare success), verified live, IndexNow pinged, GSC indexing requested for both (2 of 3). Elevator pit page (pos 9-15) left for later: optimized Nov 26.
- 2026-12-02 (run 1 continued, owner request): /sandblasting-services/ (GSC: "brick sandblasting" pos 16.6, sandblasting Milton/Oakville/Hamilton/Mississauga/Vaughan/Scarborough pos 19-61) — title "Sandblasting Toronto & GTA | Dustless & Media Blasting", H1/meta, answer-first summary, brick sandblasting section, sandblasting vs soda vs dry ice, 5-step process, price factors (no numbers), GTA city links, 3 FAQs (GTA cities, cost, dry ice vs sandblasting). /metal-restoration/ ("metal restoration" pos 10.7) — H1/meta, answer-first summary, rust removal methods, metals restored, process, price factors, 2 FAQs, related services; rust-stains guide now links back. QA clean (126 pages), deployed (success), verified live, IndexNow pinged (3 URLs), GSC indexing requested for both (4 requests today).
- 2026-12-02 (5 pm, daily guide): New guide "How to Remove Road Salt Stains from Concrete and Interlock" — https://livingwater-pws.com/guides/remove-road-salt-stains-concrete-interlock/ (target: "remove road salt stains from concrete/interlock"; seasonal, homeowners category; salt vs efflorescence table, 6-step method, interlock joint care, garage/condo section, prevention, 5 FAQs; no prices). Linked from /driveway-interlock-cleaning/ body; links to parking garage, sealing, efflorescence, re-sanding, winter/spring guides, condo and pricing pages. Build 127 pages, QA clean; deployed (success), verified live, IndexNow pinged, GSC indexing requested (5 today).
- 2026-12-02 (run 2, technical/GEO/local): Tech scan of 127 pages: fixed 2 guide titles at 61 chars (guide title rule now <=45+suffix) and heavy-equipment meta 168 -> 157; 0 broken links, 1 H1 everywhere, JSON-LD valid, no orphans, sitemap/robots/llms current; only note: /safety-policy/ 231 words (policy page, left as is). AI checks: "efflorescence removal Toronto" Google AI Mode: Living Water listed #2 of 4 (Brick Wash, Living Water, Toronto Interlock Repair, ProWashing) and our efflorescence page cited as a source. "parking garage cleaning Toronto condo" AI Mode: NOT mentioned (Xtreme Property Services, Power Clean Mobile Wash, Royal Wash, Clean Sweep Parking Lot Solutions, Ontario Parking Lot Services; sources TowerCrest, outwash.ca, Canadian Restorations GTA); ChatGPT temporary chat: Living Water #4 of 5 (Metro Jet Wash, Xtreme, Pressure Kleen, Living Water, Edifice). Fix: /parking-garage-cleaning/ gained "How a condo parking garage clean works" (5 steps: visit + fixed quote with COI/WSIB, resident notice, zone-by-zone after hours, salt/oil/drains, photos), "Choosing a parking garage cleaning company in Toronto" (entity facts, since 1998, guide link) and FAQ "Who cleans condo parking garages in Toronto?". Local: /pressure-washing-north-york/ new section "Condo garages and graffiti removal in North York" (links to garage, elevator pit, condo manager, graffiti pages; Toronto graffiti bylaw). Deployed (success), verified live, IndexNow pinged (5 URLs), GSC Request Indexing: parking garage page.
