#!/usr/bin/env python3
"""Static checks on the production build, run by the `verify` CI job (added Nov 24, 2026).

Fails (exit 1) on: an internal link to a page or asset that is neither built nor redirected, a page without a
<title> or <h1>, JSON-LD that does not parse, "bookable now" before opening, or staging text.
Usage: python3 test/ci_static.py .
"""
import json
import os
import re
import sys
from html import unescape
from urllib.parse import urlparse, unquote

root = sys.argv[1] if len(sys.argv) > 1 else "."
problems = []

redirects = set()
rp = os.path.join(root, "_redirects")
if os.path.exists(rp):
    for line in open(rp, encoding="utf-8"):
        parts = line.split()
        if parts and not parts[0].startswith("#"):
            redirects.add(parts[0].rstrip("/") or "/")


def exists(path):
    p = unquote(path.split("#")[0].split("?")[0])
    if p in ("", "/"):
        return True
    if (p.rstrip("/") or "/") in redirects:
        return True
    f = os.path.join(root, p.lstrip("/"))
    return any(os.path.isfile(c) for c in (f, f + ".html", os.path.join(f, "index.html")))


BUSINESS_TYPES = {"MedicalClinic", "LocalBusiness", "MedicalBusiness", "PhysicalTherapy"}


def schema_problems(rel, node):
    """Schema checks added Nov 26, 2026 after Semrush Site Audit markup errors:
    reviewedBy/lastReviewed are WebPage properties (not Article), and a LocalBusiness-type node needs an address."""
    if isinstance(node, list):
        for n in node:
            schema_problems(rel, n)
        return
    if not isinstance(node, dict):
        return
    types = node.get("@type")
    types = set(types) if isinstance(types, list) else {types}
    if "Article" in types and not (types & {"WebPage", "MedicalWebPage"}):
        for prop in ("reviewedBy", "lastReviewed"):
            if prop in node:
                problems.append(f"{rel}: {prop} on an Article node (belongs on the WebPage)")
    if types & BUSINESS_TYPES and "address" not in node:
        problems.append(f"{rel}: {sorted(types & BUSINESS_TYPES)[0]} node without address")
    for v in node.values():
        schema_problems(rel, v)


# Claims the autopilot policy never allows, plus wording that implies care is available before opening.
BANNED = re.compile(r"(?:typically|usually|often) \$0|nothing out of pocket|owe nothing|usually nothing|"
                    r"little (?:to|or) no (?:out-of-pocket|cost)|computeri[sz]ed|"
                    r"all major plans|all (?:auto )?(?:no-fault )?carriers|\bno visit cap\b|a menudo \$0|computarizad|"
                    r"need care today|necesita atención hoy|patients, seen this week|"
                    r"\bbook early\b|booked in the first weeks|we'll run your numbers", re.I)

