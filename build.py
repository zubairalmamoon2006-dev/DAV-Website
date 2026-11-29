#!/usr/bin/env python3
"""Builds the DAV Team static site: one shared head, nav and footer, six pages.
Run: python3 build.py  (writes *.html beside this file)"""
import math, random, pathlib

ROOT = pathlib.Path(__file__).parent
EMAIL = "heads.davteam@gmail.com"
import hashlib as _h, pathlib as _p
def _v(f): return _h.md5((_p.Path(__file__).parent / f).read_bytes()).hexdigest()[:8]

IG = "https://www.instagram.com/dav_team.iitb"
LI = "https://www.linkedin.com/company/dav-team-iit-bombay/"
LINKTREE = "https://linktr.ee/dav_team"
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
CHECK = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.2 5 8.5l4.5-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PRIMARY = "Explore our tools"

NAV = [("about.html", "About"), ("projects.html", "Projects"), ("events.html", "Events"),
       ("resources.html", "Resources"), ("team.html", "Team")]

HEAD = """<!doctype html>
<html lang="en" data-type="software" data-radius="soft" data-buttons="tonal" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{ogdesc}">
<meta property="og:image" content="img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0b0e0f">
<!-- <link rel="canonical" href="https://[the team's domain]/"> : add once the domain is known -->
<meta name="site-kind" content="software">
<meta name="page-type" content="software">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400..700&family=JetBrains+Mono:wght@400..500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/system.css">
<link rel="stylesheet" href="assets/ui/cards.css">
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/backgrounds/backgrounds.css">
<link rel="stylesheet" href="assets/layout/layout.css">
<link rel="stylesheet" href="assets/icons/icon.css">
<style>
:root {{
  --p-bg: #0b0e0f; --p-surface: #121718; --p-ink: #eef4f4; --p-muted: #7d8282;
  --p-accent: #3fd3d0; --p-accent-ink: #0b0e0f; --p-action: #3fd3d0; --p-action-ink: #0b0e0f;
  --p-inv-bg: #eef4f4; --p-inv-surface: #dce1e1; --p-inv-ink: #0b0e0f; --p-inv-muted: #565a5b;
  --p-inv-accent: #0b0e0f; --p-inv-accent-ink: #eef4f4; --p-inv-action: #0b0e0f; --p-inv-action-ink: #eef4f4;
  --font-display: "Host Grotesk", system-ui, sans-serif;
  --font-text: "Host Grotesk", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
  --display-weight: 500;
  --display-tracking: -0.035em;
  --display-tracking-xl: -0.04em;
}}
</style>
<link rel="stylesheet" href="assets/diagrams/diagram.css">
<link rel="stylesheet" href="css/site.css">
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<script src="assets/backgrounds/backgrounds.js"></script>
{moment_head}
{intro_head}
<style>{page_css}</style>
</head>
<body>
{intro_body}
<!-- type: software (a student team that builds data tools)
     deal: hero centred (home) / statement (inner pages), nav-cards dealt, built as link panel (no photographs),
     close-word, footer-dark, rhythm surface-pairs, buttons tonal, mark: the client's own wordmark
     palette: the client's own colours (start.mjs brand): near-black ground, cyan accent, from the team banner
     effect: the team's network mesh (canvas) in the hero; moments: letters-assemble (home) -->
"""

INTRO_HEAD = """<script>(function(){var d=document.documentElement,r=matchMedia('(prefers-reduced-motion: reduce)').matches,s=null;try{s=sessionStorage.getItem('dav-intro')}catch(e){}
d.classList.add(!r&&!s?'intro-on':'intro-done');setTimeout(function(){if(!d.classList.contains('intro-done')){d.classList.remove('intro-on');d.classList.add('intro-done');dispatchEvent(new Event('dav:introdone'))}},5000)})()</script>"""
INTRO_BODY = """<div class="intro" aria-hidden="true"><div class="intro__bg"></div><div class="intro__mark"><img src="img/dav-wordmark.png" alt="" width="1212" height="167"><span class="intro__bar"><i></i></span></div></div>"""

MOMENT_HEAD = """<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>
<link rel="modulepreload" href="assets/moments/moments.js">
<link rel="modulepreload" href="assets/moments/lib.js">
<link rel="modulepreload" href="assets/moments/letters-assemble/moment.js">"""


def nav(cur):
    items = []
    for href, word in NAV:
        cur_attr = ' aria-current="page"' if href == cur else ''
        if word == "Projects":
            items.append(f"""      <div class="nav__item">
        <a class="nav__link" href="projects.html"{cur_attr}>Projects <svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
        <div class="nav__menu">
          <div class="wrap grid">
            <div class="menu-col span-3"><p class="t-label">For course planning</p>
              <a href="projects.html#grading">Grading Stats Report<span>Four years of grades, 1,000+ courses</span></a>
              <a href="projects.html#recommender">Course Recommender<span>Electives that fit your interests</span></a></div>
            <div class="menu-col span-3"><p class="t-label">For exchange and research</p>
              <a href="projects.html#semex">Semester Exchange Portal<span>1,980+ course mappings abroad</span></a>
              <a href="projects.html#research">Research@IITB Dashboard<span>Find a guide in plain words</span></a></div>
            <div class="menu-col span-3"><p class="t-label">Learn with us</p>
              <a href="resources.html">Guides and booklets<span>ML booklet, visual guides</span></a>
              <a href="about.html#domains">What we work on<span>Seven domains, one team</span></a></div>
          </div>
        </div>
      </div>""")
        else:
            items.append(f'      <div class="nav__item"><a class="nav__link" href="{href}"{cur_attr}>{word}</a></div>')
    return f"""<header class="nav">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    <a class="nav__logo" href="index.html" aria-label="DAV Team, home"><img src="img/dav-wordmark.png" alt="DAV Team" width="131" height="18"></a>
    <nav class="nav__links" aria-label="Main">
{chr(10).join(items)}
    </nav>
    <div class="nav__actions">
      <a class="btn btn--primary" href="projects.html">{PRIMARY}</a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu">
      <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>
"""


