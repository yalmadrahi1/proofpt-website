# Proof website autopilot log

Newest run first. Keep the last 20 runs.

## Waiting for the clinical reviewer

- **Open question (flagged 2026-12-24, no change made):** /services/functional-capacity-evaluation.html "Insurance considerations" wording vs who usually pays for an FCE. Zubair Fayyaz, PT, DPT to confirm or rewrite (row in docs/clinical-review-queue.md).
- Earlier: /guides/fce-physical-demand-levels-michigan.html was approved by Zubair Fayyaz, PT, DPT on 2026-12-12 (relayed by Yousef); dated byline + reviewedBy/lastReviewed schema stamped and shipped same day.

## Approved

- **2026-11-25 — 42 clinical pages, dated reviewed-by (PR #9).** Zubair Fayyaz, PT, DPT and Justin Jwad, DC reviewed and approved all 42 queued pages on 2026-11-25 (relayed by Yousef; mapping confirmed). Reviewer of record: Justin Jwad, DC on the 34 musculoskeletal pages; Zubair Fayyaz, PT, DPT on the 8 PT-scope pages. 41 stamped with "Reviewed by <name> on November 25, 2026" + `reviewedBy`/`lastReviewed` schema. Full record: docs/clinical-review-queue.md.
- **2026-12-03 — FCE service page reviewed-by byline (PR #23).** /services/functional-capacity-evaluation.html stamped "Reviewed by Zubair Fayyaz, PT, DPT on November 25, 2026" + `accountablePerson`/`reviewedBy`/`lastReviewed` schema, from the recorded 2026-11-25 approval; the rank-experiment freeze lifted with the Dec 2 read.

## Runs

### 2027-01-01: daily growth run

**Data used:** own scan of the 167 pages, and web search. Semrush not used (350 units at the last reading, Dec 28, under the 500 floor until the 12th). The January 2027 core update is preannounced; no rollout start was found in the copies read today. Home, request and cost guide pages opened live: all load, with call links and the request form. The 2027 Medicare figures from #45 are now live.

1. **FCE service page** (goals P1, P2, P9): two logistics answers added, with matching FAQ markup: how to arrange an FCE before opening (links to /refer.html and the phone), and what to bring and wear. Both restate the page itself and the published FCE Prep Builder. Two Michigan FCE provider pages read today (a Flint clinic and a hospital system) do not say what to bring. No statement about what an FCE measures or means was changed.
2. **Links** (goal P8): laser therapy, IASTM and kinesiology taping were linked only from the services index. Two related service pages each now link to them. Baseline 1 page each; now 3.
3. **Heading order:** 15 pages, including contact, request an appointment and refer, jumped from h1 to h3. Fixed with the same look (screenshots at 390 and 1280 px are pixel-identical to the old pages). ci_static now fails on a skipped level.

**Still waiting:** Zubair Fayyaz, PT, DPT on the FCE page's "Insurance considerations" wording (flagged 2026-12-24). Review effect from Jan 29, 2027.

### 2026-12-31 — scheduled autopilot

**Google guidance checked (2026-12-31):** Google Search Status Dashboard incident pages read (stored copies): December 2025, March 2026 core updates and February 2026 Discover update, all completed. **January 2027 core update:** preannounced (Google: "scheduled to be released in January 2027", focus on freshness and longer, complex questions; via Search Engine Roundtable). No start found on the dashboard pages read this run; the Dec 24 entry read it as listed active from Dec 16. Treated as imminent or rolling either way: no title, meta or body rewrites. **Gap:** the dashboard's main incident list and the Search Central changelog were not opened this run. Search Console, GA4, GBP and the generative-AI setting: not accessible from this session (unchanged).

**Dec 1 re-check:** still no decision recorded. Eastpointe/Roseville and the 8 short condition pages left untouched.

**Data used:** Semrush connector refused the first call (no API units left; 0 units used). No Projects tool in this session, so the weekly-rank, new-baseline and semrush-monthly docs were not read. Newest per-keyword data is Dec 16 (15 days old, over the 14-day limit), newest crawl Dec 23. So this run was limited to technical and accuracy fixes. Repo audit: 167 pages, ci_static 0 problems before the change.

**PR:** branch autopilot/2026-12-31-run (number in the PR list). Pre-approved scope: opening-date clarity and tests. No clinical statement changed.

1. **January reset guide no longer implies Proof can be booked now** (guides/insurance-visits-reset-january.html). The page peaks this week (benefits reset Jan 1) and said "book early", "Evaluations booked in the first weeks" and "we'll run your numbers" about December care, which Proof cannot give before February 2027. The three bullets now say Proof opens in February 2027, a request is not an appointment, and December care is for the current provider. Clinical text unchanged. dateModified and sitemap lastmod set to 2026-12-31. Baseline: 3 open-now phrases. Acceptance: 0, enforced by CI. Follow-up: Jan 7.
2. **About page:** "Same-week evaluations" now reads "as our planned standard from opening day" (about.html), matching the FAQ.
3. **Test:** ci_static bans "book early", "booked in the first weeks" and "we'll run your numbers" (verified: fails on the old guide, passes now).

**Skipped, and why:** no Semrush reads (no units); no title/meta/body work for P1/P3 (data over 14 days old and a core update imminent or rolling); no new pages; footer "© 2026" left until the Jan 7 run (it becomes stale on Jan 1); FCE and Macomb pages not touched.

**Decisions/access needed:** Semrush units (top-up or the monthly reset); a Search Console pull for the Dec 1 decision rule (Ali, A9).

**Measure next run:** January 2027 core update status on the official dashboard; ranking URL for "functional capacity evaluation sterling heights" (P1, due Jan 31) and "physical therapy sterling heights" once units return; update the footer year; first run of January reports the goal table.

### 2026-12-25: daily growth run

**Data used:** Semrush site audit info only (100 units; 1,050 left): crawl finished Dec 23, 0 errors, 8 warnings, 23 notices. No position read (units below the 5,000 floor). The home page and the request page were opened live: both load, call links and the request form are present. The January 2027 core update is still listed as active, so no titles or page rewrites.

1. **Cost guide, 2027 Medicare figures** (goals P6, P7). It is the top Search Console page (1,184 impressions, 6 clicks, Dec 12 read) and its title says 2027, but it gave no 2027 Medicare numbers. Added the $292 Part B deductible, the usual 20% share and the $2,540 therapy threshold, one matching question in the FAQ and its markup, and links to the CMS and Medicare.gov sources opened this run. Replace the figures each November.
2. **Direct access guide:** quotes and links MCL 333.17820 (read this run, current through PA 114 of 2026). "Per episode" removed because the statute does not say it. Senate Bill 144 (2025) would add duties to this law; the statute read this run does not include it. Re-check at the next annual review.
3. **FCE service page** (goals P1, P2): the referral section had only a phone number and an email. Added a "Send an FCE referral" button to the existing /refer.html form. The form itself is unchanged.

No clinical text changed. Baselines: the cost guide figures above; FCE ranks from Dec 16. Review effect from Jan 22, 2027.

### 2026-12-24 — scheduled autopilot

**Google guidance checked (2026-12-24):** **December 2026 core update: completed Dec 18, 2026** (launched Dec 2, 16-day rollout; Google quote "The rollout was complete as of December 18, 2026", via Search Engine Roundtable Dec 18 and Marketing4eCommerce Dec 18). This corrects the Dec 17 entry's "started Nov 24" reading. The official status dashboard (stored copy, last updated Dec 23 18:39 PST) lists **"January 2027 core update" as Active, start Dec 16 2026 10:00 PST**, impacting Ranking, with no end time. Treated as rolling. **Gap:** the official incident page for the Dec 2026 update and the Search Central changelog (developers.google.com/search/updates) could not be opened (fetch permission not answered), so no new documentation entries were checked this run. Impact on Proof: no title/meta/body rewrites, no index removals. Technical accuracy fixes only. Core-update impact analysis: the earliest full post-completion week is Dec 19–25, so the comparison can run from Dec 26 at the earliest. It needs Search Console, and the January update (if it is rolling) will overlap it. Search Console, GA4, GBP and the generative-AI setting: not accessible from this session (unchanged).

**Dec 1 re-check:** still no decision recorded. Eastpointe/Roseville and the 8 short condition pages were left untouched, including this run's markup fix (see skipped).

**Data used:** Semrush connector, tracking_campaign_dates only (100 units). **api_units_left 1,150**, under the 5,000 floor, so all other Semrush calls were skipped (no visibility, positions or Site Audit). The campaign shows dates through Dec 25. The weekly-rank, new-baseline and semrush-monthly project docs could not be reached (no Projects tool in this session). Newest per-keyword data: Dec 16 (in the Dec 17 entry, 8 days old). Newest crawl: Dec 23 (Dec 23 entry). Repo audit was used for the rest: 167 pages, 166 sitemap URLs (404 excluded), no indexable page missing from the sitemap, no broken internal links.

**PR #44** (branch autopilot/2026-12-24-run). Pre-approved scope: structured data, llms.txt accuracy and tests. No clinical text changed.

1. **Planned hours no longer marked up as current hours (14 pages).** Every page shows "planned hours Mon–Fri 7a–7p, Sat 8a–1p (final hours published before opening)". The MedicalClinic JSON-LD stated those hours as current `openingHoursSpecification`, with no qualifier. That broke the rules that markup must match visible content and that the site must never imply Proof is open. The property was removed from markup. The visible planned hours stay. Re-add it with the confirmed hours at opening. Files: index.html, es/index.html, locations/sterling-heights-mi/index.html, services/post-surgical-rehabilitation.html, areas-served/{center-line, clinton-township, fraser, harrison-township, macomb-township, madison-heights, shelby-township, troy, utica, warren}-mi/index.html. Baseline: 16 pages had current-hours markup. Acceptance: 0 non-frozen pages, enforced by CI, and the Rich Results test shows MedicalClinic still valid (address and telephone kept). Follow-up: the opening-window run (final hours) and the Jan 7 read.
2. **llms.txt clinic line:** "first clinic" → "Proof's one clinic" (this matches the clinic page), and the planned-hours qualifier was added.
3. **Test:** ci_static now fails on `openingHoursSpecification` without `validFrom` on non-frozen pages. Verified: it fails on the old pages and passes now.

**Flagged for the clinical reviewer, no change made:** the FCE service page section "Insurance considerations" says skilled PT is a standard benefit under Medicare, commercial plans, no-fault and workers' comp. FCEs are commonly paid by the referring payer, employer or attorney rather than a health plan. Zubair should confirm or rewrite (row added to docs/clinical-review-queue.md).

**Skipped, and why:** Eastpointe/Roseville still carry the current-hours markup (frozen until the Dec 1 decision, and exempt in the test). No title/meta/body changes while a core update is listed as active. No new pages. No Semrush pulls (units). Sitemap lastmod was not changed (the markup-only change is not a meaningful content change). The open Dec 17 items are unchanged: FCE service page vs home for "functional capacity evaluation sterling heights", and the clinic page vs Macomb page for "physical therapy sterling heights".

**Decisions/access needed:** Semrush units (1,150 left) need a top-up or the monthly reset before the next per-keyword read. A Search Console pull from Dec 26 or later for the Dec 1 decision rule (Ali, A9).

**Measure next run:** the ranking URL for the two P1/P3 queries (newest weekly rank doc); the January 2027 core update status on the official dashboard; Site Audit errors after the next Friday crawl (expect no new markup errors).

### 2026-12-23 (Yousef in chat): speed, titles, tool markup

- Evidence: Semrush overview (Yousef's screenshot) showed Core Web Vitals 0%; connector crawl of Dec 23: 6 errors (WebApplication markup), 15 warnings (8 long titles, 7 low text/HTML), 23 notices.
- Fonts served from /assets/fonts (was a render-blocking Google Fonts stylesheet on all 167 pages), with metric-matched fallbacks; home photo served as WebP (18 to 36 KB, was 128 KB JPEG).
- 22 titles over 70 characters shortened, same meaning. Six tools marked up as WebPage: app markup needs a rating or review, and Proof has none.
- Local Lighthouse, mobile, after: LCP 1.4 to 1.8 s, TBT 0 to 160 ms, CLS 0 on 6 pages (analytics could not load in the test).
- No clinical text changed. New CI checks for all three.

### 2026-12-17 — scheduled autopilot

**Google guidance checked (2026-12-17):** Search Central changelog (developers.google.com/search/updates) read directly: Dec 2 "Consolidated the AI features documentation into the AI optimization guide", Dec 1 "tips for using new generative AI reporting in Search Console", Nov 24 "generative AI controls and attribution" + "ranking section"; nothing specific to local or health sites; no structured-data change affecting this site. **December 2026 spam update:** started Dec 8, complete Dec 9 (SER, quoting Google's status post). **December 2026 core update:** still rolling — SER headline Dec 16 "Began Rolling Out Two Weeks Ago" (the Dec 12 entry read the official dashboard as started Nov 24; either way it had not completed by Dec 16). **January 2027 core update preannounced** Dec 16 (SER headline: freshness, longer complex queries). **Gap:** the official status-dashboard incident pages for the Dec core/spam updates and the two SER articles could not be opened this run (fetch permission not answered); status taken from headlines and the Dec 12 dashboard read. Impact: still no broad rewrites, no index removals; internal links, navigation and technical work only. Search Console, GA4, GBP, the generative-AI setting: not accessible (unchanged).

**Dec 1 re-check:** still no decision recorded (needs GSC after the core update completes + 1 week). Eastpointe/Roseville + the 8 short condition pages left untouched (also excluded from this run's sitewide header link).

**Data used (Semrush connector, estimates):** units at start ≈20,030; used ≈2,400 (campaign dates 100, visibility 100, per-keyword 2,000, Site Audit info/snapshots/meta 300); left **17,630**. Weekly-rank / new-baseline / semrush-monthly project docs: not reachable from this session (no Projects tool), so per-keyword positions were pulled live. Position Tracking 31708634_5685808 (desktop, Sterling Heights) **Dec 9 → Dec 16** (Dec 10–15 show 0 = no collection on those days, not a drop): visibility **4.76% → 7.76%**. Keywords: "functional capacity evaluation sterling heights" **#4 → #1, but via the home page** (goal P1 wants the FCE service page); "functional capacity evaluation near me" #9 (Macomb page); "physical therapy sterling heights" **#77 via the Macomb Township page** (not the clinic page or home); "dry needling sterling heights mi" #34 → #15 (dry-needling service page); "workers comp physical therapy michigan" #4 → #12 (workers'-comp guide); "no fault physical therapy michigan" #16 → #45 (no-fault guide); "workers compensation PT near me" #16 → #15; "proof physical therapy" #3; "physical rehab" #38 → out, "physical rehab therapy" #57 → out, "rehabilitation and physical" #89 → out; "functional capacity evaluation michigan" still not in the top 100. Mid-rollout movement — not acted on beyond internal links. Site Audit (crawl ≈Dec 11, snapshot 6b1b3f0d): 188 pages, **errors 6** (the 6 known WebApplication markup items, left as is), warnings 14 (7 long titles, 7 low text/HTML), notices 21 (19 "only one internal link": 13 PDFs, 3 CSVs, 2 contact.html?svc= URLs, and **/es/**; 1 no HSTS — host setting; 1 content not optimized).

**PR:** branch autopilot/2026-12-17-run (number in the PR list; see below). All changes are pre-approved scope (internal links, anchor text, menus, tests). No clinical text changed.

1. **FCE service page gets the Sterling Heights anchor (goal P1).** Home route card heading → "Get a Functional Capacity Evaluation in Sterling Heights" (links to /services/functional-capacity-evaluation.html); clinic page list item "FCE" → "Functional Capacity Evaluations (FCE)"; Macomb page "FCE page" → "Sterling Heights FCE page". Data point: the query ranks #1 via the home page, not the service page. Baseline: ranking URL = home. Acceptance: the service page becomes the ranking URL while holding the top 3. Follow-up: Jan 7 (after the core update settles) and the Jan 31 goal date. Files: index.html, locations/sterling-heights-mi/index.html, areas-served/macomb-township-mi/index.html.
2. **Clinic page gets "physical therapy in Sterling Heights" anchors (goal P3).** The "Where care happens" line on 10 areas-served pages now links "physical therapy clinic in Sterling Heights" to /locations/sterling-heights-mi/; home's clinic link reads "Physical therapy in Sterling Heights: clinic page". Data point: the query ranks #77 via the Macomb Township page; the clinic page had 166 "Sterling Heights Clinic" menu anchors but almost no contextual ones. Baseline #77 (Macomb URL). Acceptance: clinic page or home becomes the ranking URL, then top 50. Follow-up Jan 7. Files: areas-served/{center-line, clinton-township, fraser, harrison-township, macomb-township, madison-heights, shelby-township, troy, utica, warren}-mi/index.html, index.html. Frozen Eastpointe/Roseville not touched.
3. **Español link in the pre-launch bar on 163 English pages** (was on the home page only). Data point: Site Audit "/es/ has only one internal link". Acceptance: /es/ leaves that notice on the next Friday crawl. 404.html uses the absolute /es/ path. Eastpointe/Roseville skipped (frozen).
4. **Tests:** ci_static now fails on duplicate `<title>`s across indexable pages and on an English pre-launch bar without the Español link (verified: 165 failures on the old main, 0 now; frozen pages exempt).

Skipped / held, and why: no title/meta/body rewrites while the December core update rolls (incl. the no-fault guide drop #16 → #45 and the generic "physical rehab" losses); no new pages; nothing new for clinical review (no clinical statement changed); WebApplication rating errors (no self-serving review markup); HSTS (host); 7 long titles (cosmetic, ranking risk mid-update). Home vs clinic page both target "physical therapy sterling heights" — consolidation decision deferred until after the core update + 1 week, with GSC data.

Measure next run: does the FCE service page replace home for "functional capacity evaluation sterling heights"; which URL ranks for "physical therapy sterling heights"; /es/ internal-link notice; core update completion date (official dashboard), then the Dec 1-rule GSC pull.

### 2026-12-12 — growth mandate (interactive)

**CORRECTION to the 2026-12-10 entry:** that run recorded the **December 2026 core update** as "announced, not started," based on third-party trackers because the official dashboard could not be fetched that run. That was **wrong.** The **official Google Search Status Dashboard** shows the December 2026 core update **started Nov 24, 2026 and was still rolling on Dec 12** (impacts "Ranking"). Trackers lagged the dashboard. Lesson reinforced: verify update status from status.search.google.com, not trackers.

**Baseline verified with real evidence (not the Semrush estimate):** Google Search Console, last 3 months — **31 clicks / 14.9K impressions / avg position 51.4.** Impressions are dominated by high-volume non-brand local terms ("physical therapy warren mi" 238 impr / 0 clicks, Warren variants ~1,060 impr; "physical therapy sterling heights mi" 158/0) where Proof ranks ~position 50; clicks are tiny and branded. Top page by both clicks and impressions: guides/physical-therapy-cost-michigan.html (6 clicks / 1,184 impr). **The Semrush visibility swing is those high-impression terms wobbling in rank during the active core update** — not a penalty, not a technical fault. Corrected diagnosis: claude/proof-visibility-decline-diagnosis-2026-12-12.md.

**Shipped (additive, core-update-safe — PR #33, merged, live, Pages deploy success):**
- New asset guides/fce-physical-demand-levels-michigan.html + guides/data/physical-demand-levels.csv — the five federal physical-demand levels from 20 CFR §404.1567 + DOL frequency defs, Michigan workers'-comp/no-fault/SSDI usage, Dataset + FAQ schema. Modeled on the top GSC earner (cost-michigan guide).
- 6 inbound internal links (FCE service page, guides index, return-to-work-FCE guide, for-employers/-attorneys/-physicians); sitemap +1 (164 URLs); llms.txt page map.
- Clinical-review integrity: no reviewer byline claimed; "clinical review pending"; routed to the review queue for Zubair.
- Validation: ci_static 165 pages / 0 problems; npm test pass; live render verified.

**Held (deliberately, during active rollout):** thin-page (A9) noindex/consolidate for Eastpointe/Roseville + 8 short condition pages — all low-impression in GSC — deferred until the core update completes, then apply a data-led rule.

**Next measurement:** ~Dec 16 weekly Semrush read (scheduled task set) + a GSC re-pull after the core update finishes.

### 2026-12-10 — scheduled autopilot

**Google guidance checked (2026-12-10):** December 2026 core update is **announced, not started** as of the newest sources read (Masai Dec 7, Numinix Dec 8; SEJ and Search Engine Land coverage agrees); no start found by Dec 10. November core update completed Nov 24 (SER). No spam update in the window. Other reported items, secondary sources: Dec 1 Search Central post on visibility in AI search; Dec 1 Search Console added clicks/CTR to its generative-AI reports. **Gap:** the official Status Dashboard and documentation changelog could not be opened this run (fetch permission not answered). Impact: accuracy and technical fixes only, no broad rewrites. Search Console, GA4, GBP: not accessible (unchanged).

**Dec 1 re-check:** still **no decision recorded** (needs Search Console, Ali task A9, due Dec 12). Eastpointe/Roseville + 8 short condition pages left alone.

**Data used:** Semrush units left **1,390** (below the 5,000 floor) → Semrush skipped after one call (tracking_campaign_dates, 100 units; a Dec 9 read exists but was not pulled). Newest usable read: Dec 2 (8 days old), from the previous entry. Project docs not reachable (no Projects tool). Repo audit used for the rest.

**PR:** branch autopilot/2026-12-10-run.

1. **llms.txt: never-allowed claims removed** ("no visit cap", "typically $0", "all auto no-fault carriers"; also "definitive", "automatically", and access standards stated as current). Referral section and a fuller FCE line added. Baseline: 3 banned claims served to answer engines (ci_static read only .html). Acceptance: 0.
2. **Wording that implied Proof is open, corrected:** home + es "Need care today? Call" → Proof isn't open, see a doctor or an open clinic, 911 in an emergency; programs/ "Your patients, seen this week"; for-attorneys "Attorneys send clients here"; direct-access guide scheduling standard; FCE service page, conditions/work-injury FAQ and FCE Prep Builder tense. "Same-week evaluations / no-fault specialists" removed from home, es and about metas/schema.
3. **FCE referrer pages:** for-employers and for-attorneys titles, H1s and metas now name FCE; FCE links added on for-employers, for-attorneys, for-physicians. Removed an unsupported outcome claim ("Work injuries resolved faster ... prevented before they're recordable"). Baseline (Dec 2, est.): FCE terms rank via the Macomb page (#1, #8), service page not in the top 100. Follow-up: Dec 16 read, then Jan 7.
4. **Clinic page:** links to the Utica and Macomb Township pages and the areas hub. Baseline: "physical therapy sterling heights" not in the top 100 (Dec 2). Follow-up Jan 7.
5. **"in-network with the major plans" → "the plans listed on our insurance page"** (10 city pages, 3 service pages; frozen Eastpointe/Roseville not touched, so they still carry the old phrase).
6. **Test:** ci_static now applies the banned-claim list to llms.txt and adds the three open-now phrases (verified it fails on the old llms.txt and programs/index.html).

Skipped / held: no new pages; no new clinical claims (awareness rows only in the review queue). Post-offer testing legality wording on for-employers left as is.

**Decisions / access needed:** (a) Semrush units need a top-up or reset before the next run; (b) GSC pull (A9); (c) confirm the in-network list is actually contracted before opening, since pages state it in the present tense; (d) still open: does the "no visit cap" ban cover the accurate no-fault wording?

Measure next run: Dec 9/16 read (FCE ranking URL; first "physical therapy sterling heights" appearance); core-update start.

### 2026-12-03 — scheduled autopilot

**Google guidance checked (2026-12-03):** The **December 2026 core update** was preannounced on the Search Status Dashboard on Nov 24 ("scheduled to be released in December 2026"; focus: longer/complex questions and personalization). A Google spokesperson told SER "not imminent". No rollout start found as of Dec 3 (SER Nov 24, SEJ Nov 24). The ranking-incident history page could not be fetched this run (permission timeout), so that gap is flagged. November 2026 core update: completed ≈Nov 24. Impact: avoid broad content rewrites until the December update completes plus one full week; technical and accuracy fixes only. Search Console, GA4, GBP and the generative-AI setting are not accessible to this session (owner-gated, unchanged gap).

**Dec 1 core-update re-check:** The decision rule needs Search Console, which is not accessible, so **no decision recorded**. Eastpointe/Roseville and the 8 short condition pages stay frozen. Decision needed: Yousef or Ali pulls GSC per docs/core-update-compliance-2026-11.md §4.

**FCE/Macomb freeze:** The policy's condition (4 weekly reads after Nov 7) is met by the campaign dates Nov 11, 18, 25 and Dec 2, so the freeze is lifted from this run. The FCE byline stamp (Zubair, 2026-11-25, recorded) ships as its own PR.

**Data used:** Semrush connector, Position Tracking 31708634_5685808 (desktop, Sterling Heights), Nov 25 → **Dec 2** (estimates). Visibility 0.77% → **9.07%**. Ranking: "functional capacity evaluation sterling heights" **#1** (Macomb page, AIO), "functional capacity evaluation near me" #7→**#8** (Macomb), "workers compensation PT near me" #12→**#15** (Macomb), "workers comp physical therapy michigan" **#4** (guides/workers-comp-physical-therapy-michigan.html, AIO), "proof physical therapy" **#2** (home), "physical rehab" #37 (/services/), "no fault physical therapy michigan" #58 (home), "dry needling sterling heights mi" #91 (chiropractic page). Not in the top 100: "physical therapy sterling heights" (~110/mo est.), "functional capacity evaluation michigan", "physical therapy after car accident", "shockwave therapy near me" and 7 generic terms. Site Audit (crawl finished Nov 27): **errors 195 → 6** (the 6 expected WebApplication rating items), warnings 14, notices 9, 149 healthy / 172 crawled. Units used ≈ 2,400 (left 45,520). Projects-tool docs (weekly-rank / baseline / semrush-monthly) were not reachable from this session, so live connector data was used.

**PR #22** (autopilot/2026-12-03-run). All changes are pre-approved scope.
1. **Never-allowed cost claims removed**: "often $0", "little to no out-of-pocket", "owe nothing" and "usually nothing" → "what you owe, if anything, depends on your PIP level and any deductible" (the site's existing wording). Files: index.html, es/index.html, faq.html, insurance.html, conditions/auto-accident-injury.html, guides/michigan-no-fault-physical-therapy-guide.html, guides/physical-therapy-cost-michigan.html, guides/physical-therapy-after-car-accident.html, guides/michigan-car-accident-statistics.html, tools/coverage-checker.html (output text only, no calculation change). Data point: the policy "Never" list. Acceptance: ci_static has 0 banned-claim hits.
2. **"Computerized testing" claim removed** (→ measured/instrumented): conditions/back-pain, elbow-wrist-hand-pain, work-injury, auto-accident-injury; programs/for-attorneys, for-employers, balance-fall-prevention, sports-performance; proof-of-outcomes; what-to-expect; llms.txt.
3. **FCE contextual links** to /services/functional-capacity-evaluation.html from guides/return-to-work-after-injury-fce.html, services/work-injury-rehabilitation.html and programs/for-employers.html. Data point: FCE queries rank via the Macomb page, not the service page. Baseline: the FCE page is not in the top 100 for any tracked FCE term. Acceptance: the service page enters the top 100 for an FCE term, or becomes the ranking URL. Follow-up: Dec 16 read.
4. **Sitemap**: added /areas-served/macomb-township-mi/ and /areas-served/utica-mi/ (indexable, self-canonical, previously missing). lastmod 2026-12-03 for the 21 changed URLs.
5. **Test**: test/ci_static.py fails on the banned claim phrases (verified it flags 16 pages on the old main).

Skipped / held, and why:
- **"no set/hard visit cap" wording** (no-fault and Medicare, about 10 pages): accurate as stated (no statutory visit count; the limit is the PIP dollar level or medical necessity) and not the literal banned phrase. Left as is. **Decision for Yousef:** does the "no visit cap" ban cover these accurate legal statements?
- **Workers' comp "$0 to you for authorized care"**: accurate for Michigan workers' comp. Kept.
- Eastpointe/Roseville and the 8 short condition pages: still frozen (no Dec 1 decision). FCE title/meta: no change this run, so the link effect can be measured first.
- "physical therapy sterling heights" not ranking: no page change. Main levers are off-site (GBP, citations: Ali's tasks A1–A4).
- No new pages and no new clinical claims, so nothing new for clinical review. The 4 reviewed pages that got non-clinical wording edits are listed in docs/clinical-review-queue.md.

Measure next run: Dec 9 read (FCE service page vs Macomb ranking URL; "physical therapy sterling heights" first appearance); December core update start or completion; next Site Audit stays at ≤6 errors.

### 2026-11-26 — scheduled autopilot (Thanksgiving)

**Google guidance checked (2026-11-26):** Search Status Dashboard — November 2026 core update started Nov 10, listed duration 13 days 20 h (≈ complete Nov 24); no spam or other ranking incidents in November. Dashboard also shows a "December 2026 core update" entry dated Nov 24 marked "Information" (announcement only — re-check its status next run). Impact: per the core-update protocol, no impact analysis until ≥1 full week after completion (earliest Dec 1); the Dec 1 re-check in docs/core-update-compliance-2026-11.md has **not** recorded a decision yet, so eastpointe/roseville + the 8 short condition pages stay frozen. Search Console / GA4 / GBP / generative-AI setting: not accessible to this session (owner-gated) — unchanged gap.

**Data used:** Semrush connector — Position Tracking 31708634_5685808 (desktop, Sterling Heights), dates Oct 28 → Nov 25; visibility (estimate) **0.17% (Nov 18) → 1.46% (Nov 25)**. Per-keyword pull done this run (weekly-rank doc not reachable from this session): only 2 of 19 keywords rank — "functional capacity evaluation near me" **#59 → #7** and "workers compensation physical therapy near me" **#82 → #12**, both now ranking via **/areas-served/macomb-township-mi/** (frozen) rather than the FCE / work-injury service pages; 10 keywords were added to the campaign Nov 26 and have no reads yet (incl. "physical therapy sterling heights", ~110/mo est.). Site Audit snapshot 6b080d40 (crawl finished Nov 26, 10:45 UTC): 195 errors — 164 "broken internal links" + 1 5xx + 1 sitemap item all = one transient **503 on /services/neuromuscular-reeducation.html** (file present, unchanged; GitHub Pages blip); **29 structured-data errors**. Units used ≈ 2,700 (left 33,100). Weekly-rank / baseline / semrush-monthly project docs: not reachable from this session (no Projects tool) — used live connector data instead.

**PR:** #12 (autopilot/2026-11-26-run).

Changes (each pre-approved: structured data / internal links):
1. **Schema fix — reviewedBy/lastReviewed moved off `Article` onto a `WebPage` node** (20 guides). Semrush: "NOT_RECOGNIZED reviewedBy, lastReviewed" on ARTICLE (they are WebPage properties). Article now has `@id #article` + `mainEntityOfPage`; new WebPage node carries the same reviewer/date already shown on-page (no reviewer or date changed). Acceptance: 0 Article-level reviewedBy; next Site Audit drops those 20 markup errors. Follow-up: next Site Audit crawl (≈Dec 3–4).
2. **Schema fix — `MedicalClinic` stubs on team/index, team/zubair-fayyaz-dpt, team/justin-jwad-dc** got the address + phone already published on the home page. Semrush: LOCAL_BUSINESS "REQUIRED address". Acceptance: 3 errors cleared next crawl.
3. **Internal links to 10 under-linked guides** (Semrush "pages with only one internal link": TMJ, spinal stenosis, snapping hip, shoulder impingement, piriformis, pinched nerve neck, knee bursitis, groin strain, golfer's elbow, Achilles) — "Related reading" links added on conditions/neck-pain, sciatica, back-pain, headaches-migraines, foot-ankle-pain, elbow-wrist-hand-pain and services/sports-injury-rehabilitation, orthopedic-physical-therapy. No clinical text changed. Acceptance: each guide ≥2 inbound internal links; Follow-up: next Site Audit crawl (≈Dec 3–4).
4. **Test:** test/ci_static.py now fails on reviewedBy/lastReviewed on an Article node and on a LocalBusiness-type node without an address (verified it catches the pre-fix markup).

Skipped / held, and why:
- **WebApplication markup on the 6 tool pages** (Semrush SOFTWARE_APP "REQUIRED aggregateRating/review"): left as is — Proof has no genuine ratings and will not add self-serving review markup. The error only means no Software-App rich result; noted, not fixed.
- **FCE cannibalization** (Macomb page ranking for FCE / workers' comp): both pages frozen; internal-link changes toward the FCE page are allowed but deferred one week so the 4th weekly read (Dec 2) of the Nov 7 rank experiment stays clean. FCE reviewed-by byline (Zubair, 2026-11-25) stays held until the freeze lifts.
- Eastpointe/Roseville + 8 short condition pages (core-update deferral), long titles on 7 pages (cosmetic), HSTS (GitHub Pages host setting — not ours to change).
- No new pages; no clinical claims created or changed → nothing added to the clinical review queue.

Measure next run: Dec 2 position read (does FCE #7 hold; which URL ranks; first reads for the 10 new keywords incl. "physical therapy sterling heights"); next Site Audit — errors should fall from 195 to ≲6 (the tool-page SOFTWARE_APP items); after Dec 2 read completes the freeze window, consider pointing FCE-intent anchors on work-injury pages at /services/functional-capacity-evaluation.html.

### 2026-11-25 — manual run (Yousef: "ensure the site meets UI/UX + further enhance AI and SEO visibility")

Operator: Claude (interactive, not the scheduled autopilot). Data used: local render/audit of all 164 pages (Playwright + static scans); Semrush not pulled this run.

UI/UX + accessibility audit (no defects warranting change):
- Rendered home, clinic, condition, service, tool, guide, insurance, about, refer, faq at 390px + 1280px. No horizontal overflow anywhere; one descriptive H1/page; all images carry alt; hero eager / rest lazy; skip link + `main` landmark present; `:focus`/`:focus-visible` styles on every page.
- `.reveal` opacity-0 sections are added by JS only to below-fold blocks (progressive enhancement) and are forced visible under prefers-reduced-motion — content is fully visible without JS. Working as designed; left alone.
- Automated contrast scan flagged 23 items, but all are false positives from gradient/image/dark-section backgrounds the walker resolved to white (e.g. white-on-navy hero read as 1.0 white-on-white). The one dark-bg hit (`--mut` #4E5F82 caption) actually sits on white (~7:1). No real contrast defect; no color changes made.
- Internal linking: 0 orphan pages; the 3 Dataset guides each have 3–5 relevant inbound links.

Shipped:
- **PR #6** (merged 18dc376) — structured-data coverage: `Dataset` schema on the 3 data-asset guides (gov agency as data creator, Proof as publisher, temporal/spatial coverage, variableMeasured, real CSV as DataDownload → eligible for Google Dataset Search + AI answer engines); `WebApplication` schema on the 4 planning tools (+breadcrumb where missing); `MedicalWebPage`/`CollectionPage` + `BreadcrumbList` on first-visit-checklist, progress-report-example, tools/index, areas-served/index. 162 JSON-LD blocks valid.
- **PR #7** (merged 5bc0ebe) — repaired 3 truncated meta descriptions (knee-bursitis, pelvic-floor-exercises ended mid-sentence; og:/twitter: synced) + sports-performance; refreshed sitemap `lastmod` to 2026-11-25 for the 14 pages changed this session.

Checks: npm test (90) + ci_static (164 pages, 0 problems) passed on both PRs; verify green; deploy:success. Production verified live after CDN propagation.

Skipped / deferred: title-length trims (74 pages 63–70 chars — kept the local "in Sterling Heights, MI" qualifier; not worth the ranking risk); long-meta trims (minor, cosmetic truncation only); FCE + Macomb left frozen per policy; GBP `sameAs` not added (owner-gated, unverified profiles).

Measure next run: whether Dataset guides pick up Dataset-Search / AI-citation surfaces; tool pages' rich-result eligibility in Search Console once indexed.

### Clinical review workflow (set 2026-11-25, prior turn)
- docs/clinical-review-queue.md (PR #5) holds 42 condition/service pages awaiting a real dated reviewer sign-off (Justin broad; pelvic/balance/vestibular/post-surgical → Zubair). Apply dated "Reviewed by <name> — <date>" byline + reviewedBy schema ONLY when the queue records reviewer + date. Never stamp an unreviewed byline.
