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
TOOL_URL = {
    "grading": "https://drive.google.com/file/d/1nGdo7dVN6QIMW2pw2GArBsmjbIpRNSlo/view",
    "recommender": "https://course-recommender-dav-ten.vercel.app/",
    "semex": "https://ugac.gymkhana.iitb.ac.in/dav-semex-course/",
    "research": "https://ugac.gymkhana.iitb.ac.in/Research-IITB/",
    "intern": "https://intern-copilot.vercel.app/",
}
TOOL_CTA = {"grading": "Open the Grading Stats Report 3.0", "recommender": "Open the Course Recommender 3.0",
            "semex": "Open the Semester Exchange Portal", "research": "Open the Research Impact Portal",
            "intern": "Open Intern Copilot"}
EXT = '<svg class="ext" viewBox="0 0 12 12" aria-hidden="true"><path d="M4 2.5h5.5V8M9.5 2.5 2.5 9.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SOON = '<span class="soon">Coming soon</span>'
def tool_link(key, cls="link tool-link"):
    return f'<a class="{cls}" href="{TOOL_URL[key]}" target="_blank" rel="noopener">{TOOL_CTA[key]}{EXT}</a>'
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
CHECK = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.2 5 8.5l4.5-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PRIMARY = "Explore our tools"
# theme switch: a moon shown in light mode, a sun in dark mode (css/site.css picks which)
THEME_ICONS = ('<svg class="ti-moon" viewBox="0 0 20 20" aria-hidden="true"><path d="M16.5 12.6A7 7 0 0 1 7.4 3.5a7 7 0 1 0 9.1 9.1z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>'
               '<svg class="ti-sun" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="3.6" fill="none" stroke="currentColor" stroke-width="1.6"/>'
               '<path d="M10 1.8v2.1M10 16.1v2.1M1.8 10h2.1M16.1 10h2.1M4.2 4.2l1.5 1.5M14.3 14.3l1.5 1.5M4.2 15.8l1.5-1.5M14.3 5.7l1.5-1.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>')

NAV = [("index.html", "Home"), ("projects.html", "Projects"), ("resources.html", "Resources"), ("about.html", "Our team")]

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
<meta name="theme-color" content="#fafaf9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#141412" media="(prefers-color-scheme: dark)">
<!-- <link rel="canonical" href="https://[the team's domain]/"> : add once the domain is known -->
<meta name="site-kind" content="software">
<meta name="page-type" content="software">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400..600&family=Inter+Tight:wght@400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/system.css">
<link rel="stylesheet" href="assets/ui/cards.css">
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/backgrounds/backgrounds.css">
<link rel="stylesheet" href="assets/layout/layout.css">
<link rel="stylesheet" href="assets/icons/icon.css">
<style>
/* palette 10, monochrome: one ink on one ground, in a light and a dark theme.
   Light is the default; dark follows the visitor's system setting unless they pick one (js/theme.js). */
