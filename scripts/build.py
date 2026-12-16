"""Generira englesku i hrvatsku verziju stranice.

    python3 scripts/build.py

- Engleski (glavni): index.html, case-study/*.html        (projekti: scripts/projects.json)
- Hrvatski:          hr/index.html, hr/case-study/*.html  (projekti: scripts/projects.hr.json)

Ne mijenjaj generirani HTML ručno — sljedeći build ga pregazi.
Tekstovi početne stranice su u rječniku UI ispod.
Redoslijed projekata = redoslijed u JSON-u; "secondary": true ide u "Other work".
Detaljniji procesni sadržaj (istraživanje, wireframeovi, odluke) čuva se u scripts/archive/.
"""
import html
import json
import shutil
from pathlib import Path

try:
    from PIL import Image  # samo za width/height slika
except ImportError:
    Image = None

ROOT = Path(__file__).resolve().parent.parent

SITE = {
    "name": "Erika Gelić",
    "linkedin": "https://www.linkedin.com/in/erika-geli%C4%87-491b18253/",
    "email": "erika.gelic12@gmail.com",
    "cv": "assets/cv/Erika-Gelic-CV.pdf",  # zamjenski CV spremi pod istim imenom
}

UI = {
    "en": {
        "data": "projects.json",
        "title": "Erika Gelić · UX/UI Designer",
        "description": "Erika Gelić is a UX/UI Designer in Zagreb designing clear and intuitive web and mobile experiences, including mobile banking.",
        "locale": "en_US", "skip": "Skip to content", "newtab": "(opens in a new tab)", "menu": "Main",
        "nav": [("work", "Work"), ("about", "About"), ("contact", "Contact")],
        "lang_label": "Hrvatski",
        "eyebrow": "Based in Zagreb, Croatia",
        "hero": "UX/UI Designer",
        "hero_sub": ["2+ years of experience in web and mobile design, with a focus on intuitive interactions and thoughtful digital experiences."],
        "cta_work": "Explore Work", "cta_cv": "Download CV",
        "work": "Selected Work", "view": "View Case Study", "other": "Other Work",
        "about": "About Me",
        "about_text": ["My background in multimedia and graphic technology brings together analytical thinking and a strong sense of visual design.", "My approach is centred on understanding the problem before designing the solution, with particular attention to usability, accessibility and the details that shape the overall experience."],
        "exp": "Experience",
        "jobs": [
            ("Zagrebačka banka", [("UX/UI Designer", "Sep 2025 – Present")],
             "Mobile banking features and improved user flows based on business requirements, with UI screens and components across two design systems."),
            ("Recent Work", [("UX/UI Designer, internship to full-time", "May 2024 – Aug 2025")],
             "Analysis of client websites, design concepts refined through client feedback, and user research and wireframes for a running and cycling app."),
            ("North West Agency", [("UX/UI Designer Intern", "Mar 2023 – Jul 2023")],
             "Wireframes and prototypes for a concert app and work on an e-commerce website redesign."),
        ],
        "edu": "Education",
        "school": "University North, Varaždin",
        "edu_rows": [("Master's degree in Multimedia and Graphic Technology", "2023 – 2026"),
                     ("Bachelor's degree, Multimedia, Design and Application", "2020 – 2023")],
        "contact": "Let's connect.",
        "c_cv": "Download CV",
        "back_top": "Back to top", "role_line": "UX/UI Designer",
        "all": "All work", "info": "Project information", "challenge": "The challenge", "approach": "My approach", "process": "Process",
        "final": "Final design", "next": "Next project",
    },
    "hr": {
        "data": "projects.hr.json",
        "title": "Erika Gelić · UX/UI dizajnerica",
        "description": "Erika Gelić je UX/UI dizajnerica iz Zagreba koja dizajnira jasna i intuitivna web i mobilna iskustva, uključujući mobilno bankarstvo.",
        "locale": "hr_HR", "skip": "Preskoči na sadržaj", "newtab": "(otvara se u novoj kartici)", "menu": "Glavna navigacija",
        "nav": [("work", "Radovi"), ("about", "O meni"), ("contact", "Kontakt")],
        "lang_label": "English",
        "eyebrow": "Živim i radim u Zagrebu",
        "hero": "UX/UI dizajnerica",
        "hero_sub": ["Više od 2 godine iskustva u dizajnu web i mobilnih sučelja, s fokusom na intuitivne interakcije i promišljena digitalna iskustva."],
        "cta_work": "Pogledaj radove", "cta_cv": "Preuzmi CV",
        "work": "Odabrani radovi", "view": "Pogledaj projekt", "other": "Ostali radovi",
        "about": "O meni",
        "about_text": ["Moja pozadina u multimediji i grafičkoj tehnologiji spaja analitičko razmišljanje i snažan osjećaj za vizualni dizajn.", "Moj pristup temelji se na razumijevanju problema prije dizajniranja rješenja, uz posebnu pažnju prema upotrebljivosti, pristupačnosti i detaljima koji oblikuju cjelokupno iskustvo."],
        "exp": "Iskustvo",
        "jobs": [
            ("Zagrebačka banka", [("UX/UI dizajnerica", "ruj 2025. – danas")],
             "Funkcionalnosti mobilnog bankarstva i poboljšanje korisničkih tokova prema poslovnim zahtjevima, uz UI ekrane i komponente u dva dizajn sustava."),
            ("Recent Work", [("UX/UI dizajnerica, od prakse do stalnog zaposlenja", "svi 2024. – kol 2025.")],
             "Analiza klijentskih web-stranica, dizajnerski koncepti dorađeni prema povratnim informacijama klijenata te korisničko istraživanje i wireframeovi za aplikaciju za trčanje i biciklizam."),
            ("North West Agency", [("UX/UI dizajnerica, praksa", "ožu 2023. – srp 2023.")],
             "Wireframeovi i prototipovi za aplikaciju za koncerte te rad na redizajnu web trgovine."),
        ],
        "edu": "Obrazovanje",
        "school": "Sveučilište Sjever, Varaždin",
        "edu_rows": [("Diplomski studij, Multimedija i grafička tehnologija", "2023. – 2026."),
                     ("Preddiplomski studij, Multimedija, oblikovanje i primjena", "2020. – 2023.")],
        "contact": "Povežimo se.",
        "c_cv": "Preuzmi CV",
        "back_top": "Na vrh", "role_line": "UX/UI dizajnerica",
        "all": "Svi radovi", "info": "Podaci o projektu", "challenge": "Izazov", "approach": "Moj pristup", "process": "Proces",
        "final": "Finalni dizajn", "next": "Sljedeći projekt",
    },
}