pages = 0
titles = {}
for dirpath, dirs, files in os.walk(root):
    dirs[:] = [d for d in dirs if d not in ("node_modules", "test", ".git", ".github")]
    for name in files:
        if not name.endswith(".html"):
            continue
        pages += 1
        rel = os.path.relpath(os.path.join(dirpath, name), root)
        html = open(os.path.join(dirpath, name), encoding="utf-8", errors="replace").read()
        noindex = re.search(r'<meta name="robots" content="[^"]*noindex', html) is not None
        if not noindex:
            if not re.search(r"<title>[^<]+</title>", html):
                problems.append(f"{rel}: missing <title>")
            if "<h1" not in html:
                problems.append(f"{rel}: missing <h1>")
            t = re.search(r"<title>([^<]+)</title>", html)
            if t:
                titles.setdefault(t.group(1).strip(), []).append(rel)
                # Semrush flags titles over 70 characters (added Dec 23, 2026).
                if len(unescape(t.group(1).strip())) > 70:
                    problems.append(f"{rel}: title over 70 characters")
        # Headings go down one level at a time inside <main> (WCAG 1.3.1; 15 pages jumped from h1 to h3 until Jan 1, 2027).
        if not noindex and "<main" in html:
            levels = [int(n) for n in re.findall(r"<h([1-6])[ >]", html[html.index("<main"):].split("</main>")[0])]
            if any(b - x > 1 for x, b in zip(levels, levels[1:])):
                problems.append(f"{rel}: skipped heading level in main {levels}")
        # Fonts are served from /assets/fonts: a stylesheet on another host blocks first paint (Core Web Vitals, Dec 23, 2026).
        if "fonts.googleapis.com" in html:
            problems.append(f"{rel}: Google Fonts stylesheet (use /assets/fonts)")
        # Google requires a rating or review on app markup, which Proof does not have: tools are marked up as a WebPage.
        if '"WebApplication"' in html or '"SoftwareApplication"' in html:
            problems.append(f"{rel}: app markup without a rating or review")
        # Every English page with the pre-launch bar links the Spanish home (Site Audit, Dec 17, 2026: /es/ had one internal link).
        # Eastpointe/Roseville are frozen until the core-update decision (docs/autopilot-policy.md), so they are exempt for now.
        frozen = rel.replace(os.sep, "/") in ("areas-served/eastpointe-mi/index.html", "areas-served/roseville-mi/index.html")
        if 'class="prelaunch"' in html and not frozen and not rel.startswith("es" + os.sep) and 'hreflang="es"' not in html.split('class="prelaunch"', 1)[1][:600]:
            problems.append(f"{rel}: pre-launch bar missing the Español link")
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                json.loads(block)
            except ValueError as e:
                problems.append(f"{rel}: invalid JSON-LD ({e})")
                continue
            schema_problems(rel, json.loads(block))
            # Added Dec 24, 2026: until final hours are confirmed at opening, the pages show "planned hours";
            # markup must not state them as current hours (no openingHoursSpecification without validFrom).
            if '"openingHoursSpecification"' in block and '"validFrom"' not in block and not frozen:
                problems.append(f"{rel}: openingHoursSpecification states planned hours as current (Proof opens Feb 2027)")
        if re.search(r"bookable now", html, re.I):
            problems.append(f"{rel}: claims bookable now (Proof opens Feb 2027)")
        # Claims the autopilot policy never allows (cost promises, "computerized testing", carrier sweeps).
        banned = BANNED.search(html)
        if banned:
            problems.append(f"{rel}: banned claim '{banned.group(0)}'")
        if re.search(r"DEMO-|Staging build", html):
            problems.append(f"{rel}: staging text")
        for href in re.findall(r'(?:href|src)="([^"]+)"', html):
            u = urlparse(href)
            if u.scheme or href.startswith(("//", "#", "mailto:", "tel:", "data:", "javascript:")):
                continue
            if not href.startswith("/"):
                href = "/" + os.path.normpath(os.path.join(os.path.dirname(rel), href)).lstrip("./")
            if not exists(href):
                problems.append(f"{rel}: broken internal link {href}")

for t, rels in titles.items():
    if len(rels) > 1:
        problems.append(f"duplicate <title> '{t}' on {', '.join(sorted(rels))}")

# llms.txt states the same facts to answer engines, so the never-allowed claims apply to it too (added Dec 10, 2026).
lp = os.path.join(root, "llms.txt")
if os.path.exists(lp):
    for m in BANNED.finditer(open(lp, encoding="utf-8").read()):
        problems.append(f"llms.txt: banned claim '{m.group(0)}'")
    for h in ("Who we are", "What we do", "Where we work", "Why choose us"):
        if f"\n## {h}\n" not in open(lp, encoding="utf-8").read():
            problems.append(f"llms.txt: missing section '{h}'")
    # Every link in llms.txt must reach a real file (added Dec 27, 2026).
    for u in re.findall(r"\]\(https://www\.proofphysicaltherapy\.com(/[^)#]*)", open(lp, encoding="utf-8").read()):
        f = os.path.join(root, u.lstrip("/"))
        if not os.path.exists(os.path.join(f, "index.html") if u.endswith("/") else f):
            problems.append(f"llms.txt: broken link {u}")

print(f"pages checked: {pages}; problems: {len(problems)}")
for p in sorted(set(problems))[:200]:
    print("  " + p)
sys.exit(1 if problems or pages == 0 else 0)
