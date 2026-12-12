# BrightWyre — Build Status

Nationwide electrician services site. Brand **BrightWyre**, domain **brightwyre.com** (available at Spaceship on 2026-12-12, $9.48 first year; brightwyre.us also available, $4.14; neither bought yet).
Rules: "Local Service Site SEO Criteria & AI Prompt" (https://claude.ai/artifact/VJV1JuZvPmGccRmAsinGPr) and "Blog Post Criteria & SEO Writing Prompt" (https://claude.ai/artifact/Ax22YpCBzx4fBeVXiM2bmG).
Plan: "Nationwide Electrician Local Services Site — Build Plan" (https://claude.ai/artifact/4J7FJgbPEGX4g5cFcenm3N).
Full step log: [docs/RECORD-REGISTER.md](docs/RECORD-REGISTER.md).

Last updated: 2026-12-12 (Build 1 — phase 1 done)

## Previous
- Build plan written (2026-11-16): one national brand, gated city waves, doorway-page safeguards, Cloudflare hosting.
- Service taxonomy (2026-12-11): 27 services, 184 micro-services, 466 nano-services, with Semrush US volume, KD, CPC and intent for all 650 phrases (Semrush website, Bulk Analysis). Files: `docs/Electrician_Services_Keyword_Taxonomy.xlsx`, `research/01-service-keywords-semrush-ui.tsv`.
- City list (2026-12-11): 8,361 U.S. places with 5,000+ residents (4,900 incorporated, 1,559 towns/townships, 1,902 CDPs), comparing Census PEP Vintage 2025, the 2020 base and ACS 5-year 2019-2023 and 2020-2024. File: `docs/USA_Cities_5000plus_Population_Sources.xlsx`.

## Current — Build 1: site foundation, core pages and legal pages (done)
- **Brand:** BrightWyre; logo set (house + lightning bolt mark, "Bright" + "Wyre" wordmark), app icons, favicon, social image. Design system "Midnight + Volt": #1b1f4b, #facc15 call buttons with dark text, #a16207 amber, #3341b0 links.
- **Engine:** forked from PipeMend's generator (`build.py`), rebranded; audit, readability and site-audit scripts; Cloudflare `_headers` (security headers, CSP, `pages.dev` noindex) and `_redirects`; contact-form function (Resend).
- **Photos:** 5 Pexels photos cropped 3:2 and converted to WebP at 1200/800/480 px (largest 106 KB), each used on one page only. List: `src/photos.json`.
- **Pages (9):** home (1,792 words, 7 FAQs, home electrical system diagram with legend, 12 service cards), About, Contact (with request form), Privacy policy, Terms, Disclaimer, Editorial policy, Accessibility, 404.
- **Services list:** 27 service hubs set in `src/services.json` with final URLs (`/services/{slug}/`). Cards show as text until each page is built, then link automatically.
- **Sources opened and cited:** U.S. Fire Administration residential electrical fires, CPSC Publication 516 (aluminum wiring), EPA home EV charging, CDC carbon monoxide, ESFI.
- **Checks:** audit PASS 0 issues; reading grade 5.6–7.1 (legal pages exempt); site audit clean; no overflow or console errors at 360/768/1280 px; Lighthouse mobile on home 100/100/100/100 (LCP 1.4 s, CLS 0).
- **Not claimed anywhere (not confirmed yet):** 24/7, hours, years in business, reviews, prices, certifications. The audit fails the build if these words appear.

## Coming
| Build | Scope | Needs from owner |
| --- | --- | --- |
| 2 | Research and site plan: Semrush top-10 SERPs and competitor page benchmarks for the main service keywords; "electrician + city" volume and KD for the largest cities; city waves scored from the 8,361-place list; keyword map and URL plan for the 27 service hubs. Plan doc for approval. | Approve the plan |
| 3 | Services hub + first 6 service pages (emergency electrician, electrical repair, panel upgrade, EV charger installation, house rewiring, generator installation) | — |
| 3b–3e | Remaining 21 service hub pages, 6 per build | — |
| 4 | Locations hub + 51 state pages (licensing board, NEC edition adopted, housing age, utilities, storm risk) | — |
| 5 | Guides hub, glossary (50+ terms), first guides from the informational keywords (breaker keeps tripping, lights flickering, aluminum wiring, panel cost factors…) | — |
| 6+ | Wave 1 city pages in batches of 10, then micro-service pages (184) in batches | — |
| Launch | Buy domain, connect Cloudflare Pages, real toll-free number, email + Resend keys, Search Console and GA4 | Domain, number, email, keys |

## Open items / decisions needed
- **Domain:** brightwyre.com recommended (brightwyre.us as a redirect). Not bought yet.
- **Phone number:** 1-800-555-0199 is a placeholder in the 555-01xx range and cannot receive calls. Swap after deployment: change `phone_display` / `phone_e164` in `src/site.json`, rebuild, push.
- **24/7 and years in business:** not used. If you want them on the site (as on SootMend and PipeMend), confirm and they will be added; the audit's banned list will be updated.
- **Licensing statements to confirm:** pages say work is done by electricians who hold the license your state and city require, with a written estimate before work and permits when needed. Please confirm this matches how jobs are handled. Several states (for example Texas, California and Florida) restrict advertising electrical work to licensed contractors and may require a license number in ads; this needs a decision before launch.
- **Email:** add to `src/site.json` once the domain is bought.
- **Resend env vars** for the contact form: `RESEND_API_KEY`, `LEAD_TO_EMAIL`, `LEAD_FROM_EMAIL`.
- **Semrush:** use the Semrush website in the built-in browser only, not the MCP connector.

## Deployment
- Cloudflare Pages: connect `bobee1/ElectricianUSA`, branch `main`, framework preset None, no build command, build output directory `public`. `functions/` is picked up automatically for the contact form.
- The temporary `*.pages.dev` address sends `X-Robots-Tag: noindex` (set in `_headers`) until brightwyre.com is connected.

## How to build
```
python3 -I scripts/make_photos.py <download_dir>   # after adding photos to src/photos.json
python3 build.py                 # writes public/
python3 scripts/audit.py         # must print "PASS: 0 issues"
python3 scripts/readability.py   # reading grade <= 9, no repeated paragraphs
python3 scripts/siteaudit.py     # whole-site link, title, canonical, sitemap check
python3 scripts/make_logo.py src/static/img/brand && python3 scripts/make_brand_png.py   # after a logo change
```
