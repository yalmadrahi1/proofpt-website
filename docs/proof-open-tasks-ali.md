# Proof — open tasks, assigned to Ali

Created 2026-11-28 (assigned by Yousef). Clinic opens **February 2027**. The website itself is built and in strong
shape; what's left is mostly **off-site** work (the real lever for getting found) plus relaying a few clinical
sign-offs back so the site can be updated. Full detail for the SEO items is in `docs/ai-visibility-playbook.md`;
the canonical business info is repeated below so you don't have to hunt.

**Canonical NAP — use this EXACT text on every listing (consistency is what makes Google/AI recognize the business):**
```
Proof Physical Therapy
44056 Mound Rd, Suite 103, Sterling Heights, MI 48314
(586) 800-8488 · hello@proofphysicaltherapy.com
https://www.proofphysicaltherapy.com
Mon–Fri 7:00 AM–7:00 PM; Sat 8:00 AM–1:00 PM (planned; opening Feb 2027)
Category: Physical therapy clinic
```

## A. Off-site visibility — the biggest levers (do these first)
| # | Task | Why it matters | Target | Needs / notes |
|---|---|---|---|---|
| A1 | **Google Business Profile — CREATED 2026-12-05 by Claude** under **yousef@proofphysicaltherapy.com** (Proof Workspace acct, not SMC). Full NAP, hours, 648-char description, and **Feb 2027 opening date** all set. **Remaining step: verification.** | Single biggest signal for Google + AI search; a verified future-dated profile can show ~90 days before opening | **Verify ~Jan–Feb 2027** | NOT publicly visible until verified. Google offers **video verification only**; record it **closer to open** once the suite has signage/buildout (a video of an un-built space fails, and failed attempts complicate re-verifying). Then send the live profile URL → Claude wires it into `sameAs` (A8). Add Ali as Manager via People & access once his Google email is known. Do NOT solicit incentivized reviews. |
| A2 | **Bing Webmaster Tools** (import from Search Console) + submit sitemap; create **Bing Places** listing | ChatGPT/Copilot lean on Bing's index | **Dec 10** | bing.com/webmasters · sitemap: proofphysicaltherapy.com/sitemap.xml |
| A3 | **Tier-1 citations** with the exact NAP: Apple Business Connect, Healthgrades, WebMD/Vitals, Yelp | Consistent listings build the entity AI engines cite | **Dec 15** | Identical NAP every time; link the www homepage |
| A4 | **Tier-2/3 citations**: APTA / MI Physical Therapy Assn, MI chiro directory (Justin), Sterling Heights chamber, Nextdoor, FB/IG/LinkedIn business pages | Breadth of consistent mentions | **Jan 15** | Semrush Local can automate if the paid slot is added |
| A5 | **Clinician headshots** (Zubair + Justin), professional; facility photos once built out | Real faces lift conversion + E-E-A-T; site currently uses illustrations | Headshots **Dec 20** | Short photoshoot |
| A6 | **Confirm GA4 is counting conversions** (form-submit + call-click) and call tracking is live | Event wiring is already in the site code; someone must mark them as conversions in GA4, or we're blind on what works | **Dec 10** | GA4 property access |
| A7 | **Set up a pre-opening lead nurture** (LeadConnector email/text) for people who request an appointment now | A Nov/Dec request won't be seen until Feb — without nurture those leads go cold | **Dec 15** | LeadConnector |
| A8 | **Collect the live profile URLs** (GBP, Facebook, Instagram, LinkedIn, Healthgrades, Yelp) and send them to Yousef → Claude | Claude wires them into the site's `sameAs` schema so AI engines resolve Proof's verified identities | After A1–A4 | One-line hand-back |
| A11 | **Fix the proofmi.com redirect: 302 → 301** | A permanent (301) redirect consolidates link equity/signals onto the main domain; the current 302 (temporary) does not. Do before promoting proofmi.com. | **Dec 15** | In **GoDaddy** (Yousef's Gmail account) → proofmi.com → **Forwarding**: set type **Permanent (301)**, **Forward only** (no masking), destination `https://www.proofphysicaltherapy.com`. proofmi.com stays a vanity/redirect only — primary domain remains proofphysicaltherapy.com. |

## B. Clinical content — relay sign-offs back
| # | Task | Target | Status |
|---|---|---|---|
| B1 | Zubair / Justin review the 6 DRAFT handouts (warning-signs, shoulder, hip, after-surgery cards; shoulder, hip pamphlets) | Dec 5 | **✅ DONE 2026-12-05** — both approved; bylines stamped and all 16 handouts live as downloads (PR #24). |

## A (continued). Analytics / decision data — now blocking a ranking decision
| # | Task | Why it matters | Target | Needs / notes |
|---|---|---|---|---|
| A9 | **Pull Google Search Console** (28-day, Sterling Heights) for the near-duplicate pages (Eastpointe/Roseville) and the 8 short condition pages | The Dec-1 post-core-update decision rule (`docs/core-update-compliance-2026-11.md` §4) needs GSC impressions/clicks; without it those pages stay frozen and the keep-vs-noindex call can't be made | **Dec 12** | GSC access. Send the per-page clicks/impressions/avg-position to Yousef → Claude, who applies the decision rule. |
| A10 | **Activate the Semrush Local paid slot** (so A3/A4 citations can be pushed/monitored automatically instead of by hand) — **APPROVED by Yousef 2026-12-05** | Automates and audits NAP consistency across directories | Dec 12 | Add a second Local Advanced slot in Semrush billing (one is already used by another brand). This is the one manual billing step; once the slot is live, Claude configures the Proof Local campaign (NAP push + directory audit). |

## C. Watch (not Ali — handled by the autopilot)
- The **Dec 1** post-core-update ranking re-check runs automatically; no action needed.

## How results come back to the site
Anything that changes the website (sameAs URLs in A8, clinical sign-offs in B1) goes: **Ali → Yousef → Claude**, and
Claude ships it through the PR gate. Off-site items (A1–A7) are Ali's to complete directly with the owner's accounts.
