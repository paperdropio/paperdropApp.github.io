#!/usr/bin/env python3
"""Generate the service, location and 404 pages.

GitHub Pages has no include mechanism, so the nav, footer and head are
duplicated into every page. Edit the content or chrome here, run
`python3 scripts/build_pages.py`, and commit the regenerated HTML.
The home page (index.html) is hand-written and not touched by this script.
"""
import json, html, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://paperdrop.io"
CONTACT = "https://beredo.io/start/EKQK-JEYX"
ORG_ID = SITE + "/#organization"

def esc(s): return html.escape(s, quote=True)

def head(title, desc, path, ld, og_title=None):
    url = SITE + path
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}" />
<meta name="author" content="Paperdrop" />
<meta name="robots" content="index, follow, max-image-preview:large" />
<link rel="canonical" href="{url}" />
<link rel="icon" type="image/png" href="/assets/mark.png" />
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Paperdrop" />
<meta property="og:url" content="{url}" />
<meta property="og:title" content="{esc(og_title or title)}" />
<meta property="og:description" content="{esc(desc)}" />
<meta property="og:image" content="{SITE}/assets/og.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:locale" content="en_CA" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{esc(og_title or title)}" />
<meta name="twitter:description" content="{esc(desc)}" />
<meta name="twitter:image" content="{SITE}/assets/og.png" />
<meta name="theme-color" content="#f2f2f3" />
<script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;700&family=Barlow+Condensed:wght@400;600&display=swap">
<link rel="stylesheet" href="/assets/industry.css">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
'''

NAV = f'''
<nav id="top" class="nav" style="position:sticky;top:0;z-index:20;background:var(--color-bg);border-bottom:1px solid var(--color-divider);padding-inline:max(24px, calc((100% - 1160px) / 2 + 24px))">
  <a class="nav-brand" href="/" aria-label="Paperdrop — home" style="display:flex;align-items:center;gap:10px;letter-spacing:0.05em;text-transform:uppercase;font-size:26px">
    <img src="/assets/mark-68.png" alt="" width="34" height="34" style="display:block;object-fit:contain" />
    <span><span style="color:var(--color-accent)">Paper</span><span style="color:var(--color-accent-2-700)">drop</span></span>
  </a>
  <a href="/#services">Services</a>
  <a href="/#ai">AI capability</a>
  <a href="/#method">Method</a>
  <a href="/#about">About</a>
  <a class="nav-product" href="/#beredo"><img src="/assets/logos/beredo.svg" alt="" width="18" height="18" />Beredo</a>
  <a class="nav-product" href="/pqscan/"><img src="/assets/logos/pqscan.svg" alt="" width="18" height="18" style="border-radius:4px" />pqscan</a>
  <a href="/#careers">Careers</a>
  <a class="btn btn-primary" href="{CONTACT}" target="_blank" rel="noopener" style="color:var(--color-bg)">Contact us</a>
</nav>

<div class="wrap">
'''

FOOTER_LINKS = [
    ("/digital-transformation/", "Digital transformation"),
    ("/process-automation/", "Process automation"),
    ("/consulting-training/", "Consulting &amp; training"),
    ("/post-quantum-security/", "Post-quantum security"),
    ("/pqscan/", "pqscan"),
    ("/pune/", "Pune"),
    ("/blog/", "Blog"),
    ("/#faq", "FAQ"),
    ("/#beredo", "Beredo"),
    ("/#careers", "Careers"),
]

def footer():
    links = "\n    ".join(f'<a href="{h}">{t}</a>' for h, t in FOOTER_LINKS)
    return f'''
  <div class="footer-links">
    {links}
  </div>
  <footer class="footer">
    <span>© 2026 Paperdrop. Pune.</span>
    <span><a href="mailto:hello@paperdrop.io">hello@paperdrop.io</a></span>
  </footer>

</div>

</body>
</html>
'''

CONTACT_H = "Describe the process"
CONTACT_P = ("Tell us about the workflow that costs you the most time, through the contact form. "
             "We will reply with what we would look at first, and whether a review is worth your money.")

def contact_block(no, h=CONTACT_H, p=CONTACT_P):
    return f'''
  <section id="contact" class="section">
    <span class="kicker">{no} · Contact</span>
    <hr class="rule" />
    <div class="two-col" style="padding-top:20px;border-top:2px solid var(--color-accent-2)">
      <div>
        <h2 class="h-section"><a href="{CONTACT}" target="_blank" rel="noopener" style="color:inherit">{h}</a></h2>
        <p class="body">{p}</p>
        <a class="btn btn-primary" href="{CONTACT}" target="_blank" rel="noopener" style="margin-top:24px;color:var(--color-bg)">Contact us</a>
      </div>
      <div style="display:grid;gap:0">
        <div class="spec-row"><span>Contact</span><a href="{CONTACT}" target="_blank" rel="noopener">Contact form on Beredo</a></div>
        <div class="spec-row"><span>Pune</span><a href="tel:+917276197537">+91 7276 197 537</a></div>
        <div class="spec-row"><span>Email</span><a href="mailto:hello@paperdrop.io">hello@paperdrop.io</a></div>
      </div>
    </div>
  </section>