:root {{
  color-scheme: light;
  --p-bg: #fafaf9; --p-surface: #f5f5f4; --p-ink: #1c1917; --p-muted: #57534e;
  --p-accent: #1c1917; --p-accent-ink: #fafaf9; --p-action: #1c1917; --p-action-ink: #fafaf9;
  --p-inv-bg: #1c1917; --p-inv-surface: #292524; --p-inv-ink: #f5f5f4; --p-inv-muted: #a8a29e;
  --p-inv-accent: #f5f5f4; --p-inv-accent-ink: #1c1917; --p-inv-action: #f5f5f4; --p-inv-action-ink: #1c1917;
  --dav-card: #ffffff; --dav-line: #e7e5e4; --dav-grid: #efeeec; --mesh-rgb: 28 25 23;
  --font-display: "Newsreader", Georgia, serif;
  --font-text: "Inter Tight", system-ui, sans-serif;
  --font-mono: "Inter Tight", system-ui, sans-serif;   /* one text face everywhere: no monospace */
  --display-weight: 500;
  --display-tracking: -0.02em;
  --display-tracking-xl: -0.03em;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  color-scheme: dark;
  --p-bg: #141412; --p-surface: #1c1c1a; --p-ink: #f5f5f4; --p-muted: #a8a29e;
  --p-accent: #f5f5f4; --p-accent-ink: #141412; --p-action: #f5f5f4; --p-action-ink: #141412;
  --p-inv-bg: #f5f5f4; --p-inv-surface: #e7e5e4; --p-inv-ink: #1c1917; --p-inv-muted: #57534e;
  --p-inv-accent: #1c1917; --p-inv-accent-ink: #f5f5f4; --p-inv-action: #1c1917; --p-inv-action-ink: #f5f5f4;
  --dav-card: #1c1c1a; --dav-line: #2e2e2b; --dav-grid: #1d1d1b; --mesh-rgb: 245 245 244;
}} }}
:root[data-theme="dark"] {{
  color-scheme: dark;
  --p-bg: #141412; --p-surface: #1c1c1a; --p-ink: #f5f5f4; --p-muted: #a8a29e;
  --p-accent: #f5f5f4; --p-accent-ink: #141412; --p-action: #f5f5f4; --p-action-ink: #141412;
  --p-inv-bg: #f5f5f4; --p-inv-surface: #e7e5e4; --p-inv-ink: #1c1917; --p-inv-muted: #57534e;
  --p-inv-accent: #1c1917; --p-inv-accent-ink: #f5f5f4; --p-inv-action: #1c1917; --p-inv-action-ink: #f5f5f4;
  --dav-card: #1c1c1a; --dav-line: #2e2e2b; --dav-grid: #1d1d1b; --mesh-rgb: 245 245 244;
}}
</style>
<script>try{{var t=localStorage.getItem('dav-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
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
d.classList.add(!r&&!s?'intro-on':'intro-done');setTimeout(function(){if(!d.classList.contains('intro-done')){d.classList.remove('intro-on');d.classList.add('intro-done');dispatchEvent(new Event('dav:introdone'))}},6500)})()</script>"""
INTRO_BODY = """<div class="intro" aria-hidden="true"><div class="intro__bg"></div><div class="intro__mark"><svg class="intro__logo" viewBox="0 0 198.74 240.5" aria-hidden="true"><defs><clipPath id="il-clip"><path transform="translate(-5.43,-5.48)" d="M 69.014543,244.66739 C 50.705071,242.29245 34.430687,235.80724 15.962022,223.52641 8.3082007,218.43693 5.4296385,215.60183 5.4296385,213.15279 c 0,-7.0658 46.5851135,-76.97896 51.7904315,-77.72509 2.058326,-0.29488 6.526092,3.06244 13.687491,10.28586 9.056052,9.13454 10.486838,11.30153 9.653696,14.62089 -1.03617,4.12856 -4.869444,8.74797 -7.259146,8.74797 -0.786603,0 -4.123543,-2.43333 -7.415465,-5.40735 -3.29192,-2.97411 -6.352201,-5.40742 -6.800593,-5.40742 -0.804414,0 -28.374194,42.4365 -31.779629,48.91651 -1.589845,3.02521 -1.099585,3.7245 5.198137,7.41526 19.237557,11.27389 43.603529,16.33989 64.518231,13.4141 38.018948,-5.31861 66.172668,-25.72344 82.451528,-59.75794 14.15877,-29.602 12.45204,-66.42754 -4.47266,-96.505742 C 172.37196,67.076299 164.60172,57.669552 157.73449,50.84583 142.6273,35.834358 126.23554,27.008253 105.96153,22.96879 93.496307,20.485139 89.663266,20.46482 60.275792,22.727058 54.380688,23.180766 53.295935,18.547329 57.920718,12.667818 62.384979,6.9924428 74.41892,4.7706253 95.768875,5.6798446 116.01317,6.5420022 127.66348,10.03643 143.94323,20.129424 c 33.41226,20.714765 54.71515,53.805361 59.45189,92.349006 4.09708,33.33894 -8.17359,68.47222 -33.06782,94.67941 -18.76698,19.75672 -41.82316,32.37925 -67.56502,36.98973 -12.848337,2.30119 -19.254958,2.39991 -33.747737,0.52027 z M 90.497222,188.37736 C 79.115467,177.38919 77.94009,174.57841 82.082961,168.25558 c 3.177529,-4.84954 6.818869,-4.83219 11.409551,0.0526 1.995672,2.12431 4.132011,3.86243 4.747405,3.86243 0.924875,0 36.604563,-56.45376 38.253983,-60.52678 0.2832,-0.69941 -1.45485,-1.32055 -3.86242,-1.38027 -11.69567,-0.29021 -10.71229,-2.1036 6.61222,-12.193473 9.25085,-5.387742 18.46778,-10.868204 20.48207,-12.178745 l 3.66237,-2.382938 -0.89807,7.638282 c -0.494,4.201044 -1.34379,15.169214 -1.88854,24.373684 l -0.99039,16.73539 -3.87216,-5.69843 c -3.18716,-4.6903 -4.20762,-5.32777 -5.76821,-3.60327 -1.04284,1.15236 -11.49207,17.73791 -23.2205,36.85684 -11.72848,19.1189 -22.22881,35.73704 -23.33412,36.92923 -1.69634,1.82977 -3.709771,0.52611 -12.918928,-8.36451 z"/></clipPath></defs><g clip-path="url(#il-clip)" fill="none" stroke="currentColor" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"><path class="il-s il-arc" pathLength="1" d="M54.3,12.9 L58.4,11.1 L65.6,9.1 L77.9,7.8 L92.2,7.9 L99.8,8.7 L107.7,10.3 L118.1,13.5 L131.4,19.7 L143.5,27.4 L154.0,36.2 L165.2,47.9 L174.1,59.8 L181.1,73.1 L186.0,86.7 L189.4,101.4 L191.0,119.4 L190.2,131.8 L188.4,142.9 L185.2,154.4 L180.5,166.1 L173.9,178.1 L164.0,191.8 L153.8,202.3 L142.9,211.1 L132.0,217.8 L118.1,224.2 L105.3,228.2 L90.0,230.9 L76.7,231.5 L59.2,229.7 L43.9,225.8 L34.8,222.2 L26.2,218.0 L15.9,211.7 L14.7,210.5 L12.7,205.7"/><path class="il-s il-up1" pathLength="1" d="M12.7,205.7 L14.5,197.2 L15.3,195.6 L29.4,173.1 L47.7,146.7 L53.3,144.5 L59.4,146.5 L67.4,153.8 L67.8,156.4"/><path class="il-s il-up2" pathLength="1" d="M81.9,165.4 L82.1,168.1 L86.9,172.7 L94.4,175.1 L99.0,173.1 L99.8,172.3 L134.7,116.7 L137.3,112.3 L138.1,109.3 L142.3,105.1 L143.5,104.7 L148.5,94.8 L157.8,78.1"/><path class="il-s il-barb1" pathLength="1" d="M143.1,105.1 L142.3,105.1 L136.5,99.8 L131.6,100.4 L120.8,102.7"/><path class="il-s il-barb2" pathLength="1" d="M143.1,105.1 L150.6,112.5 L154.0,126.2"/></g><path class="il-fill" transform="translate(-5.43,-5.48)" fill="currentColor" d="M 69.014543,244.66739 C 50.705071,242.29245 34.430687,235.80724 15.962022,223.52641 8.3082007,218.43693 5.4296385,215.60183 5.4296385,213.15279 c 0,-7.0658 46.5851135,-76.97896 51.7904315,-77.72509 2.058326,-0.29488 6.526092,3.06244 13.687491,10.28586 9.056052,9.13454 10.486838,11.30153 9.653696,14.62089 -1.03617,4.12856 -4.869444,8.74797 -7.259146,8.74797 -0.786603,0 -4.123543,-2.43333 -7.415465,-5.40735 -3.29192,-2.97411 -6.352201,-5.40742 -6.800593,-5.40742 -0.804414,0 -28.374194,42.4365 -31.779629,48.91651 -1.589845,3.02521 -1.099585,3.7245 5.198137,7.41526 19.237557,11.27389 43.603529,16.33989 64.518231,13.4141 38.018948,-5.31861 66.172668,-25.72344 82.451528,-59.75794 14.15877,-29.602 12.45204,-66.42754 -4.47266,-96.505742 C 172.37196,67.076299 164.60172,57.669552 157.73449,50.84583 142.6273,35.834358 126.23554,27.008253 105.96153,22.96879 93.496307,20.485139 89.663266,20.46482 60.275792,22.727058 54.380688,23.180766 53.295935,18.547329 57.920718,12.667818 62.384979,6.9924428 74.41892,4.7706253 95.768875,5.6798446 116.01317,6.5420022 127.66348,10.03643 143.94323,20.129424 c 33.41226,20.714765 54.71515,53.805361 59.45189,92.349006 4.09708,33.33894 -8.17359,68.47222 -33.06782,94.67941 -18.76698,19.75672 -41.82316,32.37925 -67.56502,36.98973 -12.848337,2.30119 -19.254958,2.39991 -33.747737,0.52027 z M 90.497222,188.37736 C 79.115467,177.38919 77.94009,174.57841 82.082961,168.25558 c 3.177529,-4.84954 6.818869,-4.83219 11.409551,0.0526 1.995672,2.12431 4.132011,3.86243 4.747405,3.86243 0.924875,0 36.604563,-56.45376 38.253983,-60.52678 0.2832,-0.69941 -1.45485,-1.32055 -3.86242,-1.38027 -11.69567,-0.29021 -10.71229,-2.1036 6.61222,-12.193473 9.25085,-5.387742 18.46778,-10.868204 20.48207,-12.178745 l 3.66237,-2.382938 -0.89807,7.638282 c -0.494,4.201044 -1.34379,15.169214 -1.88854,24.373684 l -0.99039,16.73539 -3.87216,-5.69843 c -3.18716,-4.6903 -4.20762,-5.32777 -5.76821,-3.60327 -1.04284,1.15236 -11.49207,17.73791 -23.2205,36.85684 -11.72848,19.1189 -22.22881,35.73704 -23.33412,36.92923 -1.69634,1.82977 -3.709771,0.52611 -12.918928,-8.36451 z"/><circle class="il-tip" r="6.5" cx="0" cy="0"/></svg><span class="intro__word" aria-label="DAV Team"><span class="il-ch">D</span><span class="il-ch">A</span><span class="il-ch">V</span> <span class="il-ch">T</span><span class="il-ch">e</span><span class="il-ch">a</span><span class="il-ch">m</span></span><span class="intro__bar"><i></i></span><span class="intro__sub">Data Analytics and Visualization Team</span></div></div>"""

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
            <div class="menu-col span-3"><p class="t-label">For careers and everyday</p>
              <a href="projects.html#intern">Intern Copilot<span>Off-campus internships that fit you</span></a>
              <a href="projects.html#careergpt">CareerGPT<span>Coming soon: career prep chatbot</span></a>
              <a href="projects.html#webmail">Webmail Extension<span>Coming soon: AI for your inbox</span></a></div>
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
    <a class="nav__logo nav__ugac" href="https://ugac.gymkhana.iitb.ac.in/" target="_blank" rel="noopener" aria-label="Undergraduate Academic Council, IIT Bombay"><img src="img/ugac-logo-light.svg" alt="UGAC" width="466" height="202"></a>
    <nav class="nav__links" aria-label="Main">
{chr(10).join(items)}
    </nav>
    <div class="nav__actions">
      <button class="theme-toggle" type="button" aria-label="Switch to dark theme" data-theme-toggle>{THEME_ICONS}</button>
      <a class="btn btn--primary" href="projects.html">{PRIMARY}</a>
      <a class="nav__dav" href="index.html" aria-label="DAV Team, home"><img src="img/dav-logo.svg" alt="" width="199" height="241"><span>DAV Team</span></a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu">
      <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>
"""


def footer(close_h, close_p, href="projects.html", label=PRIMARY):
    return f"""<footer class="footer closing footer--dark ground-inverse" id="contact" aria-labelledby="close-h">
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
        <div class="span-2 footer__col"><h3>Team</h3><ul><li><a href="about.html">Our team</a></li><li><a href="about.html#domains">What we work on</a></li><li><a href="about.html#reach">Contact</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Projects</h3><ul><li><a href="projects.html#grading">Grading stats</a></li><li><a href="projects.html#recommender">Recommender</a></li><li><a href="projects.html#semex">Exchange portal</a></li><li><a href="projects.html#research">Research</a></li><li><a href="projects.html#intern">Intern Copilot</a></li></ul></div>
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
<script defer src="js/theme.js"></script>
<script defer src="js/draw.js"></script>
<script defer src="js/gridglow.js"></script>
</body>
</html>
"""


def page(fname, title, desc, ogdesc, body, close, cur=None, moment=False, css="", intro=False):
    html = HEAD.format(title=title, desc=desc, ogdesc=ogdesc,
                       moment_head=MOMENT_HEAD if moment else "", page_css=css,
                       intro_head=INTRO_HEAD if intro else "<script>document.documentElement.classList.add('intro-done')</script>",
                       intro_body=INTRO_BODY if intro else "")
    html += nav(cur) + '\n<main id="top">\n' + body + '\n</main>\n\n' + footer(*close) + SCRIPTS
    for f in ("css/site.css", "js/intro.js", "js/intro-fx.js", "js/mesh.js", "js/fx.js", "js/banner.js", "js/theme.js", "js/draw.js", "js/gridglow.js"):
        html = html.replace(f'"{f}"', f'"{f}?v={_v(f)}"')
    (ROOT / fname).write_text(html)


# ---------- small sketches above the home stats (drawn in by js/draw.js) ----------

def mini_chart(kind, seed):
    """a tiny monochrome sketch above each stat; its marks draw in on scroll"""
    r = random.Random(seed); w, h = 160, 44
    if kind == "bars":
        n = 12; bw = w / n
        out = "".join(f'<rect class="gr" x="{i * bw + 2:.1f}" y="{h - v:.1f}" width="{bw - 4:.1f}" height="{v:.1f}" rx="1.5" style="--i:{i}"/>'
                      for i, v in ((i, (h - 6) * (.25 + .7 * math.exp(-((i - 6.5) / 3.2) ** 2) + r.random() * .08)) for i in range(n)))
        return f'<svg class="mini" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" data-draw>{out}</svg>'
    if kind == "line":
        ys = []; v = .3
        for i in range(16): v = min(.95, max(.08, v + (r.random() - .35) * .18)); ys.append(v)
    elif kind == "steps":
        ys = [min(.95, .1 + i * .055 + r.random() * .05) for i in range(16)]
    else:  # lorenz
        ys = [(i / 15) ** 2.6 for i in range(16)]
    pts = [(i * w / 15, h - 3 - y * (h - 8)) for i, y in enumerate(ys)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    extra = f'<path class="df" d="M0,{h - 3} L{w},3" stroke-dasharray="3 4"/>' if kind == "lorenz" else ""
    dots = "".join(f'<circle class="dt" cx="{x:.1f}" cy="{y:.1f}" r="2.2"/>' for x, y in pts[3::4]) if kind == "steps" else ""
    return f'<svg class="mini" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" data-draw>{extra}<path class="dr" pathLength="1" d="{d}"/>{dots}</svg>'


# ---------- small visuals ----------

def grading_chart(w=520, h=260, seed=4, n=26):
    r = random.Random(seed)
    bw = w / n
    bars, pts = [], []
    for i in range(n):
        v = .32 + .45 * (math.sin(i / 3.2) * .5 + .5) + r.random() * .2
        bh = v * (h - 30)
        x = i * bw + bw * .18
        bars.append(f'<rect class="gr" style="--i:{i}" x="{x:.1f}" y="{h - bh:.1f}" width="{bw * .64:.1f}" height="{bh:.1f}" rx="2" fill="url(#gb)"/>')
        lv = .45 + .25 * math.sin(i / 2.1 + 1) + r.random() * .08
        pts.append((i * bw + bw / 2, h - lv * (h - 30)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dots = "".join(f'<circle class="dt" cx="{x:.1f}" cy="{y:.1f}" r="3" style="fill: var(--p-ink)"/>' for x, y in pts[::5])
    trend = f'M0,{h * .72:.0f} C{w * .3:.0f},{h * .62:.0f} {w * .55:.0f},{h * .5:.0f} {w},{h * .18:.0f}'
    return f"""<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" data-draw>
  <defs><linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color: var(--p-muted)" stop-opacity=".55"/><stop offset="1" style="stop-color: var(--p-muted)" stop-opacity=".06"/></linearGradient></defs>
  {''.join(bars)}
  <path class="df" d="{trend}" fill="none" style="stroke: var(--p-muted)" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>
  <path class="dr" pathLength="1" d="{d}" fill="none" style="stroke: var(--p-ink)" stroke-width="2.5" stroke-linejoin="round"/>{dots}
</svg>"""


def lorenz(w=300, h=200):
    pts = []
    for i in range(41):
        x = i / 40
        y = x ** 2.7
        pts.append((x * w, h - y * h))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    fill = d + f" L{w},{h} L0,{h} Z"
    return f"""<svg viewBox="-2 -2 {w + 4} {h + 4}" aria-hidden="true" data-draw>
  <path class="df" d="M0,{h} L{w},0" style="stroke: var(--p-muted)" stroke-width="1.2" stroke-dasharray="4 5" fill="none"/>
  <path class="df" d="{fill}" style="fill: var(--p-ink)" fill-opacity=".1"/>
  <path class="dr" pathLength="1" d="{d}" style="stroke: var(--p-ink)" stroke-width="2.5" fill="none"/>
  <path d="M0,0 V{h} H{w}" style="stroke: var(--dav-line)" stroke-width="1.2" fill="none"/>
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


def pane_intern():
    return f"""<div class="pane"><h5><span>Matches for ML and finance</span><b>3,000+ companies</b></h5>
  <div class="row"><span class="ok">{CHECK}</span>Quant research intern<b>Strong fit</b></div>
  <div class="row"><span class="ok">{CHECK}</span>ML engineering intern<b>Strong fit</b></div>
  <div class="row"><span class="ok">{CHECK}</span>Research intern, university lab<b>Good fit</b></div>
  <div class="row"><span class="ok">{CHECK}</span>Past students with a profile like yours<b>12</b></div></div>"""


def pane_webmail():
    return f"""<div class="pane"><h5><span>Your inbox today</span><b>Coming soon</b></h5>
  <div class="row"><span class="ok">{CHECK}</span>Daily summary of new mail<b>Ready</b></div>
  <div class="row"><span class="ok">{CHECK}</span>Seminar added to Google Calendar<b>Fri, 5 pm</b></div>
  <div class="row"><span class="ok">{CHECK}</span>Reply drafted from your note<b>Review</b></div>
  <div class="row"><span class="ok">{CHECK}</span>Ask about the last 15 days<b>Chat</b></div></div>"""


def pane_career():
    return f"""<div class="pane"><div class="field-s">What do data analyst roles expect?</div>
  <h5><span>CareerGPT</span><b>Coming soon</b></h5>
  <div class="row"><span class="ok">{CHECK}</span>Companies visiting campus<b>Roles</b></div>
  <div class="row"><span class="ok">{CHECK}</span>Skills each role asks for<b>Skills</b></div>
  <div class="row"><span class="ok">{CHECK}</span>How to prepare, for your goals<b>Plan</b></div></div>"""


def tool_card(h3, p, pane, span="span-6", seed=1, href=None, key=None):
    tag, attr = ("a", f' href="{href}"') if href and not key else ("article", "")
    more = f'\n          <p class="tool-links">{tool_link(key)}<a class="link" href="{href}">How it works</a></p>' if key else ""
    return f"""        <{tag} class="card card--row card--open {span}"{attr}>
          <h3>{h3}</h3>
          <p>{p}</p>{more}
          <div class="panel" data-mesh=".5" data-mesh-bias="edges"><div class="viz" role="img" aria-label="{h3.split('<')[0].strip()}">{pane}</div></div>
        </{tag}>"""


# ---------- HOME ----------
home_css = """
/* Home, editorial (Dec 2026): a serif headline on grid paper, the four years as columns, the team and its numbers */
.ed-hero { padding: calc(var(--nav) + clamp(64px, 9vw, 120px)) 0 clamp(56px, 7vw, 96px); border-bottom: 1px solid var(--dav-line);
  background-color: var(--p-bg); background-image: linear-gradient(var(--dav-grid) 1px, transparent 1px), linear-gradient(90deg, var(--dav-grid) 1px, transparent 1px); background-size: 32px 32px; }
.ed-hero__c { max-width: 980px; margin: 0 auto; display: grid; justify-items: center; gap: 28px; text-align: center; }
.ed-hero h1 { margin: 0; max-width: 16ch; font: 500 clamp(44px, 6.6vw, 88px)/1 var(--font-display); letter-spacing: -0.03em; color: var(--p-ink); }
.ed-hero__lead { margin: 0; max-width: 60ch; font-size: clamp(17px, 1.4vw, 19px); line-height: 1.55; color: var(--p-muted); }
.ed-chips { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 10px; font-size: 16px; }
.ed-chips > span:first-child { color: var(--p-muted); }
.ed-chips a { padding: 6px 14px; border-radius: 999px; background: var(--dav-card); border: 1px solid var(--dav-line); color: var(--p-ink); text-decoration: none; transition: border-color 160ms; }
.ed-chips a:hover { border-color: var(--p-ink); }
.ed-hero .btn-row { justify-content: center; }
.ed-head { margin: 0 0 var(--s-8); max-width: 20ch; font: 500 clamp(32px, 3.6vw, 48px)/1.05 var(--font-display); letter-spacing: -0.02em; }
.ed-years { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border-top: 2px solid var(--p-ink); }
.ed-year { padding: 24px; display: flex; flex-direction: column; gap: 10px; border-left: 1px solid var(--dav-line); min-width: 0; }
.ed-year:first-child { border-left: 0; padding-left: 0; }
.ed-year:last-child { padding-right: 0; }
.ed-year__n { font: 600 52px/1 var(--font-text); letter-spacing: -0.04em; }
.ed-year__k { color: var(--p-muted); font-size: 14px; }
.ed-year h3 { margin: 4px 0 0; font: 600 20px/1.25 var(--font-text); letter-spacing: -0.01em; }
.ed-year p { margin: 0; color: var(--p-muted); }
.ed-year .tool-links { margin-top: auto; padding-top: 8px; flex-direction: column; gap: 6px; }
@media (max-width: 1023px) {
  .ed-years { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .ed-year { padding: 24px 24px 24px 0; border-left: 0; border-bottom: 1px solid var(--dav-line); }
  .ed-year:nth-child(even) { padding: 24px 0 24px 24px; border-left: 1px solid var(--dav-line); }
}
@media (max-width: 639px) { .ed-years { grid-template-columns: 1fr; } .ed-year, .ed-year:nth-child(even) { padding: 24px 0; border-left: 0; } }
.ed-about { background: var(--p-surface); border-top: 1px solid var(--dav-line); }
.ed-about__grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 380px), 1fr)); gap: clamp(32px, 5vw, 64px); align-items: center; }
.ed-about__text { display: grid; gap: 16px; }
.ed-about__text h2 { margin: 0; font: 500 clamp(32px, 3.6vw, 48px)/1.05 var(--font-display); letter-spacing: -0.02em; }
.ed-about__text p { margin: 0; font-size: 17px; color: var(--p-muted); max-width: 60ch; }
.ed-stats { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1px; background: var(--dav-line); border: 1px solid var(--dav-line); border-radius: 14px; overflow: hidden; }
.ed-stats div { background: var(--dav-card); padding: clamp(18px, 2.4vw, 28px); }
.ed-stats b { display: block; font: 600 clamp(34px, 3.8vw, 48px)/1 var(--font-text); letter-spacing: -0.04em; }
.ed-stats span { display: block; margin-top: 8px; color: var(--p-muted); }
"""

home = f"""  <section class="ed-hero" data-grid-glow aria-labelledby="hero-h">
    <div class="wrap"><div class="ed-hero__c">
      <h1 id="hero-h">Data that helps you plan your four years at IIT Bombay</h1>
      <p class="ed-hero__lead">Which elective, which exchange course, which research guide, and now, which internship? The Data Analytics and Visualization Team answers the questions students ask every semester with reports, dashboards and AI tools built on the institute&rsquo;s own data.</p>
      <div class="ed-chips"><span>Built for</span><a href="#years">electives</a><a href="#years">exchanges</a><a href="#years">research</a><a href="#years">internships</a></div>
      <div class="btn-row"><a class="btn btn--primary" href="projects.html">{PRIMARY}</a><a class="btn btn--secondary" href="about.html#team">Meet the team</a></div>
    </div></div>
  </section>

  <section class="section" id="years" aria-labelledby="years-h">
    <div class="wrap">
      <h2 class="ed-head" id="years-h">A DAV tool for each big decision, from first year to final year</h2>
      <div class="ed-years">
        <article class="ed-year">
          <span class="ed-year__n">1-2</span><span class="ed-year__k">Year</span>
          <h3>Choosing electives</h3>
          <p>The Grading Stats Report 3.0 covers four years of grades across 1,000+ courses. The Course Recommender checks prerequisites, slots and degree rules before it suggests anything.</p>
          <p class="tool-links">{tool_link("grading")}{tool_link("recommender")}</p>
        </article>
        <article class="ed-year">
          <span class="ed-year__n">3</span><span class="ed-year__k">Year</span>
          <h3>A semester abroad</h3>
          <p>The Semester Exchange Portal shows 1,980+ course equivalents at 41 partner universities in 22 countries.</p>
          <p class="tool-links">{tool_link("semex")}</p>
        </article>
        <article class="ed-year">
          <span class="ed-year__n">3-4</span><span class="ed-year__k">Year</span>
          <h3>Research and a guide</h3>
          <p>Research@IITB matches your interests to 640 faculty profiles and puts citations, h-index, rankings and funding in one dashboard.</p>
          <p class="tool-links">{tool_link("research")}</p>
        </article>
        <article class="ed-year">
          <span class="ed-year__n">Any</span><span class="ed-year__k">Year</span>
          <h3>Internships</h3>
          <p>Intern Copilot matches your domains, resume and skills with 3,000+ companies and 300+ universities. CareerGPT, for placement prep, is coming soon.</p>
          <p class="tool-links">{tool_link("intern")}</p>
        </article>
      </div>
    </div>
  </section>

  <section class="section ed-about" id="how" aria-labelledby="how-h">
    <div class="wrap ed-about__grid">
      <div class="ed-about__text">
        <h2 id="how-h">The analytical engine</h2>
        <p>We are the Data Analytics and Visualization Team of the Undergraduate Academic Council at IIT Bombay. We turn complex, scattered institutional data into insights that help students decide with confidence, and that support evidence-based policy for the campus administration.</p>
        <p>DAV is also a training ground: our analysts get rigorous, hands-on experience in machine learning, data analytics and RAG.</p>
        <p><a class="link" href="about.html">More about us</a></p>
      </div>
      <div class="ed-stats-wrap">
      <div class="ed-stats">
        <div>{mini_chart("bars", 3)}<b data-count>1,000+</b><span>courses in the grading report</span></div>
        <div>{mini_chart("line", 5)}<b data-count>600+</b><span>courses the recommender knows</span></div>
        <div>{mini_chart("steps", 8)}<b data-count>1,980+</b><span>exchange course mappings</span></div>
        <div>{mini_chart("lorenz", 1)}<b data-count>640</b><span>faculty research profiles</span></div>
      </div>
      </div>
    </div>
  </section>
"""
page("index.html", "DAV Team: data tools for IIT Bombay students",
     "UGAC's Data Analytics and Visualization Team builds grading reports, a course recommender, an exchange portal and a research dashboard for IIT Bombay.",
     "Grading stats, course recommendations, exchange mappings and research search, built by IIT Bombay's DAV Team.",
     home, ("Explore our tools", "Built by the students, for the students."), cur="index.html", css=home_css, intro=True)



# ---------- team cards (About #team and Team #people) ----------
TEAM_HEADS = [("Rakshana Sundaram", "https://www.linkedin.com/in/rakshana-sundaram05"),
              ("Shrestha Khatri", "https://www.linkedin.com/in/shrestha-khatri-57a887315")]
TEAM_ANALYSTS = [("Aryan Chauhan", "https://www.linkedin.com/in/aryan-chauhan-571776az/"),
                 ("Ayush Deshmukh", "https://www.linkedin.com/in/ayush-deshmukh-bb6a8a379/"),
                 ("Vedant Iyengar", "https://www.linkedin.com/in/vedant-iyengar-046781397/"),
                 ("Harsh Prajapat", "https://www.linkedin.com/in/harsh-prajapat-a39341386/"),
                 ("Ummehani Chakkiwala", "https://www.linkedin.com/in/ummehani-chakkiwala-502b1136b/"),
                 ("Vishakha Arekar", "https://www.linkedin.com/in/vishakha-arekar-8b5a53372/"),
                 ("Zubair Al Mamoon", "https://www.linkedin.com/in/zubair-al-mamoon-493353367/")]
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
.mates__intro { margin: 0 auto var(--s-8, 48px); text-align: center; max-width: 60ch; }
/* the page opens on the team: room for the fixed header above it */
#team { padding-top: calc(var(--nav) + clamp(48px, 6vw, 96px)); }
.who-we h1 { font: 600 clamp(36px, 5vw, 60px)/1.05 var(--font-display); letter-spacing: -0.02em; margin: 0 0 var(--s-5, 24px); }
#domains .panel { --p-h: 460px; background: var(--p-surface); border-radius: var(--r-lg); }
@media (max-width: 1023px) { #domains .panel { --p-h: 340px; } }
"""
hub = '{"layout":"hub","alt":"The DAV Team at the centre of its seven domains.","center":{"label":"DAV Team","icon":"ui:layers"},"spokes":[' + ",".join(
    f'{{"label":"{l}","icon":"{i}"}}' for l, i in [("Analytics", "ui:chart-column"), ("Visualization", "ui:monitor"), ("ML and DL", "ui:brain"),
                                                  ("Scraping", "ui:globe"), ("Pipelines", "ui:server"), ("LLMs", "ui:bot"), ("Search", "ui:search")]) + "]}"
about = f"""  <section class="section" id="team" data-mesh="1" data-mesh-bias="edges" aria-labelledby="team-h">
    <div class="wrap">
      <div class="who-we">
        <p class="t-label who-we__label">Who we are</p>
        <h1 id="team-h">About the <span class="accent">DAV Team</span></h1>
        <p class="who-we__text">We are the <strong>Data Analytics and Visualization (DAV) Team</strong>, a part of the Undergraduate Academic Council (UGAC) at IIT Bombay. Since its inception in 2018, the DAV Team is an interdisciplinary group dedicated to helping students make better academic decisions. We build tools, dashboards and reports that make information about courses, grading trends, semester planning and other academic opportunities easier to understand and use. We also work with academic and institute bodies to analyse institutional data and develop solutions that benefit the student community. At the same time, the team offers students the opportunity to work on real-world data science projects, learn practical skills, and create resources that make a meaningful difference to campus life.</p>
      </div>
      <p class="t-lead mates__intro">Two team heads and seven data analysts build and run every DAV tool.</p>
{team_block()}    </div>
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

  <section class="section" id="reach" aria-labelledby="reach-h">
    <div class="wrap">
      <div class="section-head"><h2 id="reach-h">Reach the team. <span class="muted">Email is fastest; we post updates on Instagram and LinkedIn.</span></h2></div>
      <div class="grid grid--top">
        <div class="span-5 contact-lines">
          <p class="t-label muted">Email</p>
          <a class="big" href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
        <div class="span-6 start-7 contact-lines">
          <p class="t-label muted">Follow</p>
          <a class="big" href="{IG}">Instagram, @dav_team.iitb</a>
          <a class="big" href="{LI}">LinkedIn, DAV Team IIT Bombay</a>
          <a class="big" href="{LINKTREE}">Linktree, every link</a>
        </div>
      </div>
    </div>
  </section>
"""
page("about.html", "About the DAV Team: UGAC's Data Analytics and Visualization Team at IIT Bombay",
     "How the Data Analytics and Visualization Team started in 2018, what it works on and why it trains analysts on real institute data.",
     "The story, mission and seven domains of IIT Bombay's DAV Team.",
     about, ("See what we have built", "Reports, dashboards and AI tools that help students plan every semester."), cur="about.html", css=about_css)


# ---------- PROJECTS ----------
proj_css = """
.proj .panel { --p-h: 440px; border-radius: var(--r-lg); background: var(--p-surface); }
.proj .pane { width: min(100%, 520px); font-size: 14px; }
.proj .pane .chart { height: 200px; }
@media (max-width: 1023px) { .proj .panel { --p-h: 340px; } }
@media (max-width: 639px) { .proj .panel { --p-h: 300px; } .proj .pane .chart { height: 140px; } }
.reach { margin: 0; padding: 12px 14px; border-left: 2px solid var(--p-accent); background: color-mix(in oklab, var(--p-ink) 5%, transparent); border-radius: 0 10px 10px 0; color: var(--p-muted); font-size: 15px; line-height: 1.5; }
.reach b { display: block; color: var(--p-accent); font-weight: 500; font-size: 17px; margin-bottom: 2px; }
.facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-5); margin: 0; }
.facts div { border-top: 1px solid var(--dav-line); padding-top: var(--s-3); }
.facts dt { font-size: 13px; color: var(--muted); } .facts dd { margin: 4px 0 0; font: 600 22px/1.2 var(--font-text); letter-spacing: -0.02em; }
"""


def proj(id_, h2, muted, lead, body, facts, pane, ground="", soon=False, reach=""):
    link = f'\n          <p>{tool_link(id_, "btn btn--primary")}</p>' if id_ in TOOL_URL else ""
    if soon: link = '\n          <p><span class="soon soon--lg">In development, coming soon</span></p>'
    fx = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)
    return f"""  <section class="section proj{ground}" id="{id_}" aria-labelledby="{id_}-h">
    <div class="wrap">
      <div class="section-head"><h2 id="{id_}-h">{h2} <span class="muted">{muted}</span></h2></div>
      <div class="grid grid--top">
        <div class="span-5 stack-5">
          <p class="t-lead">{lead}</p>
          <p>{body}</p>{f'{chr(10)}          <p class="reach">{reach}</p>' if reach else ""}
          <dl class="facts">{fx}</dl>{link}
        </div>
        <div class="span-7 start-6"><div class="panel" data-mesh=".6" data-mesh-bias="edges"><div class="viz" role="img" aria-label="{h2}">{pane}</div></div></div>
      </div>
    </div>
  </section>