FALLBACK = "this.replaceWith(Object.assign(document.createElement('div'),{className:'fallback',textContent:'image unavailable'}))"
NE = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M7 17L17 7M8 7h9v9"/></svg>'
RIGHT = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4 12h16M14 6l6 6-6 6"/></svg>'
LEFT = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M20 12H4M10 6l-6 6 6 6"/></svg>'

e = lambda s: html.escape(s, quote=True)


def size(src):
    if Image is None:
        return 2000, 1400
    with Image.open(ROOT / src) as im:
        return im.size


def img(src, alt, prefix="", lazy=True):
    w, h = size(src)
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img src="{prefix}{src}" alt="{e(alt)}" width="{w}" height="{h}"{extra} onerror="{FALLBACK}">'


# --------------------------------------------------------------------------
# Shared
# --------------------------------------------------------------------------
def head(lang, title, desc, assets, home, other_url, og_image):
    u = UI[lang]
    other = "hr" if lang == "en" else "en"
    nav = '<span class="sep" aria-hidden="true">/</span>'.join(f'<a href="{home}index.html#{k}">{v}</a>' for k, v in u["nav"])
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{e(SITE['name'])}">
<meta name="theme-color" content="#fafaf8">
<meta property="og:type" content="website">
<meta property="og:locale" content="{u['locale']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{assets}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{assets}assets/favicon.svg">
<link rel="alternate" hreflang="{other}" href="{other_url}">
<link rel="preload" href="{assets}assets/fonts/geist-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{assets}assets/styles.css">
</head>
<body id="top">
<a class="skip" href="#main">{u['skip']}</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="{home}index.html">{e(SITE['name'])}</a>
    <nav class="menu" aria-label="{u['menu']}">
      {nav}
      <a class="lang" href="{other_url}" hreflang="{other}" lang="{other}" aria-label="{u['lang_label']}">{other.upper()}</a>
    </nav>
  </div>
</header>
"""


def foot(lang, assets):
    u = UI[lang]
    nt = f'<span class="sr">{u["newtab"]}</span>'
    return f"""</main>

<footer class="foot">
  <div class="wrap foot-in">
    <span>© 2026 {e(SITE['name'])}</span>
    <span class="foot-links"><a href="mailto:{SITE['email']}">Email</a><a href="{SITE['linkedin']}" target="_blank" rel="noopener">LinkedIn{nt}</a><a href="#top">{u['back_top']} ↑</a></span>
  </div>