'''

def steps_html(steps):
    out = []
    for i, (t, p) in enumerate(steps, 1):
        cls = "tile tile-lead" if i == 1 else "tile"
        out.append(f'''      <div class="{cls}">
        <span class="step-no">{i:02d}</span>
        <h3 class="h-step">{t}</h3>
        <p class="muted">{p}</p>
      </div>''')
    return "\n".join(out)

def rows_html(rows):
    return "\n".join(f'        <div class="spec-row"><span>{k}</span><span>{v}</span></div>' for k, v in rows)

def paras(ps, cls="body"):
    return "\n".join(f'        <p class="{cls}">{p}</p>' for p in ps)

# --------------------------------------------------------------------------
# Service pages
# --------------------------------------------------------------------------

SERVICES = {
  "digital-transformation": dict(
    name="Digital transformation",
    title="Digital transformation for paper-based businesses | Paperdrop",
    desc="Paperdrop replaces paper forms, shared inboxes and spreadsheets with systems of record. Process and document audit, systems selection and integration, migration off paper and PDFs. Based in Pune, India.",
    h1=("Off paper.", "Onto a system of record."),
    lede="Digital transformation is not a new app on top of the old process. It is deciding what each document is for, keeping the ones that matter, and giving them one home that the whole business can trust.",
    problem_h="The problem we are usually called about",
    problem=[
      "A form gets filled in by hand, scanned, emailed to a shared inbox and typed into a spreadsheet by somebody whose real job is something else. The spreadsheet is copied. Two versions drift. Nobody is sure which one the auditor saw.",
      "The cost rarely shows on the ledger as a line item. It shows as late month-ends, a hire that only exists to re-key, a compliance finding, and a manager who cannot answer a simple question about volume without asking three people.",
      "We work with owner-led firms, operations teams and internal IT who know this is happening and want it fixed without a multi-year programme or a platform they will never fully use.",
    ],
    steps=[
      ("Inventory", "We list every document, form, spreadsheet and inbox in the process and record who creates it, who reads it, and what decision it feeds. Most firms are surprised by how many exist."),
      ("Decide", "For each one: keep, merge, or retire. What each document is actually for, agreed in writing with the people who use it. The ones nobody reads are retired here, not migrated."),
      ("Select and integrate", "Where a system of record is needed we help you choose it, favouring software you already license. We integrate rather than replace wherever the existing tool is sound."),
      ("Migrate", "Historic paper and PDFs are brought across with a documented mapping, so a record from before the change is as findable as one from after. The old route is closed only when the new one has run cleanly."),
    ],
    receive=[
      ("Audit", "A document and process inventory, with the decision recorded for each item"),
      ("Selection", "A written recommendation and the reasoning behind it, usable with any vendor"),
      ("Integration", "Working connections between the systems you keep, with source and configuration"),
      ("Migration", "Historic records moved, mapped and verified against the originals"),
      ("Runbook", "How the new process runs day to day, and what to do when it does not"),
    ],
    related_h="Where this leads",
    related="Once documents have one home, the repetitive work between them becomes visible and can be handed to software. That is <a href=\"/process-automation/\">process automation</a>, and most transformation engagements are followed by one.",
  ),
  "process-automation": dict(
    name="Process automation",
    title="Process automation with an audit trail | Paperdrop",
    desc="Paperdrop automates the repetitive middle of a workflow: intake, routing, approval chasing and re-keying. Exceptions go to a named person, every step is logged. Based in Pune, India.",
    h1=("The repetitive middle,", "handed to software."),
    lede="Between the moment a request arrives and the moment somebody acts on it sits a chain of intake, routing, chasing and re-keying that no one chose as a career. We automate that chain and leave a log on every step a machine takes.",
    problem_h="What the middle of a workflow costs",
    problem=[
      "An application comes in by email. Someone checks it is complete, files it, creates a record, notifies the approver, chases the approver, records the decision and tells the applicant. Seven steps, one of which needed a human judgement.",
      "When volume rises the chain stretches. Requests sit in inboxes, approvals are chased twice, and the one exception that mattered is handled the same way as the routine ninety-nine, which is to say late.",
      "The fix is not to remove people from the decision. It is to remove them from the plumbing around it, and to make sure the plumbing tells them the moment something does not fit.",
    ],
    steps=[
      ("Map the flow as it runs", "Not the flow on the org chart. We sit with the operators and document each hand-off, wait and workaround, and mark which steps involve a real judgement."),
      ("Route and chase", "Intake, validation, routing to the right approver and reminders are handled by software. The approver sees a queue, not an inbox, and the requester sees a status, not silence."),
      ("Extract and re-key", "Documents are read and the fields your system needs are filled in. Where a language model does the reading it runs behind a confidence threshold, and anything below it queues for a person."),
      ("Escalate exceptions", "Whatever the automation does not recognise goes to a named person with the context attached. Nothing is silently dropped, and every outcome, human or machine, is logged and reversible."),
    ],
    receive=[
      ("Workflow", "Routing, approvals and reminders running in the software you already open each morning"),
      ("Intake", "Document intake and extraction, with the confidence threshold and review queue set by you"),
      ("Exceptions", "Escalation rules, alerts and the log that shows who decided what and when"),
      ("Review mode", "Every automation ships watching first, so you see what it would have done before it does it"),
      ("Source and runbook", "The code, the configuration and the operating manual, handed to your team"),
    ],
    related_h="Where the AI sits",
    related="Language models appear in exactly one place in this work: reading documents, classifying requests and drafting routine replies, each behind a lever a human can pull. Read how we bound a model step on the <a href=\"/#ai\">AI capability</a> section, or see it running in <a href=\"/#beredo\">Beredo</a>.",
  ),
  "consulting-training": dict(
    name="Consulting & training",
    title="Automation consulting, due diligence and operator training | Paperdrop",
    desc="Paperdrop advises on systems and automation, reviews what has already been built, and trains operators and administrators so the system keeps running after we leave. Runbooks, handover and source included.",
    h1=("Advice you can act on.", "Training that sticks."),
    lede="Consulting and training exist so the system keeps running after we leave. We review what you have, tell you plainly what we would do, and teach the people who will operate it.",
    problem_h="When advice is the right first step",
    problem=[
      "A vendor has proposed a platform and you want a second opinion before signing. A previous automation project stalled and nobody is sure whether to rescue it or start again. An internal team built something useful that only its author understands.",
      "In each case the wrong move is to start building. The right one is a short, honest technical review with a written recommendation you can take to anyone, including another firm.",
      "Training is the other half. Automation that only the consultants can operate is a dependency, not a capability. We would rather hand over a runbook and a trained administrator than a support contract.",
    ],
    steps=[
      ("Technical due diligence", "We read the code, the architecture and the vendor proposal, and write down what is sound, what is fragile, and what it would cost to change. Plain language, no slides."),
      ("Recommendation", "A written recommendation with the assumptions it rests on and what we would not do. You own it, and you can act on it with or without us."),
      ("Operator and admin training", "Hands-on sessions for the people who run the process daily and the people who administer the system, on your own data and your own screens."),
      ("Handover", "Source code, configuration, runbooks and a recorded walkthrough. Ongoing support is a separate agreement if you want one, never a dependency we design in."),
    ],
    receive=[
      ("Review", "A technical due diligence report on the system, proposal or codebase in question"),
      ("Recommendation", "What we would do, what it rests on, and what we would leave alone"),
      ("Training", "Operator and administrator sessions, with the materials left with you"),
      ("Runbook", "Day-to-day operation, exception handling and recovery, written for your team"),
      ("Source", "Everything we build or touch is handed over with its history"),
    ],
    related_h="How we use this ourselves",
    related="The same discipline shapes our own practice. A very small team carries each engagement from review to handover, with language models doing the drafting, scaffolding and documentation that used to need a separate role each. Read more <a href=\"/#about\">about how we work</a>.",
  ),
  "post-quantum-security": dict(
    name="Post-quantum security",
    title="Post-quantum readiness scanning for infrastructure, cloud and code | Paperdrop",
    desc="Paperdrop scans your domains, networks, AWS, Azure and Google Cloud accounts and source code for encryption a quantum computer could break, and hands over a prioritised plan to fix it. Read-only. Based in Pune, India.",
    h1=("Find the encryption", "a quantum computer will break."),
    lede="We scan your web and mail servers, internal networks, cloud accounts and code for classical key exchange, RSA and outdated TLS, then tell you in plain language what to change first. The scan is read-only, and the report is yours.",
    problem_h="Harvest now, decrypt later",
    problem=[
      "Almost every encrypted connection today agrees its keys with RSA or elliptic curves. A large quantum computer would break both. Traffic recorded now can be decrypted then, so contracts, health records, financial data and anything else that must stay private for years is already exposed.",
      "The replacement is standardised. ML-KEM key exchange (NIST FIPS 203) is on by default in current browsers, OpenSSL and OpenSSH, and regulators are setting migration deadlines. But a connection is only protected when both ends support it, and most organisations do not know where their RSA and classical key exchange are.",
      "Your public website may already be covered by its CDN: <a href=\"/blog/post-quantum-tls-102-sites/\">in our study of 102 major sites</a>, 68% were. The mail servers, VPNs, APIs, internal services, cloud key stores and the code behind them usually are not, and that is where long-lived data travels.",
    ],
    steps=[
      ("Agree the scope", "Which domains, address ranges, cloud accounts and repositories, agreed and authorised in writing. Cloud access is a read-only role you create and can revoke at any time."),
      ("Scan", "We run pqscan, our open-source scanner, against everything in scope: every TLS and SSH service, certificate chain, cloud key, certificate and load-balancer policy, and every place in code that uses RSA or classical cryptography."),
      ("Prioritise", "Findings are ranked by real exposure. Recorded traffic without post-quantum key exchange comes first; RSA certificates that cannot be replaced yet go into a planned migration to ML-DSA."),
      ("Fix and verify", "We help your team enable X25519MLKEM768, upgrade what cannot do TLS 1.3, retire TLS 1.0 and 1.1, and replace weak keys. Then we scan again to prove it."),
    ],
    receive=[
      ("Summary", "A one-page risk summary management can read in two minutes"),
      ("Full report", "A PDF report covering every server, account and repository, plus machine-readable results"),
      ("Inventory", "Where RSA and classical key exchange are used: TLS, SSH, certificates, cloud keys and code"),
      ("Plan", "Prioritised actions, each with the exact setting, library or certificate to change"),
      ("Re-scan", "A follow-up scan after the fixes, so you can show auditors and customers the result"),
    ],
    related_h="Try it on your own domain first",
    related="The scanner is free and open source. <a href=\"/pqscan/\">Download pqscan</a> and run it against your own domain in a minute. When you want the whole estate covered, including networks, cloud accounts and code, with a plan your team can act on, that is the review we run.",
    contact_h="Scan your infrastructure",
    contact_p="Tell us what you run: domains, office or data-centre networks, AWS, Azure or Google Cloud, and code. We will reply with a fixed-price scope for a read-only scan and plan.",
  ),
}

def service_page(slug, s):
    path = f"/{slug}/"
    ld = {
      "@context": "https://schema.org",
      "@type": "Service",
      "@id": SITE + path + "#service",
      "name": s["name"].replace("&", "and"),
      "serviceType": s["name"].replace("&", "and"),
      "description": s["desc"],
      "url": SITE + path,
      "provider": {"@id": ORG_ID, "@type": "ProfessionalService", "name": "Paperdrop", "url": SITE + "/"},
      "areaServed": ["CA", "US", "IN"],
      "audience": {"@type": "BusinessAudience", "name": "Small and midsize businesses"},
    }
    others = [(f"/{k}/", v["name"]) for k, v in SERVICES.items() if k != slug]
    other_links = " · ".join(f'<a href="{h}">{esc(n)}</a>' for h, n in others)
    h1a, h1b = s["h1"]
    body = f'''
  <section class="hero">
    <p class="crumbs"><a href="/">Paperdrop</a> / <a href="/#services">Services</a> / {esc(s["name"])}</p>
    <h1 class="h-display">{h1a}<br>{h1b}</h1>
    <p class="lede">{s["lede"]}</p>
    <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:32px">
      <a class="btn btn-primary" href="{CONTACT}" target="_blank" rel="noopener" style="color:var(--color-bg)">Contact us</a>
      <a class="btn btn-secondary" href="/#method">How we work</a>
    </div>
  </section>

  <section class="section">
    <span class="kicker">01 · The problem</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">{s["problem_h"]}</h2>
      <div>
{paras(s["problem"])}
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">02 · What we do</span>
    <hr class="rule" />
    <div class="grid-cards">
{steps_html(s["steps"])}
    </div>
  </section>

  <section class="section">
    <span class="kicker">03 · What you receive</span>
    <hr class="rule" />
    <div class="two-col">
      <div>
        <h2 class="h-section">Handed over, not held</h2>
        <p class="body">Every engagement starts with a short review and a written, fixed-price scope. What you receive at the end is listed here, and it is yours to run without us.</p>
      </div>
      <div style="display:grid;gap:0">
{rows_html(s["receive"])}
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">04 · Related</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">{s["related_h"]}</h2>
      <div>
        <p class="body">{s["related"]}</p>
        <p class="muted">Other services: {other_links}. Based in <a href="/pune/">Pune</a>, India.</p>
      </div>
    </div>
  </section>
{contact_block("05", s.get("contact_h", CONTACT_H), s.get("contact_p", CONTACT_P))}'''
    return head(s["title"], s["desc"], path, ld, og_title=f'{s["name"]} | Paperdrop') + NAV + body + footer()

# --------------------------------------------------------------------------
# Location pages
# --------------------------------------------------------------------------

LOCATIONS = {
  "pune": dict(
    city="Pune", region="MH", region_name="Maharashtra", country="IN", country_name="India",
    tel_display="+91 7276 197 537", tel="+91-7276197537", tel_href="tel:+917276197537",
    tz="India Standard Time", tz_iana="Asia/Kolkata",
    title="Process automation and AI consultancy in Pune | Paperdrop",
    desc="Paperdrop's Pune office delivers digital transformation, process automation and auditable AI for small and midsize businesses in India and for our international clients, with working hours that overlap Europe and North America.",
    h1=("Pune.", "Built here, run anywhere."),
    lede="Pune is where much of our building happens, and where we work with Indian businesses directly. The same small team, the same review-then-build method, and hours that overlap with both India and North America.",
    who_h="Who we work with here",
    who=[
      "Small and midsize businesses in Pune and across Maharashtra whose approvals, intake and record-keeping still move as paper, scans and WhatsApp forwards: manufacturers and their purchasing desks, professional practices, educational institutions and growing service firms.",
      "For our clients outside India the Pune team is the reason work progresses overnight. A review held in the afternoon in your time zone is being built against in Pune by the next morning, with a shared log so nothing is lost in the hand-off.",
      "Where documents must stay in India, or on your own premises, we run open models locally and integrate with the Indian regions of the cloud platforms you already use.",
    ],
    rows=[
      ("Phone", '<a href="tel:+917276197537">+91 7276 197 537</a>'),
      ("Email", '<a href="mailto:hello@paperdrop.io">hello@paperdrop.io</a>'),
      ("Hours", "Monday to Friday, India Standard Time, with overlap into the North American morning."),
      ("Meetings", "In person in Pune, or by video"),
      ("Serving", "Pune, Maharashtra, clients across India, and delivery for North American engagements"),
    ],
  ),
}

def location_page(slug, L):
    path = f"/{slug}/"
    ld = {
      "@context": "https://schema.org",
      "@type": "ProfessionalService",
      "@id": SITE + path + "#office",
      "name": f'Paperdrop {L["city"]}',
      "url": SITE + path,
      "image": SITE + "/assets/og.png",
      "logo": SITE + "/assets/mark.png",
      "telephone": L["tel"],
      "email": "hello@paperdrop.io",
      "description": L["desc"],
      "parentOrganization": {"@id": ORG_ID, "@type": "ProfessionalService", "name": "Paperdrop", "url": SITE + "/"},
      "address": {"@type": "PostalAddress", "addressLocality": L["city"], "addressRegion": L["region"], "addressCountry": L["country"]},
      "areaServed": {"@type": "AdministrativeArea", "name": f'{L["city"]}, {L["region_name"]}'},
      "knowsAbout": ["Digital transformation", "Business process automation", "Document automation", "AI integration"],
    }
    other = L.get("other")
    other_slug, other_name = other if other else (None, None)
    elsewhere = f'Also from our <a href="/{other_slug}/">{other_name}</a> office. ' if other else ''
    h1a, h1b = L["h1"]
    body = f'''
  <section class="hero">
    <p class="crumbs"><a href="/">Paperdrop</a> / Offices / {L["city"]}</p>
    <h1 class="h-display">{h1a}<br>{h1b}</h1>
    <p class="lede">{L["lede"]}</p>
    <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:32px">
      <a class="btn btn-primary" href="{CONTACT}" target="_blank" rel="noopener" style="color:var(--color-bg)">Contact us</a>
      <a class="btn btn-secondary" href="{L["tel_href"]}">Call {L["tel_display"]}</a>
    </div>
  </section>

  <section class="section">
    <span class="kicker">01 · The office</span>
    <hr class="rule" />
    <div class="two-col">
      <div>
        <h2 class="h-section">Working with us from {L["city"]}</h2>
        <p class="body">The people you meet in the review are the people who build the thing, and the same log follows the work from first meeting to handover.</p>
      </div>
      <div style="display:grid;gap:0">
{rows_html(L["rows"])}
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">02 · Clients</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">{L["who_h"]}</h2>
      <div>
{paras(L["who"])}
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">03 · Services</span>
    <hr class="rule" />
    <div class="grid-cards">
      <div class="tile tile-lead">
        <h3 class="h-card"><a class="card-link" href="/digital-transformation/">Digital transformation</a></h3>
        <p class="muted">Paper forms, shared inboxes and spreadsheets replaced with systems of record.</p>
      </div>
      <div class="tile">
        <h3 class="h-card"><a class="card-link" href="/process-automation/">Process automation</a></h3>
        <p class="muted">Intake, routing, approval chasing and re-keying handed to software, exceptions to a named person.</p>
      </div>
      <div class="tile">
        <h3 class="h-card"><a class="card-link" href="/consulting-training/">Consulting &amp; training</a></h3>
        <p class="muted">Technical due diligence, operator training, runbooks and handover.</p>
      </div>
    </div>
    <p class="muted" style="margin-top:32px">{elsewhere}Read <a href="/#method">how we work</a> and the <a href="/#faq">frequently asked questions</a>.</p>
  </section>
{contact_block("04")}'''
    return head(L["title"], L["desc"], path, ld, og_title=f'Paperdrop {L["city"]}') + NAV + body + footer()

# --------------------------------------------------------------------------
# 404
# --------------------------------------------------------------------------

def not_found_page():
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Page not found", "url": SITE + "/404.html", "isPartOf": {"@id": SITE + "/#website"}}
    body = f'''
  <section class="hero">
    <p class="crumbs"><a href="/">Paperdrop</a> / 404</p>
    <h1 class="h-display">That page<br>has moved on.</h1>
    <p class="lede">The address you followed does not exist on this site any more. The pages below are the ones people usually want.</p>
    <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:32px">
      <a class="btn btn-primary" href="/" style="color:var(--color-bg)">Home</a>
      <a class="btn btn-secondary" href="/#services">Services</a>
      <a class="btn btn-secondary" href="/#contact">Contact</a>
    </div>
  </section>

  <section class="section">
    <span class="kicker">Pages</span>
    <hr class="rule" />
    <div class="grid-cards">
      <div class="tile tile-lead"><h3 class="h-card"><a class="card-link" href="/digital-transformation/">Digital transformation</a></h3></div>
      <div class="tile"><h3 class="h-card"><a class="card-link" href="/process-automation/">Process automation</a></h3></div>
      <div class="tile"><h3 class="h-card"><a class="card-link" href="/consulting-training/">Consulting &amp; training</a></h3></div>
      <div class="tile"><h3 class="h-card"><a class="card-link" href="/pune/">Pune</a></h3></div>
      <div class="tile"><h3 class="h-card"><a class="card-link" href="/#beredo">Beredo</a></h3></div>
    </div>
  </section>