"""


projects = f"""  <section class="hero hero--statement" data-enter data-mesh="1" aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <div>
        <h1 id="hero-h">Tools built on IIT Bombay&rsquo;s own data</h1>
        <p class="hero__lead">Reports, dashboards and AI search for the decisions students make every semester: which course, which elective, which exchange, which guide.</p>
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
      "See how grades vary within your department, Autumn against Spring, and how consistent each department is. It tracks how grading shifts from second year to third, and the CPI Booster Score ranks the top 30 electives by recent trends, popularity and consistency.",
      [("Courses", "1,000+"), ("Years", "4"), ("Ranked electives", "Top 30")], pane_grading(),
      reach="<b>10,000+ views, 3,000+ unique users.</b> The launch post for the report was viewed over 10,000 times, with more than 3,000 unique users engaging with it.")}
{proj("recommender", "Course Recommender.", "Electives that fit your interests and your timetable.",
      "Personal picks from 600+ courses, based on what interests you.",
      "Before it suggests anything, the eligibility engine checks prerequisites, slot clashes and degree requirements. It learns from how students with similar interests chose over the years, and a semantic cache answers at once.",
      [("Courses", "600+"), ("Students", "1,500+"), ("Queries", "7,000")], pane_recommender(), " ground-surface",
      reach="<b>Used by 1,500+ students.</b> Over 1,500 unique students have used the Course Recommender, asking about 7,000 unique queries.")}
{proj("semex", "Semester Exchange Portal.", "Know which courses count for credit before you apply.",
      "One place to plan a semester abroad: 1,980+ course equivalency mappings across 41 universities in 22 countries.",
      "Cascading filters narrow the list by country and university, and course-code autocomplete finds a specific course without guesswork.",
      [("Mappings", "1,980+"), ("Universities", "41"), ("Countries", "22")], pane_semex(),
      reach="<b>Recommended by the Dean (International Relations).</b> The Dean&rsquo;s office officially recommended the portal to students applying for semester exchange and shared the link by official email.")}
{proj("research", "Research@IITB Dashboard.", "The institute&rsquo;s research in one place.",
      "One dashboard of IIT Bombay&rsquo;s research, with 31 views covering citations, h-index, QS and NIRF rankings, research funding and how citations are spread across faculty (Lorenz curves).",
      "Describe your interests in plain language and the professor search matches you with the most relevant of 640 faculty profiles. It blends keyword precision with meaning-based search, so different wording never hides the right guide.",
      [("Dashboard views", "31"), ("Faculty", "640"), ("Search", "Hybrid")], pane_research(), " ground-surface",
      reach="<b>5,000+ views, 2,000+ unique users.</b> The launch post for the portal was viewed over 5,000 times, with more than 2,000 unique users engaging with it.")}
{proj("intern", "Intern Copilot.", "Internships beyond campus placements.",
      "Off-campus internship recommendations from a database of 3,000+ companies and 300+ universities, based on your preferred domains, resume, skills and interests.",
      "It suggests relevant companies with the roles you can apply for, and shows past students with profiles similar to yours. Use it to explore different industries early, find employers worth a closer look, and get a structured starting point for planning off-campus applications.",
      [("Companies", "3,000+"), ("Universities", "300+"), ("Status", "Live")], pane_intern())}
{proj("careergpt", "CareerGPT.", "Career guidance in one chat.",
      "An AI chatbot that helps you prepare for internships and placements by answering your career questions.",
      "Ask about the companies that visit campus, the roles they offer, the skills they need and how to prepare, tailored to your interests and goals. It brings opportunities and preparation resources together in one place, so you spend less time gathering information from many sources and more time on the areas you need to work on.",
      [("Format", "AI chatbot"), ("For", "Internships, placements"), ("Status", "In development")], pane_career(), " ground-surface", soon=True)}
{proj("webmail", "Webmail Extension.", "AI help inside your IIT Bombay inbox.",
      "An AI-powered extension that makes IIT Bombay webmail easier and faster to manage.",
      "Chat with your inbox for the last 15 days, get a daily email summary, add events straight to Google Calendar, summarise long emails, and draft a complete reply from a short instruction. It works inside the webmail you already use, so there is no switching between tools.",
      [("Inbox chat", "15 days"), ("Calendar", "Google"), ("Status", "In development")], pane_webmail(), soon=True)}