</footer>
<script src="{assets}assets/main.js"></script>
</body>
</html>
"""


# --------------------------------------------------------------------------
# Homepage: hero → selected work (one image per project) → about & experience → contact
# --------------------------------------------------------------------------
def project_preview(p, n, u, assets):
    href = f"case-study/{p['slug']}.html"
    cover = p["cover"]
    return f"""    <article class="pv" id="p-{p['slug']}" aria-labelledby="t-{p['slug']}">
      <div class="pv-head">
        <h3 id="t-{p['slug']}" class="pv-title"><a href="{href}"><span class="pv-n">{n:02d} /</span> {e(p['title'])}</a></h3>
        <div class="pv-meta">
          <p class="pv-cat">{e(p['category'])}</p>
          <p class="pv-desc">{e(p['home'])}</p>
        </div>
      </div>
      <a class="pv-img" href="{href}" tabindex="-1" aria-hidden="true">{img(cover['src'], '', assets, lazy=n > 1)}</a>
      <a class="pv-link" href="{href}" aria-describedby="t-{p['slug']}">{u['view']}{NE}</a>
    </article>"""


def index_page(lang, projects, assets, other_url):
    u = UI[lang]
    main_p = [p for p in projects if not p.get("secondary")]
    other_p = [p for p in projects if p.get("secondary")]
    nl = "\n"
    previews = [project_preview(p, i + 1, u, assets) for i, p in enumerate(main_p)]
    others = "".join(
        f'<li><a href="case-study/{p["slug"]}.html"><span class="ow-img">{img(p["cover"]["src"], "", assets)}</span><span class="ow-title">{e(p["title"])}</span><span class="ow-cat">{e(p["category"])}</span>{NE}</a></li>'
        for p in other_p
    )
    other_html = f"""
    <div class="other">
      <h3 id="other-title" class="label">{u['other']}</h3>
      <ul>{others}</ul>
    </div>""" if other_p else ""

    jobs = []
    for company, roles, text in u["jobs"]:
        rl = "".join(f'<span class="x-role">{e(r)}</span><span class="x-date">{e(d)}</span>' for r, d in roles)
        jobs.append(f'        <li class="x"><h4 class="x-co">{e(company)}</h4><div class="x-roles">{rl}</div><p class="x-desc">{e(text)}</p></li>')
    edu = "".join(f'<span class="x-role">{e(d)}</span><span class="x-date">{e(y)}</span>' for d, y in u["edu_rows"])
    about = "".join(f"<p>{e(t)}</p>" for t in u["about_text"])
    nt = f'<span class="sr">{u["newtab"]}</span>'

    page = head(lang, u["title"], u["description"], assets, "", other_url, main_p[0]["cover"]["src"])
    page += f"""
<main id="main">
  <section class="wrap hero" aria-labelledby="hero-title">
    <p class="label">{e(u['eyebrow'])}</p>
    <h1 id="hero-title">{e(u['hero'])}</h1>
    {"".join(f'<p class="hero-sub">{e(t)}</p>' for t in u['hero_sub'])}
    <p class="hero-links"><a class="primary" href="#work">{u['cta_work']}{NE}</a><a class="secondary" href="{assets}{SITE['cv']}" download="Erika-Gelic-CV.pdf">{u['cta_cv']}</a></p>
  </section>

  <section class="wrap work" id="work" aria-labelledby="work-title">
    <h2 id="work-title" class="label label--rule">{u['work']}</h2>
{nl.join(previews)}{other_html}
  </section>

  <section class="wrap about" id="about" aria-labelledby="about-title">
    <h2 id="about-title" class="label label--rule">{u['about']}</h2>
    <div class="about-text">{about}</div>
    <div class="sub">
      <h3 class="label">{u['exp']}</h3>
      <ol class="xs">
{nl.join(jobs)}
      </ol>
    </div>
    <div class="sub">
      <h3 class="label">{u['edu']}</h3>
      <div class="x x--edu"><h4 class="x-co">{e(u['school'])}</h4><div class="x-roles">{edu}</div></div>
    </div>
  </section>

  <section class="wrap contact" id="contact" aria-labelledby="contact-title">
    <h2 id="contact-title">{u['contact']}</h2>
    <ul class="contact-links">
      <li><a href="mailto:{SITE['email']}"><span class="c-k">Email</span><span class="c-v">{SITE['email']}</span></a></li>
      <li><a href="{SITE['linkedin']}" target="_blank" rel="noopener"><span class="c-k">LinkedIn</span><span class="c-v">Erika Gelić {NE}</span>{nt}</a></li>
      <li><a href="{assets}{SITE['cv']}" download="Erika-Gelic-CV.pdf"><span class="c-k">CV</span><span class="c-v">{u['c_cv']}</span></a></li>
    </ul>
  </section>
