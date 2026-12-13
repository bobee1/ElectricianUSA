# BrightWyre — Build Status

Nationwide electrician services site. Brand **BrightWyre**, domain **brightwyre.us** (available at Spaceship on 2026-12-12, $9.48 first year; brightwyre.us also available, $4.14; neither bought yet).
Rules: "Local Service Site SEO Criteria & AI Prompt" (https://claude.ai/artifact/VJV1JuZvPmGccRmAsinGPr) and "Blog Post Criteria & SEO Writing Prompt" (https://claude.ai/artifact/Ax22YpCBzx4fBeVXiM2bmG).
Plan: "Nationwide Electrician Local Services Site — Build Plan" (https://claude.ai/artifact/4J7FJgbPEGX4g5cFcenm3N).
Full step log: [docs/RECORD-REGISTER.md](docs/RECORD-REGISTER.md).

Last updated: 2026-12-13 (domain brightwyre.us bought on Spaceship; site switched to .us; Cloudflare deploy next)

## Previous
- Build plan written (2026-11-16): one national brand, gated city waves, doorway-page safeguards, Cloudflare hosting.
- Service taxonomy (2026-12-11): 27 services, 184 micro-services, 466 nano-services, with Semrush US volume, KD, CPC and intent for all 650 phrases (Semrush website, Bulk Analysis). Files: `docs/Electrician_Services_Keyword_Taxonomy.xlsx`, `research/01-service-keywords-semrush-ui.tsv`.
- City list (2026-12-11): 8,361 U.S. places with 5,000+ residents (4,900 incorporated, 1,559 towns/townships, 1,902 CDPs), comparing Census PEP Vintage 2025, the 2020 base and ACS 5-year 2019-2023 and 2020-2024. File: `docs/USA_Cities_5000plus_Population_Sources.xlsx`.

## Current — Build 3: services hub + first 6 service pages (done)
- **Pages (7 new, 16 total):** /services/ hub (868 words, problem-to-service table, hiring checklist) and service pages: generator installation (1,626 words), emergency electrician (1,502), EV charger installation (1,660), electrical repair (1,654), electrical panel upgrade (1,563), house rewiring (1,662).
- **Each service page:** quick answer with a sourced fact, what's included checklist, signs/causes table, numbered process, competitor-gap sections, cost factors (no prices), DIY vs. pro, 5–6 FAQs (FAQPage schema), sources + last-reviewed note, related services, 2 CTA boxes, Service + WebPage + BreadcrumbList schema with Wikipedia entity links.
- **Diagrams (inline SVG):** generator transfer switch, EV circuit sizing (125% rule), panel vs. service upgrade.
- **Photos:** 7 new Pexels photos converted to WebP 1200/800/480 (largest 135 KB), one page each (`src/photos.json`).
- **Sources opened:** EIA 2024 outage hours, CPSC generator CO deaths (≈85/yr), CPSC 516 aluminum wiring, CPSC 5133 AFCIs, ESFI AFCI, EPA home EV charging and charging basics, AFDC, IRS energy-credit FAQs (25C ended for property placed in service after 2025; 30C after June 30, 2026), Rewiring America panel upgrade.
- **Home:** title now "Electrical Services & Electricians Nationwide | BrightWyre"; H1 "Electrical Services Across the United States"; in-text links to EV charger and generator pages (1,798 words).
- **Checks:** audit PASS 0 issues (service word range raised to 1,000–2,000 per the approved Build 2 targets); readability FK 6.5–8.0; site audit clean; no overflow or console errors at 360/768/1280; Lighthouse mobile EV page 99/100/100/100, LCP 1.6 s, CLS 0. Every new service page has 3+ in-text inbound links.
- **Deferred to later builds:** "Local note" links and "near you" pills (need location pages, Build 4); "Helpful guides" cards (need guides, Build 5); glossary auto-links.

## Previous builds
### Build 2: research and site plan (approved 2026-12-12)
- **Plan doc:** "BrightWyre Site Plan — Build 2 Research" (https://claude.ai/artifact/9AmgCDRvRhgr36EVzfK31F).
- **Head terms:** "electrical services" 33,100/mo at KD 5 becomes the home primary; "electrician near me" 301,000 (KD 40) is the target for home and every city page.
- **Keyword map:** primary + secondary keywords for all 27 hubs, build batches 3, 3b–3e (`research/02-service-hub-keyword-map.csv`).
- **SERPs:** Semrush top 10 for the 6 Build 3 keywords; 10 competitor pages benchmarked (`research/05-competitor-benchmarks-build3.csv`). Length targets 1,300–2,000 words.
- **Cities:** "electrician {city}" checked for the 200 largest cities; 159 have 100+ searches. Wave 1 = 30 cities by volume × (100 − KD) (`research/03-city-demand-top200.csv`).

### Build 1: site foundation, core pages and legal pages (done)
- **Brand:** BrightWyre; logo set (house + lightning bolt mark, "Bright" + "Wyre" wordmark), app icons, favicon, social image. Design system "Midnight + Volt": #1b1f4b, #facc15 call buttons with dark text, #a16207 amber, #3341b0 links.
- **Engine:** forked from PipeMend's generator (`build.py`), rebranded; audit, readability and site-audit scripts; Cloudflare `_headers` (security headers, CSP, `pages.dev` noindex) and `_redirects`; contact-form function (Resend).
- **Photos:** 5 Pexels photos cropped 3:2 and converted to WebP at 1200/800/480 px (largest 106 KB), each used on one page only. List: `src/photos.json`.
- **Pages (9):** home (1,792 words, 7 FAQs, home electrical system diagram with legend, 12 service cards), About, Contact (with request form), Privacy policy, Terms, Disclaimer, Editorial policy, Accessibility, 404.
- **Services list:** 27 service hubs set in `src/services.json` with final URLs (`/services/{slug}/`). Cards show as text until each page is built, then link automatically.
- **Sources opened and cited:** U.S. Fire Administration residential electrical fires, CPSC Publication 516 (aluminum wiring), EPA home EV charging, CDC carbon monoxide, ESFI.
- **Checks:** audit PASS 0 issues; reading grade 5.6–7.1 (legal pages exempt); site audit clean; no overflow or console errors at 360/768/1280 px; Lighthouse mobile on home 100/100/100/100 (LCP 1.4 s, CLS 0).
- **Owner decisions applied (2026-12-12):** the call line is the owner's own business, open 24/7, 10+ years in business. Electrical work is done by independent local electrical contractors who hold the license; customers can check the license on the job. BrightWyre does not claim its own electrical license. Wording updated on home, About, Contact, Terms, Disclaimer (new "How BrightWyre works" section), Privacy, Editorial policy, footer and schema.
- **Still not claimed:** reviews, ratings, prices, certifications, awards, arrival times. The audit fails the build on banned wording, including "our electricians" and "we are licensed".

## Coming
| Build | Scope | Needs from owner |
| --- | --- | --- |
| 3b | Ceiling fan installation, outlet and GFCI installation, outdoor lighting, lighting installation, surge protection, commercial electrician | — |
| 3c–3e | Remaining 15 service hub pages, 6 per build | — |
| 4 | Locations hub + 51 state pages (licensing board, NEC edition adopted, housing age, utilities, storm risk) | — |
| 5 | Guides hub, glossary (50+ terms), first guides from the informational keywords (breaker keeps tripping, lights flickering, aluminum wiring, panel cost factors…) | — |
| 6+ | Wave 1 city pages (30) in batches of 10, then wave 2 (129), then micro-service pages (184) in batches | — |
| Launch | Buy domain, connect Cloudflare Pages, real toll-free number, email + Resend keys, Search Console and GA4 | Domain, number, email, keys |

## Open items / decisions needed
- **Domain:** brightwyre.us recommended (brightwyre.us as a redirect). Not bought yet.
- **Phone number:** 1-800-555-0199 is a placeholder in the 555-01xx range and cannot receive calls. Swap after deployment: change `phone_display` / `phone_e164` in `src/site.json`, rebuild, push.
- **Licensing (decided 2026-12-12):** the area contractor's license is checked on the job; BrightWyre presents itself as connecting callers with licensed local contractors, not as the licensed electrician. Some states (for example Texas, California and Florida) have rules on advertising electrical work; review before launch if a state regulator raises it.
- **Email:** add to `src/site.json` once the domain is bought.
- **Resend env vars** for the contact form: `RESEND_API_KEY`, `LEAD_TO_EMAIL`, `LEAD_FROM_EMAIL`.
- **Semrush:** use the Semrush website in the built-in browser only, not the MCP connector.

## Deployment
- Cloudflare Pages: connect `bobee1/ElectricianUSA`, branch `main`, framework preset None, no build command, build output directory `public`. `functions/` is picked up automatically for the contact form.
- The temporary `*.pages.dev` address sends `X-Robots-Tag: noindex` (set in `_headers`) until brightwyre.us is connected.

## How to build
```
python3 -I scripts/make_photos.py <download_dir>   # after adding photos to src/photos.json
python3 build.py                 # writes public/
python3 scripts/audit.py         # must print "PASS: 0 issues"
python3 scripts/readability.py   # reading grade <= 9, no repeated paragraphs
python3 scripts/siteaudit.py     # whole-site link, title, canonical, sitemap check
python3 scripts/make_logo.py src/static/img/brand && python3 scripts/make_brand_png.py   # after a logo change
```