def footer(close_h, close_p, href="projects.html", label=PRIMARY):
    return f"""<footer class="footer closing footer--dark" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta close--type">
      <div class="section-head--split">
        <div><h2 id="close-h">{close_h}</h2><p class="t-lead">{close_p}</p></div>
        <a class="btn btn--primary" href="{href}">{label}{ARROW}</a>
      </div>
    </div>
    <div class="closing__links">
      <div class="grid">
        <div class="span-4 stack-4">
          <p class="footer__lede">The Data Analytics and Visualization Team of the Undergraduate Academic Council, IIT Bombay.</p>
        </div>
        <div class="span-2 footer__col"><h3>Team</h3><ul><li><a href="about.html">About</a></li><li><a href="team.html">People</a></li><li><a href="events.html">Events</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Projects</h3><ul><li><a href="projects.html#grading">Grading stats</a></li><li><a href="projects.html#recommender">Recommender</a></li><li><a href="projects.html#semex">Exchange portal</a></li><li><a href="projects.html#research">Research</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Learn</h3><ul><li><a href="resources.html">Guides</a></li><li><a href="{LINKTREE}">Linktree</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Contact</h3><ul><li><a href="mailto:{EMAIL}">Email us</a></li><li><a href="{IG}">Instagram</a></li><li><a href="{LI}">LinkedIn</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; 2026 DAV Team, UGAC, IIT Bombay</span>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
  </div>
</footer>
"""

SCRIPTS = """<script type="module" src="assets/system.js"></script>
<script type="module" src="assets/motion/motion.js"></script>
<script type="module" src="assets/layout/layout.js"></script>
<script type="module" src="assets/diagrams/mount.js"></script>
<script defer src="js/intro.js"></script>
<script defer src="js/intro-fx.js"></script>
<script defer src="js/mesh.js"></script>
<script defer src="js/fx.js"></script>
<script defer src="js/banner.js"></script>
</body>
</html>
"""


def page(fname, title, desc, ogdesc, body, close, cur=None, moment=False, css="", intro=False):
    html = HEAD.format(title=title, desc=desc, ogdesc=ogdesc,
                       moment_head=MOMENT_HEAD if moment else "", page_css=css,
                       intro_head=INTRO_HEAD if intro else "<script>document.documentElement.classList.add('intro-done')</script>",
                       intro_body=INTRO_BODY if intro else "")
    html += nav(cur) + '\n<main id="top">\n' + body + '\n</main>\n\n' + footer(*close) + SCRIPTS
    for f in ("css/site.css", "js/intro.js", "js/intro-fx.js", "js/mesh.js", "js/fx.js", "js/banner.js"):
        html = html.replace(f'"{f}"', f'"{f}?v={_v(f)}"')
    (ROOT / fname).write_text(html)


# ---------- small visuals ----------

