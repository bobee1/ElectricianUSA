# BrightWyre (brightwyre.com)

Static site for BrightWyre, a nationwide electrician services brand (repairs, panel upgrades, rewiring, lighting, generators, EV chargers, commercial and industrial work).

- Build status and what comes next: [STATUS.md](STATUS.md)
- Step-by-step log: [docs/RECORD-REGISTER.md](docs/RECORD-REGISTER.md)

## Build
```
python3 build.py              # writes public/
python3 scripts/audit.py      # must print "PASS: 0 issues"
python3 scripts/readability.py
python3 scripts/siteaudit.py
```
Cloudflare Pages: build output directory `public`, no build command (output is committed). `functions/api/lead.js` handles the contact form (needs `RESEND_API_KEY`, `LEAD_TO_EMAIL`, `LEAD_FROM_EMAIL`).