"""
    return page + foot(lang, assets)


# --------------------------------------------------------------------------
# Case study: introduction → challenge → approach → final design → next project
# --------------------------------------------------------------------------
def case_page(lang, p, i, projects, assets, other_url):
    u = UI[lang]
    nxt = projects[(i + 1) % len(projects)]
    info = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in p["info"])
    gallery = "\n".join(
        f'      <img class="fd" src="{assets}{g["src"]}" alt="{e(g["alt"])}" width="{size(g["src"])[0]}" height="{size(g["src"])[1]}"{"" if k == 0 else " loading=\"lazy\" decoding=\"async\""} onerror="{FALLBACK}">'
        for k, g in enumerate([g for g in p["gallery"] if g["src"] != p["cover"]["src"]])
    )
    back = "other-title" if p.get("secondary") else f"p-{p['slug']}"
    if p.get("focus"):
        feats = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in p["features"])
        context = f'''  <section class="wrap cs-text" aria-labelledby="s-fo">
    <h2 id="s-fo" class="label">{e(p['focus']['title'])}</h2>
    <p>{e(p['focus']['text'])}</p>
  </section>

  <section class="wrap cs-features" aria-label="{e(p['title'])}">
    <ul>{feats}</ul>
  </section>
'''
    else:
        context = f'''  <section class="wrap cs-text" aria-labelledby="s-ch">
    <h2 id="s-ch" class="label">{u['challenge']}</h2>
    <p>{e(p['challenge'][0])}</p>
  </section>

  <section class="wrap cs-text" aria-labelledby="s-ap">
    <h2 id="s-ap" class="label">{u['approach']}</h2>
    <div class="cs-text-body">{"".join(f'<p>{e(t)}</p>' for t in p['challenge'][1:])}</div>
  </section>
'''
    process = ""
    if p.get("process"):
        blocks = []
        for b in p["process"]:
            figs = "".join(f'<figure>{img(x["src"], x["caption"], assets)}<figcaption>{e(x["caption"])}</figcaption></figure>' for x in b["images"])
            blocks.append(f'''    <div class="pr-block">
      <div class="pr-head"><h3>{e(b['title'])}</h3><p>{e(b['text'])}</p></div>
      <div class="pr-figs pr-figs--{b['columns']}">{figs}</div>
    </div>''')
        process = f'''  <section class="cs-process" aria-labelledby="s-pr">
    <div class="wrap"><h2 id="s-pr" class="label label--rule">{u['process']}</h2>
{chr(10).join(blocks)}
    </div>
  </section>

'''
    page = head(lang, f"{p['title']} · {SITE['name']}", p["summary"], assets, "../", other_url, p["gallery"][0]["src"])
    page += f"""
<main id="main">
  <div class="wrap cs-bar"><a class="back" href="../index.html#{back}">{LEFT}{u['all']}</a></div>

  <header class="wrap cs-intro">
    <p class="label">{e(p['category'])}</p>
    <h1>{e(p['title'])}</h1>
    <p class="cs-desc">{e(p['summary'])}</p>
    <h2 class="sr">{u['info']}</h2>
    <dl class="cs-meta">{info}</dl>
  </header>

  <div class="wrap cs-cover">{img(p['cover']['src'], p['title'], assets, lazy=False)}</div>

{context}
{process}  <section class="cs-final" aria-labelledby="s-fd">
    <div class="wrap"><h2 id="s-fd" class="label label--rule">{u['final']}</h2></div>
    <div class="wrap gallery">
{gallery}
    </div>
  </section>

  <nav class="wrap cs-next" aria-label="{u['next']}">
    <a href="{nxt['slug']}.html" rel="next"><span class="nx-k">{u['next']} —</span> <span class="nx-t">{e(nxt['title'])}</span>{NE}</a>
  </nav>
"""
    return page + foot(lang, assets)


def build(lang, out_dir, assets_index, assets_case, other_index, other_case_dir):
    projects = json.loads((ROOT / "scripts" / UI[lang]["data"]).read_text(encoding="utf-8"))
    case_dir = out_dir / "case-study"
    if case_dir.exists():
        shutil.rmtree(case_dir)
    case_dir.mkdir(parents=True)
    for i, p in enumerate(projects):
        page = case_page(lang, p, i, projects, assets_case, f"{other_case_dir}{p['slug']}.html")
        (case_dir / f"{p['slug']}.html").write_text(page, encoding="utf-8")
    (out_dir / "index.html").write_text(index_page(lang, projects, assets_index, other_index), encoding="utf-8")
    return len(projects)


def main():
    n_en = build("en", ROOT, "", "../", "hr/index.html", "../hr/case-study/")
    n_hr = build("hr", ROOT / "hr", "../", "../../", "../index.html", "../../case-study/")
    print(f"Built EN ({n_en}) + HR ({n_hr}) case studies")


if __name__ == "__main__":
    main()
