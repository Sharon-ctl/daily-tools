from pathlib import Path

NAME = "Daily Tools"
REPO = "https://github.com/Sharon-ctl/daily-tools"
TOOLS = [
    ("repair-or-replace.html", "Repair or replace", "Compare a repair quote with the price of buying new, per year of use."),
    ("warranty.html", "Warranty end date", "See when cover ends, how long is left and what to keep for a claim."),
    ("electricity-cost.html", "Appliance electricity cost", "Estimate the units and rupees an appliance adds each month."),
]
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231d4ed8'/%3E%3Cpath d='M8 17l5 5 11-12' fill='none' stroke='white' stroke-width='4'/%3E%3C/svg%3E"

def page(file, title, desc, body, script=False):
    links = [("index.html", "Tools"), ("about.html", "About"), ("privacy.html", "Privacy"), ("contact.html", "Contact")]
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a>' for h, t in links)
    js = '\n<script src="tools.js"></script>' if script else ""
    Path(file).write_text(f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="color-scheme" content="light">
<meta name="description" content="{desc}">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap bar"><a class="brand" href="index.html"><img src="{ICON}" alt="" width="28" height="28">{NAME}</a><nav aria-label="Main">{nav}</nav></div></header>
<main id="main" class="wrap">
{body}
</main>
<footer><div class="wrap bar"><span>{NAME}: free tools for everyday decisions.</span><span><a href="privacy.html">Privacy</a> <a href="contact.html">Report a problem</a></span></div></footer>{js}
</body>
</html>
""")

ART = {
"repair-or-replace": """<rect x="92" y="28" width="136" height="146" rx="14" fill="#fff" stroke="#17324d" stroke-width="5"/><path d="M92 62h136" stroke="#17324d" stroke-width="5"/><circle cx="114" cy="45" r="6" fill="#ff7a59"/><circle cx="134" cy="45" r="6" fill="#ffc933"/><circle cx="160" cy="117" r="40" fill="#bfe3ff" stroke="#17324d" stroke-width="5"/><g class="spin"><path d="M137 117a23 23 0 0 1 23-23M183 117a23 23 0 0 1-23 23" fill="none" stroke="#1d4ed8" stroke-width="7" stroke-linecap="round"/></g><g class="nudge"><path d="M236 150l34-34a19 19 0 0 0 22-25l-12 12-12-3-3-12 12-12a19 19 0 0 0-25 22l-34 34a10 10 0 0 0 18 18z" fill="#ff7a59" stroke="#17324d" stroke-width="4" stroke-linejoin="round"/></g>""",
"warranty": """<rect x="68" y="40" width="148" height="132" rx="14" fill="#fff" stroke="#17324d" stroke-width="5"/><path d="M68 76h148" stroke="#17324d" stroke-width="5"/><path d="M102 28v24M182 28v24" stroke="#17324d" stroke-width="8" stroke-linecap="round"/><g fill="#cfd9e4"><rect x="88" y="94" width="22" height="18" rx="4"/><rect x="130" y="94" width="22" height="18" rx="4"/><rect x="172" y="94" width="22" height="18" rx="4"/><rect x="88" y="130" width="22" height="18" rx="4"/></g><rect x="130" y="130" width="22" height="18" rx="4" fill="#ff7a59"/><g class="nudge"><path d="M232 82l40 15v31c0 28-18 44-40 53-22-9-40-25-40-53V97z" fill="#2fbf8f" stroke="#17324d" stroke-width="5" stroke-linejoin="round"/><path d="M214 129l13 13 24-27" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>""",
"electricity-cost": """<rect x="62" y="36" width="126" height="138" rx="16" fill="#fff" stroke="#17324d" stroke-width="5"/><rect x="80" y="56" width="90" height="38" rx="7" fill="#17324d"/><g fill="#ffc933"><rect x="90" y="66" width="12" height="18" rx="2"/><rect x="108" y="66" width="12" height="18" rx="2"/><rect x="126" y="66" width="12" height="18" rx="2"/><rect class="blink" x="144" y="66" width="12" height="18" rx="2"/></g><circle cx="125" cy="134" r="22" fill="#bfe3ff" stroke="#17324d" stroke-width="4"/><g class="spin"><path d="M125 116v36M107 134h36" stroke="#1d4ed8" stroke-width="4"/></g><g class="nudge"><circle cx="244" cy="94" r="38" fill="#ffc933" stroke="#17324d" stroke-width="5"/><rect x="228" y="130" width="32" height="30" rx="6" fill="#cfd9e4" stroke="#17324d" stroke-width="5"/><path d="M248 70l-18 28h14l-6 22 20-30h-14z" fill="#fff" stroke="#17324d" stroke-width="3" stroke-linejoin="round"/></g>""",
}
STEPS = {
"repair-or-replace": ("Is the repair worth it?", ["Enter the repair quote and the price of a new one", "Guess how long each will last", "See which costs less per year"]),
"warranty": ("Are you still covered?", ["Enter the purchase date", "Add the warranty length in months", "See the end date and days left"]),
"electricity-cost": ("What does it add to the bill?", ["Enter the watts from the label", "Add hours, days and your unit price", "See units and rupees a month"]),
}

def art(slug):
    # A photo in images/<tool>.jpg replaces the drawing.
    if Path(f"images/{slug}.jpg").exists():
        return f'<img src="images/{slug}.jpg" alt="" loading="lazy">'
    return f'<svg viewBox="0 0 360 200" aria-hidden="true">{ART[slug]}</svg>'

cards = ""
for f, t, d in TOOLS:
    slug = f[:-5]; q, steps = STEPS[slug]
    items = "".join(f"<li>{x}</li>" for x in steps)
    cards += f'<li class="card {slug}"><a href="{f}"><div class="art">{art(slug)}</div><div class="body"><h2>{t}</h2><p>{d}</p><span class="go">Open tool</span></div><div class="peek"><strong>{q}</strong><ol>{items}</ol><span class="go">Open tool</span></div></a></li>'

page("index.html", f"{NAME}: free tools for everyday decisions",
     "Free tools for repair, warranty and electricity cost decisions. No sign-up.",
f"""<section class="intro">
<h1>Work it out before you pay</h1>
<p>Quick, free tools for household money decisions. No sign-up, and what you type stays on your device.</p>
</section>
<ul class="cards">{cards}</ul>""")

def field(id, label, hint="", type="number", extra='min="0" step="any" inputmode="decimal"'):
    h = f'<small id="{id}-h">{hint}</small>' if hint else ""
    d = f' aria-describedby="{id}-h"' if hint else ""
    return f'<div class="field"><label for="{id}">{label}</label><input id="{id}" name="{id}" type="{type}" {extra} required{d}>{h}</div>'

def tool(i, fields, empty, notes):
    file, title, desc = TOOLS[i]
    page(file, f"{title} | {NAME}", desc,
f"""<section class="intro"><h1>{title}</h1><p>{desc}</p></section>
<div class="calc">
<form data-tool="{file[:-5]}" novalidate>{"".join(fields)}<button type="reset">Clear</button></form>
<section class="result" aria-live="polite" data-empty="{empty}"><p>{empty}</p></section>
</div>
<noscript><p>This tool needs JavaScript turned on.</p></noscript>
<section class="notes">{notes}</section>""", script=True)

tool(0, [field("quote", "Repair quote (₹)"),
         field("after", "Years you expect it to last after repair", "Ask the technician for an honest guess."),
         field("price", "Price of a new one (₹)", "Include delivery and installation."),
         field("life", "Years you expect a new one to last")],
     "Fill in all four boxes to compare.",
"""<h2>How this works</h2>
<p>Each cost is divided by the years of use you expect from it. If the two yearly figures are within 10% of each other, it is called a close call.</p>
<p>It leaves out resale value, running costs and the chance of another fault. Check first whether the repair is covered by warranty.</p>""")

tool(1, [field("bought", "Date of purchase or delivery", "Use the date your warranty terms count from.", "date", ""),
         field("months", "Warranty length (months)", "1 year is 12 months.", extra='min="1" max="600" step="1" inputmode="numeric"')],
     "Enter the date and warranty length.",
"""<h2>Keep these for a claim</h2>
<ul><li>Invoice or bill showing the date and seller</li><li>Warranty card or the written terms</li><li>Serial number or IMEI</li><li>Photos or a short video of the fault</li><li>Complaint numbers and messages from the company</li></ul>
<p>The date shown is an estimate. Your warranty terms decide the actual start, end and what is covered. Parts such as a compressor or motor may have separate cover.</p>""")

tool(2, [field("watts", "Power rating (watts)", "Printed on the label or in the manual."),
         field("count", "How many of this appliance", extra='min="1" step="1" inputmode="numeric"'),
         field("hours", "Hours used per day", extra='min="0" max="24" step="any" inputmode="decimal"'),
         field("days", "Days used per month", extra='min="0" max="31" step="1" inputmode="numeric"'),
         field("rate", "Price per unit (₹ per kWh)", "Use the rate that applies to you, from your bill.")],
     "Fill in all five boxes to estimate the cost.",
"""<h2>How this works</h2>
<p>Units = watts × number × hours × days ÷ 1000. Cost = units × your price per unit.</p>
<p>Fridges and air conditioners switch their compressors on and off or change speed, so the label rating can overstate what they use. Slab rates, fixed charges and taxes are not included.</p>""")

page("about.html", f"About | {NAME}", f"What {NAME} is and how it is made.",
f"""<article class="text"><h1>About</h1>
<p>{NAME} is a growing set of small, free tools for everyday decisions, made by Sharon with help from AI.</p>
<p>Results are meant as a guide. Check important decisions about money, warranties or legal rights with the official source.</p></article>""")

page("privacy.html", f"Privacy | {NAME}", f"How {NAME} handles your data.",
"""<article class="text"><h1>Privacy</h1>
<p>Last updated: 5 December 2026</p>
<h2>What you type into tools</h2>
<p>Calculations run in your browser. The site does not send or save what you enter.</p>
<h2>What this site collects</h2>
<p>The site has no accounts, analytics or ads, and its own code sets no cookies.</p>
<h2>Hosting</h2>
<p>The company hosting the site may record technical data, such as your IP address, to deliver pages and keep them secure.</p>
<h2>Changes</h2>
<p>This page will be updated before ads, analytics or any data collection are added.</p></article>""")

page("contact.html", f"Contact | {NAME}", f"Report a problem or suggest a tool for {NAME}.",
f"""<article class="text"><h1>Contact</h1>
<p>Found a mistake, or need a tool that isn't here? <a href="{REPO}/issues">Open an issue on GitHub</a>.</p>
<p>You need a GitHub account, and issues are public, so leave out personal details.</p></article>""")
