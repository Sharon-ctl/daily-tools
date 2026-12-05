from pathlib import Path

NAME = "Daily Tools"
REPO = "https://github.com/Sharon-ctl/daily-tools"

def page(file, title, desc, body):
    links = [("index.html", "Home"), ("about.html", "About"), ("privacy.html", "Privacy"), ("contact.html", "Contact")]
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a>' for h, t in links)
    Path(file).write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><a class="brand" href="index.html">{NAME}</a><nav>{nav}</nav></header>
<main>
{body}
</main>
<footer>{NAME}. Free tools for everyday problems.</footer>
</body>
</html>
""")

page("index.html", f"{NAME}: free tools for everyday problems",
     "Small, free tools for everyday problems. No sign-up.",
"""<h1>Small tools for everyday problems</h1>
<p class="lead">Free to use, no sign-up, and built to work on your phone.</p>
<h2>Tools</h2>
<p>The first tool is on its way. These are planned:</p>
<ul class="cards">
<li><h3>Repair or replace?</h3><p>Compare the cost of fixing something with buying new.</p><span>Planned</span></li>
<li><h3>Warranty checklist</h3><p>Check when cover ends and what to gather for a claim.</p><span>Planned</span></li>
<li><h3>Appliance electricity cost</h3><p>Estimate what an appliance adds to your bill.</p><span>Planned</span></li>
</ul>""")

page("about.html", f"About | {NAME}", f"What {NAME} is and how it is made.",
f"""<h1>About</h1>
<p>{NAME} is a growing set of small, free tools for everyday problems, made by Sharon with help from AI.</p>
<p>Results are meant as a guide. Check important decisions about money, warranties or legal rights with the official source.</p>""")

page("privacy.html", f"Privacy | {NAME}", f"How {NAME} handles your data.",
"""<h1>Privacy</h1>
<p>Last updated: 5 December 2026</p>
<h2>What this site collects</h2>
<p>The site has no accounts, forms, analytics or ads, and its own code sets no cookies.</p>
<h2>Hosting</h2>
<p>The company hosting the site may record technical data, such as your IP address, to deliver pages and keep them secure.</p>
<h2>Changes</h2>
<p>This page will be updated before ads, analytics or any data collection are added.</p>""")

page("contact.html", f"Contact | {NAME}", f"Report a problem or suggest a tool for {NAME}.",
f"""<h1>Contact</h1>
<p>Found a mistake, or need a tool that isn't here? <a href="{REPO}/issues">Open an issue on GitHub</a>.</p>
<p>You need a GitHub account, and issues are public, so leave out personal details.</p>""")