"""
page("projects.html", "DAV Team projects: grading stats, course recommender, exchange portal and research dashboard",
     "Tools from IIT Bombay's DAV Team: the Grading Stats Report 3.0, the Course Recommender, the Semester Exchange Portal, Research@IITB and Intern Copilot, with CareerGPT and a Webmail Extension on the way.",
     "What each DAV tool does and the numbers behind it.",
     projects, ("Questions about a tool?", "Write to the team heads and we reply within the week.", f"mailto:{EMAIL}", "Email the team"),
     cur="projects.html", css=proj_css)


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
        <h1 id="hero-h">Guides to data and machine learning, from DAV</h1>
        <p class="hero__lead">Our ML booklet and visual explainers on deep learning, statistics and AI, written by the analysts who build our tools.</p>
        <div class="btn-row"><a class="btn btn--primary" href="{GUIDES[0][1]}">Read the ML booklet</a><a class="btn btn--secondary" href="{LINKTREE}">Open our Linktree</a></div>
      </div>
      <dl class="hero__facts">
        <div><dt>Booklets</dt><dd>1</dd></div>
        <div><dt>Visual guides</dt><dd>10</dd></div>
        <div><dt>Topics</dt><dd>ML, AI, statistics</dd></div>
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


print("built", [p.name for p in ROOT.glob("*.html")])