def grading_chart(w=520, h=260, seed=4, n=26):
    r = random.Random(seed)
    bw = w / n
    bars, pts = [], []
    for i in range(n):
        v = .32 + .45 * (math.sin(i / 3.2) * .5 + .5) + r.random() * .2
        bh = v * (h - 30)
        x = i * bw + bw * .18
        bars.append(f'<rect x="{x:.1f}" y="{h - bh:.1f}" width="{bw * .64:.1f}" height="{bh:.1f}" rx="2" fill="url(#gb)"/>')
        lv = .45 + .25 * math.sin(i / 2.1 + 1) + r.random() * .08
        pts.append((i * bw + bw / 2, h - lv * (h - 30)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#3fd3d0"/>' for x, y in pts[::5])
    trend = f'M0,{h * .72:.0f} C{w * .3:.0f},{h * .62:.0f} {w * .55:.0f},{h * .5:.0f} {w},{h * .18:.0f}'
    return f"""<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">
  <defs><linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fa3a3" stop-opacity=".85"/><stop offset="1" stop-color="#8fa3a3" stop-opacity=".08"/></linearGradient></defs>
  {''.join(bars)}
  <path d="{trend}" fill="none" stroke="#5fe3e0" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>
  <path d="{d}" fill="none" stroke="#3fd3d0" stroke-width="2.5" stroke-linejoin="round"/>{dots}
</svg>"""


def lorenz(w=300, h=200):
    pts = []
    for i in range(41):
        x = i / 40
        y = x ** 2.7
        pts.append((x * w, h - y * h))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    fill = d + f" L{w},{h} L0,{h} Z"
    return f"""<svg viewBox="-2 -2 {w + 4} {h + 4}" aria-hidden="true">
  <path d="M0,{h} L{w},0" stroke="#566060" stroke-width="1.2" stroke-dasharray="4 5" fill="none"/>
  <path d="{fill}" fill="rgb(63 211 208 / .12)"/>
  <path d="{d}" stroke="#3fd3d0" stroke-width="2.5" fill="none"/>
  <path d="M0,0 V{h} H{w}" stroke="#2b3536" stroke-width="1.2" fill="none"/>
</svg>"""


def pane_grading():
    return f"""<div class="pane"><h5><span>Grade spread, CS electives, 4 years</span><b>CBS top 30</b></h5><div class="chart">{grading_chart()}</div></div>"""


def pane_recommender():
    return f"""<div class="pane"><h5><span>Checking DS 203 for you</span><b>Eligible</b></h5>
  <div class="row"><span class="ok">{CHECK}</span>Prerequisites met<b>2 of 2</b></div>
  <div class="row"><span class="ok">{CHECK}</span>No slot clash<b>Slot 4</b></div>
  <div class="row"><span class="ok">{CHECK}</span>Counts toward your minor<b>Yes</b></div>
  <div class="row"><span class="ok">{CHECK}</span>Picked by students with your interests<b>Often</b></div></div>"""


def pane_semex():
    return """<div class="pane"><h5><span>Course equivalents</span><b>41 universities</b></h5>
  <div class="crumbs"><span class="on">Country</span><span class="on">University</span><span>Course code</span></div>
  <div class="map"><span>Machine Learning</span><i>&rarr;</i><span>CS 419</span></div>
  <div class="map"><span>Linear Algebra</span><i>&rarr;</i><span>MA 106</span></div>
  <div class="map"><span>Data Structures</span><i>&rarr;</i><span>CS 213</span></div></div>"""


def pane_research():
    return f"""<div class="pane"><div class="field-s">graph learning for traffic data</div>
  <h5><span>Citation share across 640 faculty</span><b>Lorenz curve</b></h5><div class="chart">{lorenz()}</div></div>"""


def tool_card(h3, p, pane, span="span-6", seed=1, href=None):
    tag, attr = ("a", f' href="{href}"') if href else ("article", "")
    return f"""        <{tag} class="card card--row card--open {span}"{attr}>
          <h3>{h3}</h3>
          <p>{p}</p>
          <div class="panel" data-mesh=".5" data-mesh-bias="edges"><div class="viz" role="img" aria-label="{h3}">{pane}</div></div>
        </{tag}>"""


# ---------- HOME ----------
home_css = """
#tools .panel { --p-h: 260px; }
@media (min-width: 640px) and (max-width: 1023px) {
  #tools .grid > .card { grid-column: 1 / -1; display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); column-gap: var(--s-6); grid-auto-rows: min-content; align-content: start; }
  #tools .card > :not(.panel) { grid-column: 1; }
  #tools .card > .panel { grid-column: 2; grid-row: 1 / span 3; --p-h: 390px; margin: 0; border-radius: var(--r-lg); }
}
@media (max-width: 639px) { #tools .panel { --p-h: 168px; } }
#how .panel { --p-h: 420px; background: #0f1415; border-radius: var(--r-lg); }
"""

home = f"""  <section class="hero hero--centred" aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text">
      <div class="hero__c">
        <a class="pill" href="projects.html#grading"><span>Grading Stats Report 3.0</span><span class="muted">1,000+ courses, four years</span></a>
        <h1 id="hero-h" class="hero-mark"><img src="img/dav-wordmark.png" alt="DAV Team" width="1212" height="167"><span class="hero-mark__sub">Data Analytics and Visualization &middot; data tools for IIT Bombay students</span></h1>
        <p class="hero__lead">UGAC&rsquo;s analytics team. We turn scattered institute data into reports, dashboards and AI tools that 5,000+ students use every semester.</p>
        <div class="btn-row"><a class="btn btn--primary" href="projects.html">{PRIMARY}</a><a class="btn btn--secondary" href="team.html">Meet the team</a></div>
      </div>
      <div class="hero__window" data-mesh="1.1" data-mesh-bias="edges" role="img" aria-label="The Course Recommender checking a student's interests against prerequisites and slots, then suggesting electives">
        <div class="ly-piece d-win" aria-hidden="true">
          <div class="d-win__bar"><span class="d-win__dots"><i></i><i></i><i></i></span><span><b>Course Recommender</b> &middot; Autumn registration</span><span class="sp"></span><span>600+ courses</span></div>
          <div class="d-win__body">
            <div class="d-side">
              <h5>Your interests</h5>
              <div class="chips"><span>Machine learning</span><span>Finance</span><span>Optimisation</span></div>
              <h5>Checked for you</h5>
              <div class="meta"><span>Prerequisites<b>Done</b></span><span>Slot clashes<b>None</b></span><span>Degree rules<b>Met</b></span></div>
            </div>
            <div class="d-chat" data-ly-steps="900">
              <div class="d-msg d-msg--me">I like ML and finance. Which electives fit my slots this semester?</div>
              <div class="d-tool" data-step>Checking prerequisites, slot clashes and degree requirements</div>
              <div class="d-msg d-msg--bot" data-step>Three fit: <b>DS 203</b>, <b>CS 419</b> and an optimisation elective in slot 4. Students with your interests picked these most often.<small>From past registrations</small></div>
              <div class="acts" data-step><span>Add to plan</span><span>See grading trends</span></div>
            </div>
          </div>
        </div>
      </div>
    </div></div>
  </section>

  <section class="section g2" id="tools" aria-labelledby="tools-h">
    <div class="wrap">
      <div class="group">
        <div class="section-head">
          <h2 id="tools-h">Four tools students open before registration. <span class="muted">Each one built and kept up by DAV analysts.</span></h2>
        </div>
        <div class="grid">
{tool_card("Grading report for 1,000+ courses", "The Grading Stats Report 3.0: four years of grades by course, and four years of grades by course and the top 30 electives ranked by CPI Booster Score.", pane_grading(), href="projects.html#grading")}
{tool_card("Elective recommender", "The Course Recommender finds electives that fit your interests. It checks prerequisites, slots and degree rules before it suggests anything from 600+ courses.", pane_recommender(), href="projects.html#recommender")}
        </div>
      </div>
      <div class="grid">
{tool_card("Exchange course mappings", "The Semester Exchange Portal shows what transfers before you apply: it maps 1,980+ courses across 41 universities in 22 countries.", pane_semex(), href="projects.html#semex")}
{tool_card("Research dashboard and guide search", "Research@IITB finds a guide from plain words. It matches your interests to 640 faculty profiles and brings 31 research sections into one dashboard.", pane_research(), href="projects.html#research")}
      </div>
    </div>
  </section>

  <section class="section" id="statement" data-moment="letters-assemble" aria-labelledby="statement-h">
    <div class="wrap">
      <h2 class="mo-la__type" id="statement-h">From raw data to answers</h2>
      <p class="mo-la__sub">Grades, courses, exchange records and research output sit in a dozen places. We clean them, join them and give them back as something a student can read in a minute.</p>
    </div>
  </section>

  <section class="section" id="how" aria-labelledby="how-h">
    <div class="wrap">
      <div class="section-head"><h2 id="how-h">How a DAV project runs. <span class="muted">Institute data in, tools students use out.</span></h2></div>
      <div class="grid grid--top">
        <div class="span-5 stack-5">
          <p class="t-lead">Since 2018 we have worked in tandem with the Analytics Club as UGAC&rsquo;s data team. Every project starts with a question students keep asking and ends with a tool they can open.</p>
          <p>Along the way our analysts get real practice in data analytics, machine learning and retrieval-augmented generation, outside the classroom.</p>
          <p><a class="link" href="about.html">Read how we started</a></p>
        </div>
        <div class="span-7 start-6">
          <div class="panel" data-dg-still><div class="dg" data-diagram='{{"layout":"lanes","alt":"Institute data goes into the DAV pipeline, which feeds the Grading Stats Report, the Course Recommender and the Research dashboard.","input":{{"label":"Data","icon":"ui:database","sub":"Grades, courses, research"}},"core":{{"label":"DAV pipeline","icon":"ui:cpu"}},"lanes":[{{"label":"Grades","icon":"ui:chart-column","done":true,"sub":"Report 3.0"}},{{"label":"Courses","icon":"ui:brain","done":true,"sub":"600+ courses"}},{{"label":"Research","icon":"ui:search","done":true,"sub":"640 profiles"}}]}}'></div></div>
        </div>
      </div>
    </div>
  </section>
"""
page("index.html", "DAV Team: data tools for IIT Bombay students",
     "UGAC's Data Analytics and Visualization Team builds grading reports, a course recommender, an exchange portal and a research dashboard for IIT Bombay.",
     "Grading stats, course recommendations, exchange mappings and research search, built by IIT Bombay's DAV Team.",
     home, ("Explore our tools", "Free for every IIT Bombay student, built by students."), moment=True, css=home_css, intro=True)



# ---------- team cards (About #team and Team #people) ----------
TEAM_HEADS = [("Rakshana Sundaram", "https://www.linkedin.com/in/rakshana-sundaram05"),
              ("Shrestha Khatri", "https://www.linkedin.com/in/shrestha-khatri-57a887315")]
TEAM_ANALYSTS = [("Aryan Chauhan", "https://www.linkedin.com/in/aryan-chauhan-571776az/"),
                 ("Ayush Deshmukh", "https://www.linkedin.com/in/ayush-deshmukh-bb6a8a379/"),
                 ("Vedant Iyengar", "https://www.linkedin.com/in/vedant-iyengar-046781397/"),
                 ("Harsh Prajapat", "https://www.linkedin.com/in/harsh-prajapat-a39341386/"),
                 ("Ummehani Chakkiwala", "https://www.linkedin.com/in/ummehani-chakkiwala-502b1136b/"),
                 ("Vishakha Arekar", "https://www.linkedin.com/in/vishakha-arekar-8b5a53372/"),
                 ("Zubair Al-Mamoon", "https://www.linkedin.com/in/zubair-al-mamoon-493353367/")]
ICON_IN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.1c0-1.22-.02-2.79-1.7-2.79-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4.5" width="19" height="15" rx="2.5"/><path d="m3 7 9 6 9-6"/></svg>'


def mate(name, role, url):
    first = name.split()[0]
    slug = first.lower()
    ini = "".join(w[0] for w in name.replace("-", " ").split()[:2])
    return f"""          <article class="mate">
            <span class="mate__face" data-ini="{ini}"><img src="img/team/{slug}.jpg" alt="{name}" loading="lazy" width="480" height="480" onerror="this.remove()"></span>
            <h3 class="mate__name">{name}</h3>
            <p class="mate__role">{role}</p>
            <div class="mate__links"><a href="{url}" target="_blank" rel="noopener" aria-label="{name} on LinkedIn">{ICON_IN}</a><a href="mailto:{EMAIL}?subject=For%20{first}" aria-label="Email {first} through the team inbox">{ICON_MAIL}</a></div>
          </article>
"""


def team_block():
    return f"""      <p class="mates__label t-label">Team heads</p>
      <div class="mates mates--heads">
{''.join(mate(n, "Head", u) for n, u in TEAM_HEADS)}      </div>
      <p class="mates__label t-label">Team members</p>
      <div class="mates">
{''.join(mate(n, "Data Analyst", u) for n, u in TEAM_ANALYSTS)}      </div>
"""


# ---------- ABOUT ----------
DOMAINS = ["Data analytics", "Data visualization", "Machine learning and deep learning", "Web scraping and data collection",
           "Data engineering and pipelines", "AI and LLM integration", "Information retrieval and search"]
about_css = """
#story .frame--banner { height: 100%; aspect-ratio: auto; min-height: 360px; }
#domains .panel { --p-h: 460px; background: #0f1415; border-radius: var(--r-lg); }
@media (max-width: 1023px) { #domains .panel { --p-h: 340px; } }
"""
hub = '{"layout":"hub","alt":"The DAV Team at the centre of its seven domains.","center":{"label":"DAV Team","icon":"ui:layers"},"spokes":[' + ",".join(
    f'{{"label":"{l}","icon":"{i}"}}' for l, i in [("Analytics", "ui:chart-column"), ("Visualization", "ui:monitor"), ("ML and DL", "ui:brain"),
                                                  ("Scraping", "ui:globe"), ("Pipelines", "ui:server"), ("LLMs", "ui:bot"), ("Search", "ui:search")]) + "]}"
about = f"""  <section class="hero hero--statement" data-enter data-mesh="1" aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <div>
        <a class="pill" href="#story"><span>Since 2018</span><span class="muted">An academic division of UGAC</span></a>
        <h1 id="hero-h">UGAC&rsquo;s analytics team, turning institute data into decisions</h1>
        <p class="hero__lead">We analyse IIT Bombay&rsquo;s academic, administrative and campus data so students can choose with confidence and the administration can set policy on evidence.</p>
        <div class="btn-row"><a class="btn btn--primary" href="projects.html">{PRIMARY}</a><a class="btn btn--secondary" href="team.html">Meet the team</a></div>
      </div>
      <dl class="hero__facts">
        <div><dt>Founded</dt><dd>2018</dd></div>
        <div><dt>Part of</dt><dd>UGAC, IIT Bombay</dd></div>
        <div><dt>Works with</dt><dd>The Analytics Club</dd></div>
        <div><dt>Students reached</dt><dd>5,000+</dd></div>
      </dl>
    </div></div>
  </section>

  <section class="section" id="team" aria-labelledby="team-h">
    <div class="wrap">
      <div class="who-we">
        <p class="t-label who-we__label">Who we are</p>
        <h2 id="team-h">About the <span class="accent">DAV Team</span></h2>
        <p class="who-we__text">We are the <strong>Data Analytics and Visualization (DAV) Team</strong>, a part of the Undergraduate Academic Council (UGAC) at IIT Bombay. Since its inception in 2018, the DAV Team is an interdisciplinary group dedicated to helping students make better academic decisions. We build tools, dashboards and reports that make information about courses, grading trends, semester planning and other academic opportunities easier to understand and use. We also work with academic and institute bodies to analyse institutional data and develop solutions that benefit the student community. At the same time, the team offers students the opportunity to work on real-world data science projects, learn practical skills, and create resources that make a meaningful difference to campus life.</p>
      </div>
{team_block()}    </div>
  </section>

  <section class="section" id="story" aria-labelledby="story-h">
    <div class="wrap">
      <div class="section-head"><h2 id="story-h">Why DAV exists. <span class="muted">A training ground that ships real tools.</span></h2></div>
      <div class="grid grid--top">
        <div class="span-5 stack-5">
          <p class="t-lead">The team was set up to put IIT Bombay&rsquo;s data to work: course selection, semester planning and grading trends, answered with numbers instead of hearsay.</p>
          <p>Our mission is to give the student community insight it can act on, and to give our own analysts rigorous, hands-on experience in data analytics, machine learning and RAG, so they leave ready for data work anywhere.</p>
        </div>
        <div class="span-7 start-6 frame--banner" data-live-banner><img src="img/banner.jpg" alt="The DAV Team banner: the wordmark over a cyan network mesh and a bar and line chart" loading="lazy" width="1920" height="1080"></div>
      </div>
    </div>
  </section>

  <section class="section ground-surface" id="domains" aria-labelledby="domains-h">
    <div class="wrap">
      <div class="section-head"><h2 id="domains-h">What we work on. <span class="muted">Seven domains, one team.</span></h2></div>
      <div class="grid grid--top">
        <ul class="domain-list span-5">
{''.join(f'          <li><span aria-hidden="true"></span>{d}</li>{chr(10)}' for d in DOMAINS)}        </ul>
        <div class="span-7 start-6"><div class="panel" data-dg-still><div class="dg" data-diagram='{hub}'></div></div></div>
      </div>
    </div>
  </section>
"""
page("about.html", "About the DAV Team: UGAC's data analytics division at IIT Bombay",
     "How the Data Analytics and Visualization Team started in 2018, what it works on and why it trains analysts on real institute data.",
     "The story, mission and seven domains of IIT Bombay's DAV Team.",
     about, ("See what we have built", "Four tools, all open to IIT Bombay students."), cur="about.html", css=about_css)


# ---------- PROJECTS ----------
proj_css = """
.proj .panel { --p-h: 440px; border-radius: var(--r-lg); background: #0f1415; }
.proj .pane { width: min(100%, 520px); font-size: 14px; }
.proj .pane .chart { height: 200px; }
@media (max-width: 1023px) { .proj .panel { --p-h: 340px; } }
@media (max-width: 639px) { .proj .panel { --p-h: 300px; } .proj .pane .chart { height: 140px; } }
.facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-5); margin: 0; }
.facts div { border-top: 1px solid rgb(255 255 255 / .1); padding-top: var(--s-3); }
.facts dt { font-size: 13px; color: var(--muted); } .facts dd { margin: 4px 0 0; font: var(--display-weight) 24px/1.2 var(--font-display); letter-spacing: -0.02em; }
"""


def proj(id_, h2, muted, lead, body, facts, pane, ground=""):
    fx = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)
    return f"""  <section class="section proj{ground}" id="{id_}" aria-labelledby="{id_}-h">
    <div class="wrap">
      <div class="section-head"><h2 id="{id_}-h">{h2} <span class="muted">{muted}</span></h2></div>
      <div class="grid grid--top">
        <div class="span-5 stack-5">
          <p class="t-lead">{lead}</p>
          <p>{body}</p>
          <dl class="facts">{fx}</dl>
        </div>
        <div class="span-7 start-6"><div class="panel" data-mesh=".6" data-mesh-bias="edges"><div class="viz" role="img" aria-label="{h2}">{pane}</div></div></div>
      </div>
    </div>
  </section>
"""


projects = f"""  <section class="hero hero--statement" data-enter data-mesh="1" aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <div>
        <a class="pill" href="#grading"><span>New</span><span class="muted">Grading Stats Report 3.0</span></a>
        <h1 id="hero-h">Four tools built on IIT Bombay&rsquo;s own data</h1>
        <p class="hero__lead">Reports, dashboards and AI search for the decisions students make every semester: which course, which elective, which exchange, which guide.</p>
        <div class="btn-row"><a class="btn btn--primary" href="#grading">See the grading report</a><a class="btn btn--secondary" href="#research">Search for a guide</a></div>
      </div>
      <dl class="hero__facts">
        <div><dt>Courses graded</dt><dd>1,000+</dd></div>
        <div><dt>Course mappings</dt><dd>1,980+</dd></div>
        <div><dt>Faculty profiles</dt><dd>640</dd></div>
        <div><dt>Students served</dt><dd>5,000+</dd></div>
      </dl>
    </div></div>
  </section>
{proj("grading", "Grading Stats Report 3.0.", "Four years of grades before you register.",
      "A complete four-year picture of grading across 1,000+ courses, so you can pick electives and minors before registration opens.",
      "See how grades vary within your department, Autumn against Spring, and how consistent each course is. It tracks how grading shifts from second year to third, and the CPI Booster Score ranks the top 30 electives by recent trends, popularity and consistency.",
      [("Courses", "1,000+"), ("Years", "4"), ("Ranked electives", "Top 30")], pane_grading())}
{proj("recommender", "Course Recommender.", "Electives that fit your interests and your timetable.",
      "Personal picks from 600+ courses for 5,000+ students, based on what interests you.",
      "Before it suggests anything, the eligibility engine checks prerequisites, slot clashes and degree requirements. It learns from how students with similar interests chose over the years, and a semantic cache answers at once.",
      [("Courses", "600+"), ("Students", "5,000+"), ("Checks", "3 rules")], pane_recommender(), " ground-surface")}
{proj("semex", "Semester Exchange Portal.", "Know what transfers before you apply.",
      "One place to plan a semester abroad: 1,980+ course equivalency mappings across 41 universities in 22 countries.",
      "Cascading filters narrow the list by country and university, and course-code autocomplete finds a specific course without guesswork.",
      [("Mappings", "1,980+"), ("Universities", "41"), ("Countries", "22")], pane_semex())}
{proj("research", "Research@IITB Dashboard.", "The institute&rsquo;s research in one place.",
      "31 live sections on citations, h-index, QS and NIRF rankings, funding and Lorenz curves.",
      "Describe your interests in plain language and the professor search matches you with the most relevant of 640 faculty profiles. It blends keyword precision with meaning-based search, so different wording never hides the right guide.",
      [("Sections", "31"), ("Faculty", "640"), ("Search", "Hybrid")], pane_research(), " ground-surface")}
"""
page("projects.html", "DAV Team projects: grading stats, course recommender, exchange portal and research dashboard",
     "Four tools from IIT Bombay's DAV Team: the Grading Stats Report 3.0, the Course Recommender, the Semester Exchange Portal and Research@IITB.",
     "What each DAV tool does and the numbers behind it.",
     projects, ("Questions about a tool?", "Write to the team heads and we reply within the week.", f"mailto:{EMAIL}", "Email the team"),
     cur="projects.html", css=proj_css)


# ---------- EVENTS ----------
events_css = """
#upcoming .grid > * { min-height: 320px; }
"""
events = f"""  <section class="hero hero--statement" data-enter data-mesh="1" aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <div>
        <h1 id="hero-h">Data and ML workshops at IIT Bombay, run by DAV</h1>
        <p class="hero__lead">Sessions on data analytics, machine learning and visualization, and launches of the reports students use at registration. Dates go up here and on our Instagram first.</p>
        <div class="btn-row"><a class="btn btn--primary" href="{IG}">Follow us on Instagram</a><a class="btn btn--secondary" href="#upcoming">See what is planned</a></div>
      </div>
    </div></div>
  </section>

  <section class="section" id="upcoming" aria-labelledby="upcoming-h">
    <div class="wrap">
      <div class="section-head"><h2 id="upcoming-h">Upcoming and past events. <span class="muted">Registration links appear here when they open.</span></h2></div>
      <div class="grid">
        <!-- client slot: upcoming events (title, date, venue, registration link) -->
        <div class="empty span-6"><p class="t-label">Upcoming</p><h3>No dates announced yet</h3><p>The next workshop and report launch will be listed here with the date, the venue and a link to register.</p><p><a class="link" href="{IG}">Get updates on Instagram</a></p></div>
        <!-- client slot: past events (summary, impact numbers, photo gallery) -->
        <div class="empty span-6"><p class="t-label">Past</p><h3>Recaps coming soon</h3><p>Summaries of past sessions, with numbers and photographs, will go here. Meanwhile our posts carry the highlights.</p><p><a class="link" href="{LI}">See our LinkedIn posts</a></p></div>
      </div>
    </div>
  </section>
"""
page("events.html", "DAV Team events: workshops and launches at IIT Bombay",
     "Upcoming and past events of IIT Bombay's Data Analytics and Visualization Team, with dates and registration links.",
     "Workshops, sessions and report launches from the DAV Team.",
     events, ("Want a session on data?", "Write to us with a topic and we will plan it.", f"mailto:{EMAIL}", "Email the team"),
     cur="events.html", css=events_css)


# ---------- RESOURCES ----------
GUIDES = [
    ("ML Booklet", "http://drive.google.com/file/d/1rEsco0A8ZsovNYR5LxopJRcmMgCn2i0G/view", "Booklet, PDF"),
    ("A visual guide to classical and deep learning, part 1", "https://www.instagram.com/p/Da444D9DO4W/", "Carousel"),
    ("A visual guide to classical and deep learning, part 2", "https://www.instagram.com/p/Da-JnfojIu4/", "Carousel"),
    ("A visual guide to classical and deep learning, part 3", "https://www.instagram.com/p/DbH3np2GfgI/", "Carousel"),
    ("Context engineering", "https://www.instagram.com/p/DdvSa1cjGF_/", "Carousel"),
    ("AI use cases in F1", "https://www.instagram.com/p/DcYl1ufjHGy/", "Carousel"),
    ("Recent advancements in AI", "https://www.instagram.com/p/DLZiN3RBaEQ/", "Carousel"),
    ("Break the bias", "https://www.instagram.com/p/DLNGBb5s_0e/", "Carousel"),
    ("ChatGPT o3 and o3-mini", "https://www.instagram.com/p/DEpnLzIMjEM/", "Carousel"),
    ("Common misconceptions in data and statistics, part 1", "https://www.instagram.com/p/DDH-WzKMMV5/", "Carousel"),
    ("Common misconceptions in data and statistics, part 2", "https://www.instagram.com/p/DDRVahdvZyC/", "Carousel"),
]
res_css = """
#guides .rows > li { padding-block: 14px; }
#guides .grid > .rows { column-gap: var(--s-6); }
@media (min-width: 1024px) { #guides .rows--two { display: grid; grid-template-columns: 1fr 1fr; column-gap: var(--s-6); } }
"""
rows = "".join(f'          <li><span class="rows__name"><a class="link" href="{u}">{t}</a></span><span class="rows__value">{k}</span></li>\n' for t, u, k in GUIDES)
resources = f"""  <section class="hero hero--statement" data-enter data-mesh="1" aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <div>
        <a class="pill" href="#guides"><span>11 guides</span><span class="muted">Free to read</span></a>
        <h1 id="hero-h">Guides to data and machine learning, from DAV</h1>
        <p class="hero__lead">Our ML booklet and visual explainers on deep learning, statistics and AI, written by the analysts who build our tools.</p>
        <div class="btn-row"><a class="btn btn--primary" href="{GUIDES[0][1]}">Read the ML booklet</a><a class="btn btn--secondary" href="{LINKTREE}">Open our Linktree</a></div>
      </div>
      <dl class="hero__facts">
        <div><dt>Booklets</dt><dd>1</dd></div>
        <div><dt>Visual guides</dt><dd>10</dd></div>
        <div><dt>Topics</dt><dd>ML, AI, statistics</dd></div>
        <div><dt>Cost</dt><dd>Free</dd></div>
      </dl>
    </div></div>
  </section>

  <section class="section" id="guides" aria-labelledby="guides-h">
    <div class="wrap">
      <div class="section-head"><h2 id="guides-h">Study material. <span class="muted">Start with the booklet, then the visual guides.</span></h2></div>
      <ul class="rows rows--two guides">
{rows}      </ul>
    </div>
  </section>
"""
page("resources.html", "DAV Team resources: ML booklet and visual guides to data science",
     "Free study material from IIT Bombay's DAV Team: the ML booklet and visual guides on deep learning, AI and statistics.",
     "The DAV ML booklet and visual explainers, free to read.",
     resources, ("Want a guide on a topic?", "Tell us what to explain next.", f"mailto:{EMAIL}", "Email the team"),
     cur="resources.html", css=res_css)


# ---------- TEAM ----------
HEADS = [("Rakshana Sundaram", "Team Head", "https://www.linkedin.com/in/rakshana-sundaram05"),
         ("Shrestha Khatri", "Team Head", "https://www.linkedin.com/in/shrestha-khatri-57a887315")]
ANALYSTS = [("Aryan Chauhan", "https://www.linkedin.com/in/aryan-chauhan-571776az/"),
            ("Ayush Deshmukh", "https://www.linkedin.com/in/ayush-deshmukh-bb6a8a379/"),
            ("Vedant Iyengar", "https://www.linkedin.com/in/vedant-iyengar-046781397/"),
            ("Harsh Prajapat", "https://www.linkedin.com/in/harsh-prajapat-a39341386/"),
            ("Ummehani Chakkiwala", "https://www.linkedin.com/in/ummehani-chakkiwala-502b1136b/"),
            ("Vishakha Arekar", "https://www.linkedin.com/in/vishakha-arekar-8b5a53372/"),
            ("Zubair Al Mamoon", "https://www.linkedin.com/in/zubair-al-mamoon-493353367/")]


def person(name, role, url, span):
    ini = "".join(w[0] for w in name.split()[:2])
    slug = name.split()[0].lower()
    # client slot: drop a square photo at img/team/<slug>.jpg and swap the initials for <img src="img/team/<slug>.jpg" alt="">
    return f"""          <a class="who {span}" href="{url}" aria-label="{name}, {role}, on LinkedIn"><span class="who__face" data-photo="img/team/{slug}.jpg" aria-hidden="true">{ini}</span><span class="who__name">{name}</span><span class="who__role">{role} <span class="in">LinkedIn</span></span></a>
"""


team_css = """
#people .who { min-height: 112px; }
"""
team = f"""  <section class="hero hero--statement" data-enter data-mesh="1" aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <div>
        <h1 id="hero-h">The nine data analysts behind DAV&rsquo;s tools</h1>
        <p class="hero__lead">Two team heads and seven data analysts build and run every DAV tool. Write to us about a project, a collaboration or a question your data could answer.</p>
        <div class="btn-row"><a class="btn btn--primary" href="mailto:{EMAIL}">Email the team</a><a class="btn btn--secondary" href="#people">Meet the analysts</a></div>
      </div>
      <dl class="hero__facts">
        <div><dt>Team heads</dt><dd>2</dd></div>
        <div><dt>Data analysts</dt><dd>7</dd></div>
        <div><dt>Council</dt><dd>UGAC</dd></div>
        <div><dt>Campus</dt><dd>IIT Bombay, Powai</dd></div>
      </dl>
    </div></div>
  </section>

  <section class="section" id="people" aria-labelledby="people-h">
    <div class="wrap">
      <div class="section-head"><h2 id="people-h">Team heads and analysts. <span class="muted">Two heads, seven data analysts.</span></h2></div>
{team_block()}    </div>
  </section>

  <section class="section ground-surface" id="reach" aria-labelledby="reach-h">
    <div class="wrap">
      <div class="section-head"><h2 id="reach-h">Reach the team. <span class="muted">Email is fastest; we post updates on Instagram and LinkedIn.</span></h2></div>
      <div class="grid grid--top">
        <div class="span-5 stack-6"><div class="contact-lines">
          <p class="t-label muted">Email</p>
          <a class="big" href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
        <div class="contact-lines">
          <p class="t-label muted">Follow</p>
          <a class="big" href="{IG}">Instagram, @dav_team.iitb</a>
          <a class="big" href="{LI}">LinkedIn, DAV Team IIT Bombay</a>
          <a class="big" href="{LINKTREE}">Linktree, every link</a>
        </div></div>
        <div class="span-7 start-6 frame--banner" data-live-banner><img src="img/banner.jpg" alt="The DAV Team banner: the wordmark over a cyan network mesh and a bar and line chart" loading="lazy" width="1920" height="1080"></div>
      </div>
    </div>
  </section>
"""
page("team.html", "DAV Team people and contact: IIT Bombay's data analysts",
     "Meet the two team heads and seven data analysts of IIT Bombay's DAV Team, and how to reach them by email, Instagram or LinkedIn.",
     "The DAV Team's heads and analysts, and how to reach them.",
     team, ("Explore our tools", "See what the team has built."), cur="team.html", css=team_css)

print("built", [p.name for p in ROOT.glob("*.html")])