'''
    page = head("Page not found | Paperdrop", "This page does not exist on paperdrop.io. Find our services, offices and contact details.", "/404.html", ld) + NAV + body + footer()
    return page.replace('<meta name="robots" content="index, follow, max-image-preview:large" />', '<meta name="robots" content="noindex, follow" />')

# --------------------------------------------------------------------------
# Blog
# --------------------------------------------------------------------------

PQ_SLUG = "post-quantum-tls-102-sites"
PQ_PATH = f"/blog/{PQ_SLUG}/"
PQ_TITLE = "How ready is the web for post-quantum encryption? We tested 102 major sites"
PQ_DESC = ("We tested the HTTPS front door of 102 widely used sites for post-quantum key exchange. "
           "68% already use it. Banks and government sites lag, and 14 sites do not support TLS 1.3 at all.")
PQ_DATE = "2026-12-04"
PQSCAN = "https://github.com/paperdropio/pqscan"

VERDICT_LABEL = {"ready": "Post-quantum", "upgradeable": "TLS 1.3, classical only", "legacy": "No TLS 1.3"}
VERDICT_COLOR = {"ready": "var(--color-accent-700)", "upgradeable": "var(--color-accent-2-400)", "legacy": "var(--color-neutral-500)"}
VERDICT_ORDER = ["ready", "upgradeable", "legacy"]

def pq_data():
    return json.loads((ROOT / "blog" / PQ_SLUG / "data.json").read_text(encoding="utf-8"))

def pq_chart(sites):
    """Stacked bars per category: post-quantum, TLS 1.3 only, no TLS 1.3."""
    cats = {}
    for r in sites:
        cats.setdefault(r["category"], {v: 0 for v in VERDICT_ORDER})[r["verdict"]] += 1
    order = sorted(cats, key=lambda c: -cats[c]["ready"] / sum(cats[c].values()))
    total_row = {v: sum(c[v] for c in cats.values()) for v in VERDICT_ORDER}
    rows = [(f"All {len(sites)} sites", total_row)] + [(c, cats[c]) for c in order]
    W, label_w, bar_w, row_h = 760, 190, 450, 34
    H = 44 + len(rows) * row_h
    out = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-labelledby="pqchart-t" style="max-width:{W}px;display:block">',
           '<title id="pqchart-t">Share of sites with post-quantum key exchange, by category</title>']
    x = label_w
    for v in VERDICT_ORDER:  # legend
        out.append(f'<rect x="{x}" y="6" width="12" height="12" fill="{VERDICT_COLOR[v]}"/>'
                   f'<text x="{x + 18}" y="16" font-size="13" fill="currentColor">{VERDICT_LABEL[v]}</text>')
        x += 18 + len(VERDICT_LABEL[v]) * 7 + 22
    for i, (name, c) in enumerate(rows):
        y = 38 + i * row_h
        total = sum(c.values())
        weight = ' font-weight="700"' if i == 0 else ""
        out.append(f'<text x="0" y="{y + 17}" font-size="14"{weight} fill="currentColor">{esc(name)}</text>')
        x = label_w
        for v in VERDICT_ORDER:
            w = bar_w * c[v] / total
            if w:
                out.append(f'<rect x="{x:.1f}" y="{y + 3}" width="{w:.1f}" height="20" fill="{VERDICT_COLOR[v]}">'
                           f'<title>{VERDICT_LABEL[v]}: {c[v]} of {total}</title></rect>')
            x += w
        pct = round(100 * c["ready"] / total)
        out.append(f'<text x="{label_w + bar_w + 12}" y="{y + 17}" font-size="14"{weight} fill="currentColor">{c["ready"]} of {total} ({pct}%)</text>')
    out.append("</svg>")
    return "\n".join(out)

def pq_table(sites):
    rows = []
    for r in sorted(sites, key=lambda r: (VERDICT_ORDER.index(r["verdict"]), r["category"], r["site"])):
        old = any(v in ("TLS 1.0", "TLS 1.1") for v in r["tls_versions"])
        tag = "tag-accent" if r["verdict"] == "ready" else "tag-neutral"
        rows.append(
            f'          <tr><td>{esc(r["site"])}</td><td>{esc(r["category"])}</td>'
            f'<td><span class="tag {tag}">{VERDICT_LABEL[r["verdict"]]}</span></td>'
            f'<td>{esc(r["negotiated_group"])}</td>'
            f'<td>{esc(", ".join(r["tls_versions"]))}{" <strong>(old TLS)</strong>" if old else ""}</td>'
            f'<td>{esc(r["certificate_key"])}</td></tr>')
    return "\n".join(rows)

def and_list(xs):
    xs = list(xs)
    if len(xs) <= 1:
        return "".join(xs)
    return ", ".join(xs[:-1]) + " and " + xs[-1]

PQ_CONTACT_H = "Check your whole estate"
PQ_CONTACT_P = ("We run <a href=\"/post-quantum-security/\">post-quantum readiness reviews</a> across domains, networks, cloud accounts and code, and hand over "
                "a prioritised plan your team can act on. Tell us what you run and we will say where we would start.")

def pq_post():
    d = pq_data()
    sites = d["sites"]
    n = len(sites)
    def count(f):
        return sum(1 for r in sites if f(r))
    def by(v, cat=None):
        return sorted(r["site"] for r in sites if r["verdict"] == v and (cat is None or r["category"] == cat))
    ready = count(lambda r: r["verdict"] == "ready")
    upg = count(lambda r: r["verdict"] == "upgradeable")
    legacy = count(lambda r: r["verdict"] == "legacy")
    old = count(lambda r: any(v in ("TLS 1.0", "TLS 1.1") for v in r["tls_versions"]))
    rsa = count(lambda r: r["certificate_key"].startswith("RSA"))
    big_names = by("upgradeable", "Tech & cloud") + by("upgradeable", "Shopping & travel") + by("upgradeable", "Social & media")
    ld = {
      "@context": "https://schema.org", "@type": "BlogPosting",
      "headline": PQ_TITLE, "description": PQ_DESC,
      "datePublished": PQ_DATE, "dateModified": PQ_DATE,
      "url": SITE + PQ_PATH, "mainEntityOfPage": SITE + PQ_PATH,
      "image": SITE + "/assets/og.png",
      "author": {"@id": ORG_ID, "@type": "ProfessionalService", "name": "Paperdrop", "url": SITE + "/"},
      "publisher": {"@id": ORG_ID, "@type": "ProfessionalService", "name": "Paperdrop", "url": SITE + "/"},
      "about": ["Post-quantum cryptography", "TLS", "ML-KEM", "X25519MLKEM768"],
    }
    contact = contact_block("07", PQ_CONTACT_H, PQ_CONTACT_P)
    body = f"""
  <article>
  <section class="hero">
    <p class="crumbs"><a href="/">Paperdrop</a> / <a href="/blog/">Blog</a> / Post-quantum</p>
    <h1 class="h-display">{ready} of {n} major sites<br>are already quantum-safe.</h1>
    <p class="lede">We tested the HTTPS front door of {n} widely used websites for post-quantum key exchange, the protection against traffic being recorded today and decrypted by a quantum computer later. {round(100 * ready / n)}% already use it. Banks and government sites lag behind, and {legacy} sites do not support TLS 1.3 at all.</p>
    <p class="muted" style="margin-top:20px">4 December 2026 &middot; Paperdrop &middot; measured with <a href="{PQSCAN}">pqscan</a>, free and open source</p>
  </section>

  <section class="section">
    <span class="kicker">01 &middot; Why it matters</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">Harvest now, decrypt later</h2>
      <div>
        <p class="body">Almost every encrypted connection on the internet agrees its keys with elliptic-curve cryptography such as X25519. A large quantum computer would break that. Nobody has one yet, but traffic can be recorded today and decrypted once someone does, so anything that must stay secret for years is already exposed.</p>
        <p class="body">The fix exists and is standardised: <strong>ML-KEM</strong> (NIST FIPS 203), used in a hybrid with X25519 called <strong>X25519MLKEM768</strong>. Current versions of Chrome, Edge, Firefox and Safari offer it by default, as do OpenSSL 3.5, Go and BoringSSL. A connection is only protected if the server accepts it too. That is what we measured.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">02 &middot; Results</span>
    <hr class="rule" />
    <div class="grid-cards">
      <div class="tile tile-lead"><span class="step-no">{ready}</span><h3 class="h-step">Post-quantum</h3><p class="muted">Chose X25519MLKEM768 when offered it alongside classical groups, as a browser offers. Every site that accepted it also preferred it.</p></div>
      <div class="tile"><span class="step-no">{upg}</span><h3 class="h-step">TLS 1.3, classical only</h3><p class="muted">Modern TLS but no post-quantum group. Usually a configuration or software-version change away.</p></div>
      <div class="tile"><span class="step-no">{legacy}</span><h3 class="h-step">No TLS 1.3</h3><p class="muted">Post-quantum key exchange needs TLS 1.3, so these need a software or load-balancer upgrade first.</p></div>
      <div class="tile"><span class="step-no">{old}</span><h3 class="h-step">Still accept TLS 1.0 or 1.1</h3><p class="muted">Deprecated since 2021 (RFC 8996). Some very large sites keep them on for old devices.</p></div>
    </div>
    <div style="margin-top:48px;color:var(--color-text)">
{pq_chart(sites)}
    </div>
  </section>

  <section class="section">
    <span class="kicker">03 &middot; What stood out</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">Who is ahead, and who is not</h2>
      <div>
        <p class="body"><strong>Social media, shopping and news lead.</strong> Most of these sites sit behind large CDNs and load balancers that switched post-quantum key exchange on, so many site owners got it without changing anything themselves.</p>
        <p class="body"><strong>Banks and payments are split.</strong> {and_list(by("ready", "Banks & payments"))} are post-quantum. {and_list(by("upgradeable", "Banks & payments"))} support TLS 1.3 without it, and {and_list(by("legacy", "Banks & payments"))} do not offer TLS 1.3 at all. These are the organisations whose data most needs to stay confidential for years.</p>
        <p class="body"><strong>Search portals and government sites trail.</strong> Of the search portals, only {and_list(by("ready", "Search & portals"))} are post-quantum. Of the ten government and international sites, only {and_list(by("ready", "Government & orgs"))} are, although governments set the migration deadlines for everyone else. One, un.org, still chose RSA key exchange, which has no forward secrecy, when offered a modern browser&rsquo;s settings.</p>
        <p class="body"><strong>Big names without it yet</strong> include {and_list(big_names)}. All of them support TLS 1.3, so the step is small.</p>
        <p class="body"><strong>The groups in use are converging.</strong> Every post-quantum site accepted X25519MLKEM768. A few also accepted SecP256r1MLKEM768, MLKEM1024 or SecP384r1MLKEM1024.</p>
        <p class="body"><strong>Certificates are still classical everywhere</strong>, as expected: {rsa} sites use RSA certificate keys and the rest ECDSA. Public certificate authorities do not issue post-quantum (ML-DSA) certificates yet, so key exchange is the part that can and should be fixed now.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">04 &middot; What it means for you</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">Your front door is not your estate</h2>
      <div>
        <p class="body">A website behind a major CDN may already be post-quantum. The rest of an organisation usually is not: mail servers, VPNs, APIs, internal services, databases, the load balancers in front of them, and the keys and certificates in cloud accounts. That is where long-lived data travels.</p>
        <p class="body">The order of work is the same for everyone:</p>
        <ol class="plain-list" style="list-style:decimal;padding-left:20px">
          <li>Inventory where classical key exchange and RSA are used, including in code and infrastructure as code.</li>
          <li>Enable X25519MLKEM768 wherever TLS 1.3 already runs. It is often a setting or a library upgrade.</li>
          <li>Upgrade what cannot do TLS 1.3, and turn off TLS 1.0 and 1.1 on the way.</li>
          <li>Plan the move of signatures and certificates to ML-DSA (FIPS 204) as certificate authorities and clients support it.</li>
        </ol>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">05 &middot; Try it yourself</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">pqscan is free and open source</h2>
      <div>
        <p class="body">Every number on this page came from <a href="{PQSCAN}">pqscan</a>, the scanner we built for our post-quantum readiness reviews. It checks a domain&rsquo;s web and mail servers, whole networks, AWS, Azure and Google Cloud accounts, and source code, and writes a one-page summary or a client-ready PDF. It is a single program with nothing else to install.</p>
        <pre style="background:var(--color-neutral-900);color:var(--color-neutral-100);padding:16px 18px;overflow-x:auto;font-size:14px;line-height:22px;margin:20px 0">./pqscan yourdomain.com
./pqscan -pdf report.pdf yourdomain.com
./pqscan -net 10.0.0.0/24
./pqscan -code ./src</pre>
        <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:8px">
          <a class="btn btn-primary" href="{PQSCAN}/releases/latest" style="color:var(--color-bg)">Download pqscan</a>
          <a class="btn btn-secondary" href="/pqscan/">About pqscan</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">06 &middot; All results</span>
    <hr class="rule" />
    <div class="faq">
      <details>
        <summary>Every site we tested ({n})</summary>
        <div class="table-scroll" style="padding-bottom:24px">
        <table class="table">
          <thead><tr><th>Site</th><th>Category</th><th>Result</th><th>Key exchange chosen</th><th>TLS versions accepted</th><th>Certificate key</th></tr></thead>
          <tbody>
{pq_table(sites)}
          </tbody>
        </table>
        </div>
        <p>Raw data: <a href="{PQ_PATH}data.json">data.json</a>.</p>
      </details>
      <details>
        <summary>How we tested</summary>
        <p>On {PQ_DATE}, from Pune, India, pqscan v0.1.0 connected to port 443 of each site&rsquo;s main domain. It first offered what a current browser offers, then offered each post-quantum group (X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024, MLKEM1024), each classical group and each TLS version on its own, and recorded what the server accepted. A sample of results, both post-quantum and not, was cross-checked with OpenSSL 3.6, and agreed. Only TLS handshakes were made: no pages were crawled and nothing was logged in to.</p>
      </details>
      <details>
        <summary>Limits of this snapshot</summary>
        <p>This is the main web address only, from one location on one day. Large sites serve traffic from many edges and can answer differently by region or over time, and their subdomains, apps, APIs and mail servers can differ from the front page. The list is our own selection of widely used services across categories, not a formal ranking. Corrections are welcome at <a href="mailto:hello@paperdrop.io">hello@paperdrop.io</a>.</p>
      </details>
    </div>
  </section>
  </article>
{contact}"""
    page = head(f"{PQ_TITLE} | Paperdrop", PQ_DESC, PQ_PATH, ld, og_title=PQ_TITLE) + NAV + body + footer()
    return page.replace('<meta property="og:type" content="website" />',
                        f'<meta property="og:type" content="article" />\n<meta property="article:published_time" content="{PQ_DATE}" />')

# --------------------------------------------------------------------------
# Blog: post-quantum TLS in nginx
# --------------------------------------------------------------------------

NG_SLUG = "post-quantum-tls-nginx"
NG_PATH = f"/blog/{NG_SLUG}/"
NG_TITLE = "How to enable post-quantum TLS in nginx"
NG_DESC = ("nginx gets post-quantum key exchange (X25519MLKEM768) from OpenSSL 3.5, often by default. "
           "One popular setting turns it off, and older OpenSSL cannot do it at all. Tested steps to check, fix and verify.")
NG_DATE = "2026-12-04"
NG_CONTACT_P = ('nginx is one server. Mail, VPNs, APIs, load balancers, cloud keys and code usually need the same work. '
                'Our <a href="/post-quantum-security/">post-quantum security review</a> scans all of it, read-only, '
                'and hands over a prioritised plan.')

BLOG_POSTS = [  # newest first
    (NG_PATH, NG_TITLE, NG_DESC, NG_DATE),
    (PQ_PATH, PQ_TITLE, PQ_DESC, PQ_DATE),
]

def ng_post():
    pre = ('style="background:var(--color-neutral-900);color:var(--color-neutral-100);padding:16px 18px;'
           'overflow-x:auto;font-size:14px;line-height:22px;margin:12px 0 20px;white-space:pre"')
    ld = {
        "@context": "https://schema.org", "@type": "TechArticle",
        "headline": NG_TITLE, "description": NG_DESC,
        "datePublished": NG_DATE, "dateModified": NG_DATE,
        "url": SITE + NG_PATH, "mainEntityOfPage": SITE + NG_PATH,
        "image": SITE + "/assets/og.png",
        "proficiencyLevel": "Intermediate",
        "dependencies": "nginx, OpenSSL 3.5 or newer",
        "author": {"@id": ORG_ID, "@type": "ProfessionalService", "name": "Paperdrop", "url": SITE + "/"},
        "publisher": {"@id": ORG_ID, "@type": "ProfessionalService", "name": "Paperdrop", "url": SITE + "/"},
        "about": ["nginx", "Post-quantum cryptography", "TLS 1.3", "X25519MLKEM768", "ML-KEM", "OpenSSL"],
    }
    body = f"""
  <style>.how p code, .how td code, .how li code {{ font-size: 0.86em; }} .how .tag {{ white-space: nowrap; }}</style>
  <article class="how">
  <section class="hero">
    <p class="crumbs"><a href="/">Paperdrop</a> / <a href="/blog/">Blog</a> / nginx</p>
    <h1 class="h-display">Post-quantum TLS<br>in nginx.</h1>
    <p class="lede">nginx gets post-quantum key exchange from OpenSSL. With OpenSSL 3.5 or newer it is on by default, unless your configuration turns it off, and one of the most widely copied TLS settings does exactly that. Here is how to check, fix and verify it, with every step tested.</p>
    <p class="muted" style="margin-top:20px">4 December 2026 &middot; Paperdrop &middot; 6 minute read</p>
  </section>

  <section class="section">
    <span class="kicker">01 &middot; The short answer</span>
    <hr class="rule" />
    <h2 class="h-section">Three situations</h2>
      <div style="margin-top:24px">
        <div class="table-scroll">
        <table class="table">
          <thead><tr><th>Your server</th><th>Result</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td>OpenSSL 3.5 or newer, no <code>ssl_ecdh_curve</code> line</td><td><span class="tag tag-accent">Post-quantum</span></td><td>Nothing</td></tr>
            <tr><td>OpenSSL 3.5 or newer, <code>ssl_ecdh_curve X25519:prime256v1:secp384r1;</code></td><td><span class="tag tag-neutral">Classical only</span></td><td>Change one line (step 2)</td></tr>
            <tr><td>OpenSSL 3.0 to 3.4, for example Ubuntu 24.04</td><td><span class="tag tag-neutral">Classical only</span></td><td>Get OpenSSL 3.5 (step 3)</td></tr>
          </tbody>
        </table>
        </div>
        <p class="body" style="max-width:72ch;margin-top:24px">The group you want is <strong>X25519MLKEM768</strong>: classical X25519 combined with ML-KEM-768 (NIST FIPS 203). Chrome, Edge, Firefox and Safari offer it by default. If the server accepts it, the connection is protected against traffic being recorded now and decrypted by a quantum computer later. In <a href="{PQ_PATH}">our test of 102 major websites</a>, 19 supported TLS 1.3 but not this group.</p>
      </div>
  </section>

  <section class="section">
    <span class="kicker">02 &middot; Step 1</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">Check which OpenSSL nginx uses</h2>
      <div>
        <p class="body">Ask nginx, not the <code>openssl</code> command: they can differ.</p>
        <pre {pre}>nginx -V 2>&amp;1 | grep -i openssl</pre>
        <p class="body">On the official nginx Docker image this prints:</p>
        <pre {pre}>built with OpenSSL 3.5.7 9 Jun 2026 (running with OpenSSL 3.5.9 29 Sep 2026)</pre>
        <p class="body">The <em>running with</em> version is the one that counts. You need <strong>3.5 or newer</strong>. Debian 13 and the official nginx images (Debian and Alpine) have it. Ubuntu 24.04 LTS ships 3.0.13, which has no ML-KEM; skip to step 3 if that is you.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">03 &middot; Step 2</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">Find the setting that turns it off</h2>
      <div>
        <p class="body">Look for a groups or curves list anywhere in the configuration, including included files such as hardening snippets:</p>
        <pre {pre}>grep -rnE "ssl_ecdh_curve|ssl_conf_command +Groups" /etc/nginx/</pre>
        <p class="body">A line like this, common in configurations generated by the Mozilla SSL Configuration Generator and in hardening guides, limits nginx to classical groups:</p>
        <pre {pre}>ssl_ecdh_curve X25519:prime256v1:secp384r1;</pre>
        <p class="body">In our test, a server with this line negotiated plain X25519 with a browser-like client, and refused a client that offered only X25519MLKEM768. Fix it in one of two ways.</p>
        <p class="body"><strong>Remove the line.</strong> OpenSSL 3.5&rsquo;s defaults already prefer X25519MLKEM768 and fall back to X25519 and the NIST curves for older clients.</p>
        <p class="body"><strong>Or put the post-quantum group first</strong>, if your policy needs an explicit list:</p>
        <pre {pre}>ssl_protocols TLSv1.2 TLSv1.3;
ssl_ecdh_curve X25519MLKEM768:X25519:prime256v1:secp384r1;</pre>
        <p class="body">Post-quantum key exchange needs TLS 1.3, so make sure <code>TLSv1.3</code> is in <code>ssl_protocols</code>. Then test and reload:</p>
        <pre {pre}>nginx -t &amp;&amp; systemctl reload nginx</pre>
        <p class="muted"><code>ssl_conf_command Groups X25519MLKEM768:X25519:prime256v1:secp384r1;</code> works the same way if you prefer to pass the setting straight to OpenSSL.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">04 &middot; Step 3</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">If your OpenSSL is older than 3.5</h2>
      <div>
        <p class="body">Adding X25519MLKEM768 will not work. On Ubuntu 24.04, <code>nginx -t</code> rejects it:</p>
        <pre {pre}>[emerg] SSL_CTX_set1_curves_list("X25519MLKEM768:X25519:prime256v1:secp384r1")
failed (SSL: error:0A080106:SSL routines::passed invalid argument:
group 'X25519MLKEM768' cannot be set)
nginx: configuration file /etc/nginx/nginx.conf test failed</pre>
        <p class="body">That failure is safe: nginx keeps running on the old configuration, as long as you always run <code>nginx -t</code> before reloading. The <code>?X25519MLKEM768</code> spelling, which tells newer OpenSSL to skip a group it does not know, is rejected by OpenSSL 3.0 too.</p>
        <p class="body">Your options, in order of preference:</p>
        <ol class="plain-list" style="list-style:decimal;padding-left:20px">
          <li>Move to an operating system release with OpenSSL 3.5, such as Debian 13.</li>
          <li>Run nginx from the official Docker image, which carries its own OpenSSL 3.5.</li>
          <li>Terminate TLS at a load balancer or CDN that already supports X25519MLKEM768, and keep nginx behind it.</li>
        </ol>
        <p class="body">Building nginx against a separately installed OpenSSL also works, but you then own its security updates. Avoid it unless you already do that.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">05 &middot; Step 4</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">Verify it from outside</h2>
      <div>
        <p class="body">With OpenSSL 3.5 or newer on your own machine, offer only the post-quantum group:</p>
        <pre {pre}>openssl s_client -connect example.com:443 -groups X25519MLKEM768 &lt;/dev/null 2&gt;/dev/null \\
  | grep "Negotiated TLS1.3 group"</pre>
        <p class="body">A post-quantum server answers <code>Negotiated TLS1.3 group: X25519MLKEM768</code>. A classical-only server ends the handshake with <code>alert handshake failure</code>.</p>
        <p class="body">In Chrome or Edge, open the developer tools, choose <strong>Security</strong>, and look at the connection: it names the key exchange, which should be X25519MLKEM768.</p>
        <p class="body">Or check the whole domain, mail servers included, with <a href="/pqscan/">pqscan</a>, our free open-source scanner:</p>
        <pre {pre}>pqscan example.com</pre>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">06 &middot; Good to know</span>
    <hr class="rule" />
    <div class="faq">
      <details>
        <summary>My site is behind a CDN or load balancer</summary>
        <p>Visitors negotiate with whatever terminates TLS first. If that is a CDN or a cloud load balancer, its settings decide, not nginx&rsquo;s. Many CDNs already offer X25519MLKEM768; cloud load balancers often need a newer TLS policy chosen explicitly. Fix nginx as well for the connection between them.</p>
      </details>
      <details>
        <summary>nginx as a client to HTTPS back ends</summary>
        <p>When nginx proxies to an HTTPS upstream, that connection follows the same rules on the nginx side. With OpenSSL 3.5 the defaults already offer X25519MLKEM768; to set the list explicitly, use <code>proxy_ssl_conf_command Groups X25519MLKEM768:X25519;</code> (nginx 1.19.4 or newer). The back end has to support it too.</p>
      </details>
      <details>
        <summary>Do I need new certificates?</summary>
        <p>No. This change protects the key exchange, which is what recorded traffic depends on. Your RSA or ECDSA certificate keeps working. Post-quantum (ML-DSA) certificates are a later, separate step, once certificate authorities and browsers support them.</p>
      </details>
      <details>
        <summary>Will old clients break?</summary>
        <p>No. Clients that do not offer X25519MLKEM768 negotiate X25519 or a NIST curve exactly as before, as long as those stay in the list. Keep TLS 1.2 enabled if you still serve clients that need it.</p>
      </details>
      <details>
        <summary>How we tested</summary>
        <p>On 4 December 2026 we ran the official nginx 1.31.10 Docker image (Debian 13, OpenSSL 3.5.9) with the default settings, the Mozilla-style <code>ssl_ecdh_curve</code> line, and both fixes, and connected with OpenSSL 3.6 offering a browser-like list and X25519MLKEM768 alone. We repeated the configuration tests on Ubuntu 24.04&rsquo;s nginx package (OpenSSL 3.0.13).</p>
      </details>
    </div>
  </section>
  </article>
{contact_block("07", "Beyond the web server", NG_CONTACT_P)}"""
    page = head(f"{NG_TITLE} | Paperdrop", NG_DESC, NG_PATH, ld, og_title=NG_TITLE) + NAV + body + footer()
    return page.replace('<meta property="og:type" content="website" />',
                        f'<meta property="og:type" content="article" />\n<meta property="article:published_time" content="{NG_DATE}" />')

def blog_index():
    path = "/blog/"
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Paperdrop blog", "url": SITE + path,
          "publisher": {"@id": ORG_ID, "@type": "ProfessionalService", "name": "Paperdrop", "url": SITE + "/"},
          "blogPost": [{"@type": "BlogPosting", "headline": t, "url": SITE + p, "datePublished": d} for p, t, _, d in BLOG_POSTS]}
    def nice(d):
        y, m, day = d.split("-")
        return f"{int(day)} {['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(m) - 1]} {y}"
    tiles = "\n".join(f'''      <div class="{'tile tile-lead' if i == 0 else 'tile'}">
        <span class="step-no">{nice(d)}</span>
        <h3 class="h-card"><a class="card-link" href="{p}">{esc(t)}</a></h3>
        <p class="muted">{esc(desc)}</p>
      </div>''' for i, (p, t, desc, d) in enumerate(BLOG_POSTS))
    body = f"""
  <section class="hero">
    <p class="crumbs"><a href="/">Paperdrop</a> / Blog</p>
    <h1 class="h-display">Notes from<br>the work.</h1>
    <p class="lede">Findings, measurements and tools from our consulting work.</p>
  </section>

  <section class="section">
    <span class="kicker">Posts</span>
    <hr class="rule" />
    <div class="grid-cards">
{tiles}
    </div>
  </section>
"""
    return head("Blog | Paperdrop", "Findings, measurements and how-to guides from Paperdrop's consulting work, starting with post-quantum readiness.",
                path, ld, og_title="Paperdrop blog") + NAV + body + footer()

# --------------------------------------------------------------------------
# Product: pqscan
# --------------------------------------------------------------------------

PQ_PRODUCT_PATH = "/pqscan/"
PQ_VERSION = "0.1.0"
PQ_PRODUCT_DESC = ("pqscan is a free, open-source scanner that checks domains, networks, AWS, Azure and Google Cloud "
                   "accounts and source code for post-quantum readiness, and shows where RSA and classical key "
                   "exchange are still used. One program, nothing to install, read-only.")

PQ_MODES = [
    ("Domains", "pqscan example.com",
     "A domain's web and mail servers: every TLS version, post-quantum and classical group offered on its own, "
     "the certificate chain, SPF, DMARC, DKIM, MTA-STS, DNSSEC and security headers."),
    ("Networks", "pqscan -net 10.0.0.0/24",
     "Every host on a network you own: open ports, then TLS and SSH on each, including SSH key exchange, host keys, "
     "ciphers and MACs."),
    ("Cloud", "pqscan -cloud aws",
     "Keys, certificates, TLS policies and endpoints in AWS, Azure or Google Cloud, through the provider's own "
     "command-line tool with read-only list and describe calls."),
    ("Code", "pqscan -code ./src",
     "Source code and infrastructure as code for the cryptography it uses: RSA, elliptic curves, weak key sizes, "
     "old TLS settings and private keys checked in by mistake."),
]

PQ_TRUST = [
    ("Read-only", "It makes TLS and SSH handshakes, DNS lookups and cloud list and describe calls. It never logs in, changes settings or reads secrets."),
    ("Runs where you are", "Results stay on your machine. Nothing is sent to us or to any service."),
    ("One program", "A single file for Linux, macOS or Windows. No runtime, no dependencies, no agent to deploy."),
    ("Open source", "MIT licence. Read every line on GitHub; each release lists its SHA-256 checksums."),
    ("Checked", "Results were cross-checked against OpenSSL 3.6 in our study of 102 major websites."),
]

def pqscan_page():
    ld = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "@id": SITE + PQ_PRODUCT_PATH + "#software",
        "name": "pqscan",
        "description": PQ_PRODUCT_DESC,
        "url": SITE + PQ_PRODUCT_PATH,
        "image": SITE + "/assets/pqscan/icon-512.png",
        "applicationCategory": "SecurityApplication",
        "operatingSystem": "Linux, macOS, Windows",
        "softwareVersion": PQ_VERSION,
        "license": "https://opensource.org/licenses/MIT",
        "downloadUrl": PQSCAN + "/releases/latest",
        "codeRepository": PQSCAN,
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "author": {"@id": ORG_ID, "@type": "ProfessionalService", "name": "Paperdrop", "url": SITE + "/"},
    }
    modes = "\n".join(
        f'''      <div class="{'tile tile-lead' if i == 0 else 'tile'}">
        <span class="step-no">{i + 1:02d}</span>
        <h3 class="h-step">{esc(name)}</h3>
        <p class="muted">{esc(text)}</p>
        <p class="muted" style="margin-top:10px"><code>{esc(cmd)}</code></p>
      </div>''' for i, (name, cmd, text) in enumerate(PQ_MODES))
    trust = rows_html([(k, esc(v)) for k, v in PQ_TRUST])
    pre = ('style="background:var(--color-neutral-900);color:var(--color-neutral-100);padding:16px 18px;'
           'overflow-x:auto;font-size:14px;line-height:22px;margin:12px 0 24px"')
    body = f"""
  <section class="hero">
    <p class="crumbs"><a href="/">Paperdrop</a> / <a href="/#beredo">Products</a> / pqscan</p>
    <p class="beredo-brand" style="margin:0 0 24px"><img src="/assets/logos/pqscan.svg" alt="" width="40" height="40" style="border-radius:9px" />pqscan</p>
    <h1 class="h-display">Is your encryption<br>ready for quantum?</h1>
    <p class="lede">pqscan checks your domains, networks, cloud accounts and code for post-quantum readiness, and shows exactly where RSA and classical key exchange are still in use. It is free, open source and read-only, and it runs on your own machine.</p>
    <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:32px">
      <a class="btn btn-primary" href="{PQSCAN}/releases/latest" style="color:var(--color-bg)">Download pqscan</a>
      <a class="btn btn-secondary" href="{PQSCAN}">Source on GitHub</a>
    </div>
    <p class="muted" style="margin-top:16px">Version {PQ_VERSION} &middot; Linux, macOS and Windows &middot; MIT licence</p>
  </section>

  <section class="section">
    <span class="kicker">01 &middot; What it checks</span>
    <hr class="rule" />
    <div class="grid-cards">
{modes}
    </div>
    <p class="muted" style="margin-top:28px">Prefer a browser? <code>pqscan -serve :8080</code> runs domain scans from a web page, for colleagues who would rather not open a terminal.</p>
  </section>

  <section class="section">
    <span class="kicker">02 &middot; What you get</span>
    <hr class="rule" />
    <div class="two-col">
      <div>
        <h2 class="h-section">One page, then every detail</h2>
        <p class="body">Every scan ends with a one-page summary: a risk level, a verdict for each server, and the actions that matter most, in order. Ask for more when you need it.</p>
        <ul class="plain-list">
          <li><strong>-full</strong>: every handshake, certificate chain and finding</li>
          <li><strong>-pdf report.pdf</strong>: a client-ready report</li>
          <li><strong>-md</strong>, <strong>-html</strong>, <strong>-json</strong>: for wikis, tickets and other tools</li>
          <li><strong>-strict</strong>: fails a CI build when anything is not post-quantum ready</li>
        </ul>
      </div>
      <figure style="margin:0">
        <img src="/assets/pqscan/summary.svg" alt="pqscan's one-page summary for cloudflare.com: every server post-quantum ready, with the remaining actions listed by priority" width="1119" height="733" style="width:100%;height:auto;display:block;box-shadow:0 12px 40px color-mix(in srgb, var(--color-text) 18%, transparent)" />
        <figcaption class="muted" style="margin-top:12px">The summary for cloudflare.com, as pqscan prints it.</figcaption>
      </figure>
    </div>
  </section>

  <section class="section">
    <span class="kicker">03 &middot; Install</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">Running in a minute</h2>
      <div>
        <p class="body">With Homebrew on macOS or Linux:</p>
        <pre {pre}>brew install paperdropio/tap/pqscan
pqscan yourdomain.com</pre>
        <p class="body">Or download the program for your system from the <a href="{PQSCAN}/releases/latest">releases page</a>, unpack it and run it:</p>
        <pre {pre}>./pqscan yourdomain.com
./pqscan -pdf report.pdf yourdomain.com</pre>
        <p class="muted">Cloud scans use the AWS, Azure or Google Cloud command-line tool you already sign in with. Full instructions are in the <a href="{PQSCAN}#readme">README</a>.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">04 &middot; Why you can run it</span>
    <hr class="rule" />
    <div class="two-col">
      <div>
        <h2 class="h-section">Safe to point at production</h2>
        <p class="body">A scanner you run against your own infrastructure has to be one you can trust. pqscan only looks; it never changes anything.</p>
      </div>
      <div style="display:grid;gap:0">
{trust}
      </div>
    </div>
  </section>

  <section class="section">
    <span class="kicker">05 &middot; In practice</span>
    <hr class="rule" />
    <div class="two-col">
      <h2 class="h-section">What it found on 102 major sites</h2>
      <div>
        <p class="body">We used pqscan to test the front door of 102 of the world&rsquo;s most-used websites. 68% already use post-quantum key exchange; banks and government sites lag, and 14 sites do not support TLS 1.3 at all.</p>
        <p class="body"><a href="{PQ_PATH}">Read the study &rarr;</a></p>
        <p class="body">Want the whole estate checked, including networks, cloud accounts and code, with a prioritised plan your team can act on? That is our <a href="/post-quantum-security/">post-quantum security review</a>.</p>
      </div>
    </div>
  </section>
{contact_block("06", "Scan your infrastructure", "Tell us what you run: domains, office or data-centre networks, AWS, Azure or Google Cloud, and code. We will reply with a fixed-price scope for a read-only scan and plan.")}"""
    return head("pqscan: free post-quantum readiness scanner | Paperdrop", PQ_PRODUCT_DESC, PQ_PRODUCT_PATH, ld,
                og_title="pqscan: is your encryption ready for quantum?") + NAV + body + footer()

# --------------------------------------------------------------------------

def write(rel, content):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print(f"wrote {rel} ({len(content.encode())} bytes)")

if __name__ == "__main__":
    for slug, s in SERVICES.items():
        write(f"{slug}/index.html", service_page(slug, s))
    for slug, L in LOCATIONS.items():
        write(f"{slug}/index.html", location_page(slug, L))
    write("404.html", not_found_page())
    write("pqscan/index.html", pqscan_page())
    write("blog/index.html", blog_index())
    write(f"blog/{NG_SLUG}/index.html", ng_post())
    write(f"blog/{PQ_SLUG}/index.html", pq_post())
