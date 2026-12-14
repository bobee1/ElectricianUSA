# BrightWyre — Record Register

A dated log of every step. Newest entries at the bottom. Status: Done / In progress / Planned.

| # | Date | Build | Step | Status | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | 2026-11-16 | Plan | Nationwide electrician build plan written | Done | Claude doc https://claude.ai/artifact/4J7FJgbPEGX4g5cFcenm3N |
| 2 | 2026-12-11 | Research | Full electrical service taxonomy | Done | 27 services, 184 micro-services, 466 nano-services |
| 3 | 2026-12-11 | Research | Semrush Keyword Overview, Bulk Analysis (website, US database) for 650 phrases | Done | `research/01-service-keywords-semrush-ui.tsv`; `docs/Electrician_Services_Keyword_Taxonomy.xlsx`. Semrush MCP connector reported the account disabled; website used |
| 4 | 2026-12-11 | Research | U.S. places with 5,000+ residents, 4 Census sources compared | Done | 8,361 places; `docs/USA_Cities_5000plus_Population_Sources.xlsx` (PEP V2025, 2020 base, ACS 2019-23 and 2020-24) |
| 5 | 2026-12-12 | 1 | Repo confirmed: github.com/bobee1/ElectricianUSA (empty) | Done | Owner: nationwide sites live under bobee1 |
| 6 | 2026-12-12 | 1 | Owner decisions recorded | Done | Own business call routing (no network); toll-free placeholder tel:+18005550199; brand and domain left to Claude |
| 7 | 2026-12-12 | 1 | Brand names checked on Spaceship | Done | brightwyre.com + .us available; ampfolk.com + .us available; amperly.us, ohmly.us available (.com taken); voltnest.us registered |
| 8 | 2026-12-12 | 1 | Brand chosen: BrightWyre, brightwyre.com | Done | No business found using the name; not a trademark search |
| 9 | 2026-12-12 | 1 | Read site criteria and blog criteria docs | Done | Rules applied to every page |
| 10 | 2026-12-12 | 1 | Generator forked from PipeMend and rebranded | Done | `build.py`, scripts, CSS, JS, `_headers`, `_redirects`, contact function |
| 11 | 2026-12-12 | 1 | Design system "Midnight + Volt" | Done | #1b1f4b, #facc15 (buttons, dark text), #a16207, #3341b0; AA contrast |
| 12 | 2026-12-12 | 1 | Logo, app icons, favicon, social image | Done | `scripts/make_logo.py`, `scripts/make_brand_png.py` |
| 13 | 2026-12-12 | 1 | 27 service hubs and URLs fixed | Done | `src/services.json` |
| 14 | 2026-12-12 | 1 | Pexels photos downloaded, cropped 3:2, converted to WebP (1200/800/480) | Done | IDs 34054464, 32391477, 27355836, 5691588, 7285965; all under 110 KB |
| 15 | 2026-12-12 | 1 | Sources opened for facts | Done | USFA residential electrical fires 2014-16; CPSC Pub. 516; EPA home EV charging; CDC carbon monoxide; ESFI |
| 16 | 2026-12-12 | 1 | Home page written | Done | 1,792 words, 7 FAQs, electrical system diagram + legend, 12 service cards |
| 17 | 2026-12-12 | 1 | Trust and legal pages written | Done | About, Contact (form), Privacy, Terms, Disclaimer, Editorial policy, Accessibility, 404 |
| 18 | 2026-12-12 | 1 | Audit, readability, site audit | Done | PASS 0 issues; FK 5.6–7.1 (legal exempt) |
| 19 | 2026-12-12 | 1 | Responsive check 360/768/1280 + Lighthouse | Done | No overflow or console errors; home 100/100/100/100, LCP 1.4 s, CLS 0 |
| 20 | 2026-12-12 | 1 | STATUS.md, register and README written; committed and pushed | Done | Branch `main` |
| 21 | 2026-12-12 | 1 | Owner decisions: 24/7 yes, 10+ years yes, own-business call line; area contractor's license checked on the job | Done | site.json availability/years set; audit banned list updated |
| 22 | 2026-12-12 | 1 | Wording updated to "connects you with licensed local electrical contractors" | Done | Home, About, Contact, Terms, Disclaimer (How BrightWyre works), Privacy, Editorial, footer, schema |
| 23 | 2026-12-12 | 1 | Re-audit | Done | PASS 0 issues; home 1,798 words; readability PASS |
| 24 | 2026-12-12 | 2 | Semrush head terms and hub keywords (95 phrases) | Done | `research/04-hub-and-head-terms-semrush-ui.tsv`; "electrical services" 33,100 KD 5 |
| 25 | 2026-12-12 | 2 | Keyword map for 27 hubs, build order 3/3b–3e | Done | `research/02-service-hub-keyword-map.csv` |
| 26 | 2026-12-12 | 2 | "electrician {city}" for 200 largest cities; waves scored | Done | 159 cities 100+/mo; wave 1 = 30; `research/03-city-demand-top200.csv` |
| 27 | 2026-12-12 | 2 | Semrush SERP top 10 for 6 Build 3 keywords; 10 competitor pages benchmarked | Done | `research/05-competitor-benchmarks-build3.csv`; SEO Writing Assistant locked, lengths estimated |
| 28 | 2026-12-12 | 2 | Site plan doc for owner approval | Done | https://claude.ai/artifact/9AmgCDRvRhgr36EVzfK31F |
| 29 | 2026-12-12 | 3 | Owner approved the Build 2 plan | Done | "APPROVED — Build 3, follow our rules" |
| 30 | 2026-12-12 | 3 | 7 Pexels photos picked, converted to WebP 1200/800/480 | Done | IDs 6349402, 40736532, 257736, 7647233, 32497160, 27355833, 3616763 |
| 31 | 2026-12-12 | 3 | Sources opened for service facts | Done | EIA, CPSC (CO, 516, 5133), ESFI, EPA, AFDC, IRS, Rewiring America |
| 32 | 2026-12-12 | 3 | Services hub + 6 service pages written | Done | 1,502–1,662 words each; 3 SVG diagrams; FAQs, sources, schema |
| 33 | 2026-12-12 | 3 | Home title/H1 moved to "Electrical Services"; in-text links added | Done | Home 1,798 words |
| 34 | 2026-12-12 | 3 | Audit, readability, site audit, responsive, Lighthouse | Done | PASS 0 issues; FK 6.5–8.0; EV page 99/100/100/100 |
| 36 | 2026-12-13 | Launch | Owner bought brightwyre.us on Spaceship; domain, canonicals, sitemap, robots, headers and lead sender switched from .com to .us | Done | Audit PASS 0 issues |
| 37 | 2026-12-13 | Launch | Owner deployed to Cloudflare Pages (brightwyre.pages.dev) and attached brightwyre.us; pages.dev confirmed noindex via X-Robots-Tag, .us indexable | Done | Checked live headers |
| 38 | 2026-12-14 | Launch | Owner submitted sitemap to Google Search Console (15 pages discovered) and Bing Webmaster Tools | Done | — |
| 39 | 2026-12-14 | Launch | GA4 G-1K4HGXP69N on all 16 pages, with click_to_call and generate_lead events; CSP allows Google Analytics; privacy policy names Google Analytics and its cookies | Done | Audit PASS |
| 35 | — | 3b | Next 6 service pages | Planned | Ceiling fan, outlet/GFCI, outdoor lighting, lighting, surge protection, commercial |
