"""
Generates every animated SVG used by the profile README.

    python scripts/build_assets.py

Edit PROFILE / PROJECTS / PALETTE below and re-run. All animation is pure
CSS inside the SVGs (GitHub strips scripts but keeps SVG <style>), so
everything keeps moving when rendered on github.com.
"""
import random
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

# ───────────────────────────── content ──────────────────────────────
PROFILE = {
    "first": "Pariwartan",
    "last": "Sharma",
    "roles": [
        "Full-Stack Developer",
        "ICT Helpdesk · UNDP Nepal",
        "12+ web systems shipped",
    ],
    "location": "Pokhara, Nepal",
    "site": "pariwartansharma.com.np",
    "chips": ["Python", "Django", "DRF", "React", "Next.js", "Laravel"],
}

# slug, title, accent, description, tags
PROJECTS = [
    ("qrchef", "QR Chef", "#fde68a",
     "Room QR ordering, eSewa payments and one consolidated bill for a lodge in Sarangkot. Published on Zenodo.",
     ["Django", "eSewa", "Grade A"]),
    ("kk", "KK Engineering", "#8ec5ff",
     "File management, file tracking and staff tracking web app for an engineering consultancy.",
     ["Django", "Live", "Client"]),
    ("kkaudit", "KK Audit & Accounting", "#a9b8ff",
     "Custom audit and accounting suite: bill automation, income and expense tracking, charts.",
     ["Django", "Accounting", "Client"]),
    ("dean", "DEAN Nepal Registration", "#f5b98d",
     "Laravel membership registration with automatic ID-card generation and email delivery.",
     ["Laravel", "PHP", "Client"]),
    ("aadar", "Aadar Engineering", "#9fe3c8",
     "CMS website plus customised accounting software for content and financial records.",
     ["CMS", "Accounting", "Client"]),
    ("voluntoru", "Voluntoru", "#c9d6f2",
     "Moderated community platform connecting skilled talent, companies and impactful events.",
     ["Django REST", "Next.js", "Open source"]),
]

EXPERIENCE = [
    ("Oct 2026 – Now", "ICT Helpdesk Personnel", "UNDP · via Elite Network & Communication",
     "IT infrastructure, networking and hardware support across 20+ endpoints at >98% uptime.", "#8ec5ff"),
    ("Jan 2024 – Now", "Full-Stack Developer", "Freelance",
     "12+ web platforms and accounting systems for 8+ clients; 40+ REST endpoints, DNS, SSL, tuning.", "#fde68a"),
    ("Feb – May 2026", "Full-Stack Developer Intern", "Proforma Digital Solutions",
     "Backend logic and React UI for 5 commercial platforms; API testing over 10+ modules. Grade A.", "#f5b98d"),
    ("2021 – 2026", "Bachelor in Information Management", "Tribhuvan University · Janapriya Multiple Campus",
     "CGPA 3.84 / 4.00 · National Rank 2 in Semester III (SGPA 3.99).", "#a9b8ff"),
]

AWARDS = [
    ("National Rank 2 · Sem III", "TU BIM Semester III exam · SGPA 3.99", "#fde68a"),
    ("Hult Prize Global Summit", "Represented Nepal · Bangkok, Jun 2024", "#8ec5ff"),
    ("Hult Prize OnCampus Winner", "Hult Prize Foundation · Feb 2024", "#a9b8ff"),
    ("JCI Big Idea Winner", "Team BrewCycle · 1st Runner-Up NTHMC", "#9fe3c8"),
    ("Leo of the Year", "Leo Club of Pokhara Silver Mountains · 2025", "#f5b98d"),
    ("Skill Hackathon Winner", "Informatics College Pokhara · 2021", "#c9d6f2"),
]

LEADERSHIP = [
    ("Blood Donation Committee Chair", "Leo Multiple District 325 Nepal", "2026 – now"),
    ("Club President", "Leo Club of Pokhara Silver Mountains · 85+ members, 30 programmes", "2025 – 26"),
    ("Campus Director", "Hult Prize at Janapriya Multiple Campus · 1000+ students", "2024 – 25"),
    ("College Representative", "Code for Change Pokhara · workshops & hackathons", "2024 – 25"),
]

IMPACT = [
    ("12+", "web systems shipped"), ("8+", "clients served"), ("40+", "REST endpoints"),
    ("3.84", "overall CGPA · BIM"), ("20+", "endpoints supported"), ("2", "Zenodo publications"),
]

TOOLKIT = [
    ("Languages", ["Python", "JavaScript", "PHP", "Java", "C", "SQL", "HTML5", "CSS3"]),
    ("Frameworks", ["Django", "Django REST", "React", "Next.js", "Laravel", "Bootstrap"]),
    ("Data", ["PostgreSQL", "MySQL", "SQLite", "NumPy", "Pandas", "Matplotlib"]),
    ("Infra & Ops", ["Git", "Web hosting", "DNS", "SSL/TLS", "Networking", "Endpoint support"]),
]

# ───────────────────────────── palette ──────────────────────────────
P = {
    "sky0": "#030716", "sky1": "#081330", "sky2": "#11204d", "sky3": "#24365f",
    "cyan": "#8ec5ff", "violet": "#a9b8ff", "pink": "#f5b98d", "gold": "#fde68a",
    "text": "#f2f6ff", "soft": "#c9d6f2", "muted": "#8a9cc4",
    "card": "#0a1330", "line": "#26386e", "maroon": "#7a4a3a",
}
SANS = "'Segoe UI','Inter','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code','Fira Code',Consolas,'SFMono-Regular','Liberation Mono',monospace"

BASE_CSS = """
.tw{animation:tw 4s ease-in-out infinite}
@keyframes tw{0%,100%{opacity:.2}50%{opacity:1}}
.spark{transform-box:fill-box;transform-origin:center;animation:spark 3.6s ease-in-out infinite}
@keyframes spark{0%,100%{transform:scale(.35) rotate(0deg);opacity:.35}50%{transform:scale(1) rotate(45deg);opacity:1}}
.shoot{opacity:0;animation:shoot 10s ease-in infinite}
@keyframes shoot{0%{transform:translate(0,0);opacity:0}1.5%{opacity:1}11%{transform:translate(520px,260px);opacity:0}100%{transform:translate(520px,260px);opacity:0}}
.blink{animation:blinkc 1.1s steps(1) infinite}
@keyframes blinkc{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.shoot{opacity:0}.cover{display:none}.role.r0{opacity:1!important}}
"""


def svg(w, h, defs, css, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(title)}">\n<title>{escape(title)}</title>\n'
        f"<defs>{defs}</defs>\n<style>{BASE_CSS}{css}</style>\n{body}\n</svg>\n"
    )


def sky_defs(w, h, idp=""):
    return f"""
<linearGradient id="sky{idp}" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{P['sky0']}"/><stop offset=".45" stop-color="{P['sky1']}"/>
  <stop offset=".8" stop-color="{P['sky2']}"/><stop offset="1" stop-color="{P['sky3']}"/>
</linearGradient>
<linearGradient id="tail{idp}" x1="1" y1="1" x2="0" y2="0">
  <stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset=".25" stop-color="{P['cyan']}" stop-opacity=".7"/>
  <stop offset="1" stop-color="{P['violet']}" stop-opacity="0"/>
</linearGradient>
<linearGradient id="bar{idp}" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{P['cyan']}"/><stop offset=".5" stop-color="{P['violet']}"/><stop offset="1" stop-color="{P['pink']}"/>
</linearGradient>
<filter id="blur{idp}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>
<filter id="glow{idp}" x="-30%" y="-30%" width="160%" height="160%">
  <feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<clipPath id="round{idp}"><rect width="{w}" height="{h}" rx="22"/></clipPath>"""


def nebula(spots, idp=""):
    return "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}" filter="url(#blur{idp})"/>'
        for x, y, rx, ry, c, o in spots
    )


def stars(rng, n, w, ymax, ymin=0):
    tints = ["#ffffff"] * 6 + [P["cyan"], P["violet"], P["gold"], P["pink"]]
    out = []
    for _ in range(n):
        x, y = rng.uniform(4, w - 4), rng.uniform(ymin + 4, ymax)
        r = rng.choice([0.5, 0.6, 0.8, 0.9, 1.1, 1.3, 1.6])
        out.append(
            f'<circle class="tw" cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{rng.choice(tints)}" '
            f'style="animation-delay:-{rng.uniform(0, 6):.2f}s;animation-duration:{rng.uniform(2.5, 6.5):.2f}s"/>'
        )
    return "".join(out)


def sparkle(x, y, s, color, delay=0.0, dur=3.6):
    d = f"M0,{-s} Q0,0 {s},0 Q0,0 0,{s} Q0,0 {-s},0 Q0,0 0,{-s} Z"
    return (
        f'<g transform="translate({x},{y})"><path class="spark" d="{d}" fill="{color}" '
        f'style="animation-delay:-{delay:.2f}s;animation-duration:{dur:.2f}s"/></g>'
    )


def falling(rng, n, w, h, name="fall", drift=40):
    """Tiny stars that drift down the whole canvas."""
    css = (
        f".{name}{{animation:{name} linear infinite}}"
        f"@keyframes {name}{{0%{{transform:translate(0,-30px);opacity:0}}8%{{opacity:1}}"
        f"80%{{opacity:.85}}100%{{transform:translate({drift}px,{h + 30}px);opacity:0}}}}"
    )
    out = []
    for _ in range(n):
        x = rng.uniform(0, w)
        dur = rng.uniform(9, 20)
        r = rng.choice([0.6, 0.8, 1.0, 1.2, 1.5])
        col = rng.choice(["#ffffff", "#ffffff", P["cyan"], P["gold"], P["pink"]])
        out.append(
            f'<circle class="{name}" cx="{x:.1f}" cy="0" r="{r}" fill="{col}" '
            f'style="animation-duration:{dur:.2f}s;animation-delay:-{rng.uniform(0, dur):.2f}s"/>'
        )
    return css, "".join(out)


def shooting(spots, idp=""):
    out = []
    for x, y, delay, dur, length in spots:
        out.append(
            f'<g transform="translate({x},{y})"><g class="shoot" style="animation-delay:{delay}s;animation-duration:{dur}s">'
            f'<line x1="0" y1="0" x2="{-length}" y2="{-length / 2}" stroke="url(#tail{idp})" stroke-width="2" stroke-linecap="round"/>'
            f'<circle r="2.2" fill="#fff" filter="url(#glow{idp})"/></g></g>'
        )
    return "".join(out)


# ─────────────────────────── the developer ───────────────────────────
def developer():
    """Chibi dev sitting in a crescent moon with a laptop. 400x440 space.
    Styled after the profile photo: black quiff, thick brows, mustache +
    stubble, white shirt, maroon blazer."""
    defs = f"""
<radialGradient id="moon" cx=".35" cy=".3" r=".9">
  <stop offset="0" stop-color="#fffbe8"/><stop offset=".5" stop-color="{P['gold']}"/><stop offset="1" stop-color="#e9b85a"/>
</radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{P['gold']}" stop-opacity=".35"/>
  <stop offset=".55" stop-color="{P['violet']}" stop-opacity=".12"/><stop offset="1" stop-color="{P['violet']}" stop-opacity="0"/></radialGradient>
<radialGradient id="screen"><stop offset="0" stop-color="{P['cyan']}" stop-opacity=".45"/><stop offset="1" stop-color="{P['cyan']}" stop-opacity="0"/></radialGradient>
<linearGradient id="blazer" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34457a"/><stop offset="1" stop-color="#151c3d"/></linearGradient>
<linearGradient id="shade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b2f45"/><stop offset=".5" stop-color="#0d0f1c"/><stop offset="1" stop-color="#1c2033"/></linearGradient>
<linearGradient id="lid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d4380"/><stop offset="1" stop-color="#20244a"/></linearGradient>
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f5cba8"/><stop offset="1" stop-color="#e8b18c"/></linearGradient>
<mask id="crescent"><rect width="400" height="460" fill="#fff"/><circle cx="200" cy="262" r="112" fill="#000"/></mask>"""
    css = """
.bob{animation:bob 6s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}
.eye{transform-box:fill-box;transform-origin:center;animation:eye 5s infinite}
@keyframes eye{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
.hl{animation:hl 1.4s ease-in-out infinite}.hr{animation:hl 1.4s ease-in-out infinite;animation-delay:-.7s}
@keyframes hl{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
.glow{animation:glowp 3s ease-in-out infinite}
@keyframes glowp{0%,100%{opacity:.55}50%{opacity:1}}
.code{opacity:0;animation:rise 7s ease-out infinite}
@keyframes rise{0%{transform:translateY(0);opacity:0}12%{opacity:1}70%{opacity:.9}100%{transform:translateY(-190px);opacity:0}}
.head{transform-box:fill-box;transform-origin:50% 90%;animation:nod 8s ease-in-out infinite}
@keyframes nod{0%,100%{transform:rotate(0)}30%{transform:rotate(-3deg)}60%{transform:rotate(2deg)}}
"""
    code_bits = [
        (172, 250, "&lt;/&gt;", P["cyan"], 0.0, 15),
        (232, 250, "{ }", P["pink"], 1.4, 14),
        (150, 255, "def", P["violet"], 2.8, 13),
        (240, 255, "=&gt;", P["gold"], 4.2, 14),
        (196, 248, "py", P["cyan"], 5.6, 13),
    ]
    codes = "".join(
        f'<text class="code" x="{x}" y="{y}" fill="{c}" font-family="{MONO}" font-size="{fs}" font-weight="700" '
        f'style="animation-delay:{d}s">{t}</text>'
        for x, y, t, c, d, fs in code_bits
    )
    body = f"""
<circle cx="200" cy="300" r="190" fill="url(#halo)"/>
{codes}
<g class="bob">
  <!-- body -->
  <path d="M138,345 C136,270 148,226 176,210 L224,210 C252,226 264,270 262,345 Z" fill="url(#blazer)"/>
  <path d="M179,212 L221,212 L214,345 L186,345 Z" fill="#f6f7fc"/>
  <circle cx="200" cy="246" r="2.2" fill="#c9cde0"/><circle cx="200" cy="268" r="2.2" fill="#c9cde0"/>
  <path d="M177,214 L194,262 L186,312 L166,240 Z" fill="#10152e"/>
  <path d="M223,214 L206,262 L214,312 L234,240 Z" fill="#10152e"/>
  <path d="M222,252 L246,246" stroke="#0a0d20" stroke-width="4" stroke-linecap="round"/>
  <rect x="188" y="188" width="24" height="26" rx="8" fill="#d99f79"/>
  <path d="M184,205 L200,224 L176,230 Z" fill="#fff" stroke="#d6d9ea" stroke-width="1"/>
  <path d="M216,205 L200,224 L224,230 Z" fill="#fff" stroke="#d6d9ea" stroke-width="1"/>
  <!-- arms -->
  <path d="M152,228 C130,256 128,296 142,322 L159,315 C149,292 152,264 168,242 Z" fill="url(#blazer)"/>
  <path d="M248,228 C270,256 272,296 258,322 L241,315 C251,292 248,264 232,242 Z" fill="url(#blazer)"/>
  <path d="M140,334 C130,352 134,380 150,392 L250,392 C266,380 270,352 260,334 C236,328 164,328 140,334 Z" fill="#1e2350"/>
  <!-- screen light on face/chest -->
  <ellipse class="glow" cx="200" cy="232" rx="78" ry="58" fill="url(#screen)"/>
  <!-- laptop (lid back facing us) -->
  <rect x="148" y="262" width="104" height="70" rx="7" fill="url(#lid)" stroke="#6970b8" stroke-width="1.5"/>
  <text class="glow" x="200" y="304" text-anchor="middle" font-family="{MONO}" font-size="18" font-weight="700" fill="{P['cyan']}" filter="url(#glow)">&lt;/&gt;</text>
  <rect x="138" y="330" width="124" height="9" rx="4" fill="#4a508a"/>
  <g class="hl"><circle cx="150" cy="324" r="10.5" fill="url(#skin)"/></g>
  <g class="hr"><circle cx="250" cy="324" r="10.5" fill="url(#skin)"/></g>
  <!-- head -->
  <g class="head">
    <ellipse cx="153" cy="152" rx="7.5" ry="11" fill="#e8b08c"/><ellipse cx="247" cy="152" rx="7.5" ry="11" fill="#e8b08c"/>
    <circle cx="248" cy="161" r="2.6" fill="#0d0d14"/>
    <ellipse cx="200" cy="150" rx="47" ry="51" fill="url(#skin)"/>
    <!-- faded sides -->
    <path d="M150,150 C148,132 150,116 158,104 L166,112 C160,124 157,138 156,152 Z" fill="#3a3340" opacity=".55"/>
    <path d="M250,150 C252,132 250,116 242,104 L234,112 C240,124 243,138 244,152 Z" fill="#3a3340" opacity=".55"/>
    <!-- full short beard + goatee -->
    <path d="M153,150 C152,184 172,212 200,213 C228,212 248,184 247,150 C243,166 236,176 226,182 C220,174 210,171 200,172 C190,171 180,174 174,182 C164,176 157,166 153,150 Z" fill="#231816" opacity=".88"/>
    <path d="M190,190 Q200,200 210,190 L208,203 Q200,207 192,203 Z" fill="#231816" opacity=".6"/>
    <ellipse cx="171" cy="163" rx="6" ry="3.5" fill="#f29b8a" opacity=".3"/><ellipse cx="229" cy="163" rx="6" ry="3.5" fill="#f29b8a" opacity=".3"/>
    <!-- textured short top -->
    <path d="M153,130 C151,100 170,78 200,77 C230,78 249,100 247,130 C241,119 230,113 216,114 C206,108 190,109 180,115 C168,117 158,122 153,130 Z" fill="#15141c"/>
    <path d="M166,112 l7,-8 M180,107 l6,-8 M195,104 l5,-8 M210,105 l4,-8 M225,108 l3,-8 M236,114 l2,-7" stroke="#34334c" stroke-width="2.6" stroke-linecap="round"/>
    <!-- sunglasses resting on the head -->
    <path d="M160,92 Q200,74 240,92" stroke="#0d0f1c" stroke-width="3" fill="none"/>
    <rect x="164" y="74" width="30" height="17" rx="8" fill="url(#shade)" stroke="#0a0b14" stroke-width="2"/>
    <rect x="206" y="74" width="30" height="17" rx="8" fill="url(#shade)" stroke="#0a0b14" stroke-width="2"/>
    <path d="M194,81 Q200,77 206,81" stroke="#0a0b14" stroke-width="2.5" fill="none"/>
    <path d="M169,79 l8,0 M211,79 l8,0" stroke="{P['cyan']}" stroke-width="2" stroke-linecap="round" opacity=".7"/>
    <path d="M169,133 Q181,125 193,131" stroke="#1b1414" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M207,131 Q219,125 231,133" stroke="#1b1414" stroke-width="5" fill="none" stroke-linecap="round"/>
    <g class="eye"><ellipse cx="181" cy="147" rx="5.2" ry="6.4" fill="#1b1414"/><circle cx="183" cy="144.5" r="1.7" fill="#fff"/></g>
    <g class="eye"><ellipse cx="219" cy="147" rx="5.2" ry="6.4" fill="#1b1414"/><circle cx="221" cy="144.5" r="1.7" fill="#fff"/></g>
    <path d="M200,152 Q195.5,167 202,168" stroke="#c98a66" stroke-width="2" fill="none" stroke-linecap="round"/>
    <path d="M182,179 C189,172 197,172.5 200,175.5 C203,172.5 211,172 218,179 C210,179.5 204,179 200,178.5 C196,179 190,179.5 182,179 Z" fill="#1c1312"/>
    <path d="M190,185 Q200,192 210,185" stroke="#a65a4a" stroke-width="3" fill="none" stroke-linecap="round"/>
  </g>
  <!-- crescent moon cradle (front rim) -->
  <g mask="url(#crescent)">
    <circle cx="200" cy="320" r="115" fill="url(#moon)"/>
    <circle cx="152" cy="383" r="8" fill="#e3ad52" opacity=".55"/>
    <circle cx="240" cy="404" r="6" fill="#e3ad52" opacity=".55"/>
    <circle cx="286" cy="342" r="4.5" fill="#e3ad52" opacity=".55"/>
    <circle cx="200" cy="412" r="4" fill="#e3ad52" opacity=".45"/>
  </g>
</g>
{sparkle(92, 210, 7, P['gold'], 0.5)}{sparkle(318, 190, 9, P['cyan'], 1.8)}
{sparkle(330, 330, 5, P['pink'], 2.6)}{sparkle(70, 330, 5, P['violet'], 1.1)}
"""
    return defs, css, body


# ────────────────────────────── header ───────────────────────────────
def mountains(back_fill, front_fill, snow="#d6e4ff"):
    back = ("M0,425 L0,388 L70,372 L130,384 L200,364 L270,380 L340,356 L410,372 L470,346 L520,330 "
            "L560,300 L600,262 L628,232 L640,220 L648,232 L656,214 L672,240 L700,270 L740,290 L790,280 "
            "L850,305 L920,292 L990,318 L1060,300 L1130,326 L1200,312 L1200,425 Z")
    cap = ("M600,262 L628,232 L640,220 L648,232 L656,214 L672,240 L700,270 L686,262 L670,254 "
           "L657,262 L644,247 L631,258 L615,256 Z")
    front = ("M0,425 L0,402 L90,392 L160,400 L240,386 L330,398 L420,380 L500,394 L580,370 L640,388 "
             "L720,366 L800,384 L880,372 L960,390 L1040,376 L1120,392 L1200,382 L1200,425 Z")
    return back, cap, front, (
        f'<path d="{back}" fill="{back_fill}"/><path d="{cap}" fill="{snow}" opacity=".55"/>'
        f'<path d="{front}" fill="{front_fill}"/>'
    )


def header():
    W, H = 1200, 480
    rng = random.Random(7)
    dd, dcss, dbody = moon_photo()
    fcss, fall = falling(rng, 55, W, H)
    back, cap, front, mtn = mountains("url(#mback)", "#060a1c")
    roles = "".join(
        f'<text class="role r{i}" x="72" y="296" style="animation-delay:{i * 3}s" font-family="{SANS}" font-size="28" '
        f'font-weight="600" fill="{P["text"]}"><tspan fill="{P["cyan"]}" font-family="{MONO}">&gt;</tspan> {escape(r)}</text>'
        for i, r in enumerate(PROFILE["roles"])
    )
    x, chips = 72, ""
    for c in PROFILE["chips"]:
        cw = len(c) * 8.6 + 28
        chips += (f'<rect x="{x}" y="350" width="{cw:.0f}" height="30" rx="15" fill="#0c1838" fill-opacity=".85" stroke="{P["line"]}"/>'
                  f'<text x="{x + cw / 2:.0f}" y="370" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{P["soft"]}">{escape(c)}</text>')
        x += cw + 10
    shimmer = "".join(
        f'<rect class="sh" x="{sx}" y="{sy}" width="{sw}" height="1.6" rx="1" fill="{c}" style="animation-delay:-{d}s"/>'
        for sx, sy, sw, c, d in [(610, 440, 70, P["gold"], 0), (980, 452, 90, P["gold"], 1.2), (300, 446, 60, P["violet"], 2.1),
                                 (640, 462, 46, P["cyan"], .7), (1010, 468, 56, P["pink"], 1.8), (120, 458, 50, P["cyan"], 2.6)]
    )
    constellation = (
        f'<g opacity=".55"><polyline points="420,58 468,80 520,72 566,98 612,88 640,118 600,132" fill="none" '
        f'stroke="{P["violet"]}" stroke-width=".8" stroke-dasharray="3 4"/>'
        + "".join(f'<circle class="tw" cx="{a}" cy="{b}" r="2" fill="#fff" style="animation-delay:-{i * .7}s"/>'
                  for i, (a, b) in enumerate([(420, 58), (468, 80), (520, 72), (566, 98), (612, 88), (640, 118), (600, 132)]))
        + "</g>"
    )
    defs = sky_defs(W, H) + dd + f"""
<linearGradient id="name" gradientUnits="userSpaceOnUse" x1="72" y1="0" x2="560" y2="0">
  <stop offset="0" stop-color="{P['cyan']}"/><stop offset=".55" stop-color="{P['violet']}"/><stop offset="1" stop-color="{P['pink']}"/>
</linearGradient>
<linearGradient id="mback" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2b5e"/><stop offset="1" stop-color="#0c1433"/></linearGradient>
<linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1a44"/><stop offset="1" stop-color="#05061a"/></linearGradient>
<clipPath id="lakeclip"><rect x="0" y="425" width="{W}" height="{H - 425}"/></clipPath>"""
    css = dcss + fcss + """
.role{opacity:0;animation:role 9s ease-in-out infinite}
@keyframes role{0%{opacity:0;transform:translateY(14px)}4%{opacity:1;transform:translateY(0)}29%{opacity:1;transform:translateY(0)}33.3%{opacity:0;transform:translateY(-14px)}100%{opacity:0}}
.sh{animation:sh 3.5s ease-in-out infinite}
@keyframes sh{0%,100%{opacity:.15;transform:translateX(0)}50%{opacity:.8;transform:translateX(14px)}}
"""
    body = f"""
<g clip-path="url(#round)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{nebula([(280, 120, 260, 130, '#2b4bb8', .30), (960, 110, 240, 120, '#1e6fb8', .22), (700, 360, 320, 90, '#8a5a3c', .25), (80, 420, 200, 80, '#23409a', .25)])}
{stars(rng, 170, W, 420)}
{constellation}
{sparkle(560, 40, 6, P['gold'], .3)}{sparkle(760, 150, 8, '#fff', 1.4)}{sparkle(40, 220, 5, P['cyan'], 2.2)}{sparkle(1160, 60, 7, P['pink'], .9)}
{shooting([(80, 20, 0.5, 9, 140), (430, -10, 3.5, 11, 110), (700, 30, 6.5, 10, 160), (250, 120, 8.2, 12, 90)])}
{mtn}
<rect x="0" y="425" width="{W}" height="{H - 425}" fill="url(#lake)"/>
<g clip-path="url(#lakeclip)" opacity=".22"><g transform="translate(0,850) scale(1,-1)"><path d="{back}" fill="#2a3f88"/><path d="{cap}" fill="#d6e4ff"/></g></g>
{shimmer}
{fall}
<!-- text -->
<text x="72" y="92" font-family="{MONO}" font-size="18" fill="{P['cyan']}" letter-spacing="1">~/pokhara $ <tspan fill="{P['soft']}">whoami</tspan></text>
<rect class="blink" x="292" y="77" width="10" height="19" fill="{P['cyan']}"/>
<text x="68" y="172" font-family="{SANS}" font-size="84" font-weight="800" fill="url(#name)" filter="url(#glow)" letter-spacing="-1">{PROFILE['first']}</text>
<text x="68" y="252" font-family="{SANS}" font-size="84" font-weight="800" fill="{P['text']}" letter-spacing="-1">{PROFILE['last']}</text>
{roles}
<g font-family="{MONO}" font-size="15" fill="{P['muted']}">
  <path transform="translate(72,315)" d="M7,0 C3.1,0 0,3.1 0,7 C0,12 7,19 7,19 C7,19 14,12 14,7 C14,3.1 10.9,0 7,0 Z M7,9.5 A2.5,2.5 0 1 1 7,4.5 A2.5,2.5 0 1 1 7,9.5 Z" fill="{P['pink']}"/>
  <text x="94" y="330">{PROFILE['location']}  ·  <tspan fill="{P['soft']}">{PROFILE['site']}</tspan></text>
</g>
{chips}
<!-- developer on the moon -->
<g transform="translate(838,8) scale(.98)">{dbody}</g>
<rect x="0" y="{H - 5}" width="{W}" height="5" fill="url(#bar)"/>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="22" fill="none" stroke="{P['line']}" stroke-width="1.5"/>
"""
    return svg(W, H, defs, css, body, f"{PROFILE['first']} {PROFILE['last']} — Full-Stack Developer")


# ────────────────────────────── terminal ─────────────────────────────
def cutout_data_uri():
    """Background-removed illustration (made from assets/src/portrait-full.webp)."""
    import base64
    return "data:image/webp;base64," + base64.b64encode((OUT / "src" / "cutout.webp").read_bytes()).decode()


def moon_photo():
    """The uploaded illustration rising out of the crescent moon (400x440 space)."""
    dd, dcss, dbody = developer()
    head, rest = dbody.split("<!-- body -->", 1)
    _, moon = rest.split("<!-- crescent moon cradle (front rim) -->", 1)
    defs = dd + f"""
<filter id="rim" x="-20%" y="-20%" width="140%" height="140%">
  <feMorphology in="SourceAlpha" operator="dilate" radius="2.5" result="d"/>
  <feFlood flood-color="{P['violet']}" flood-opacity=".95"/><feComposite in2="d" operator="in" result="c"/>
  <feGaussianBlur in="c" stdDeviation="5" result="g"/>
  <feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<linearGradient id="fadeg" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/><stop offset=".97" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="fade"><rect x="0" y="0" width="400" height="358" fill="url(#fadeg)"/></mask>"""
    img = (f'<g mask="url(#fade)"><image href="{cutout_data_uri()}" x="68" y="58" width="264" height="300" '
           f'preserveAspectRatio="xMidYMax meet" filter="url(#rim)"/></g>')
    return defs, dcss, head + img + "<!-- crescent moon cradle (front rim) -->" + moon


def portrait_data_uri():
    """The illustrated photo, embedded so it renders inside the SVG on GitHub."""
    import base64
    data = (OUT / "src" / "portrait.webp").read_bytes()
    return "data:image/webp;base64," + base64.b64encode(data).decode()


def terminal():
    W, H = 1200, 470
    rng = random.Random(11)
    K, C, S, A, M, T, G = P["violet"], P["cyan"], P["gold"], P["pink"], P["muted"], P["text"], "#86efac"

    def attr(name, val):
        toks = [("    ", T), (f"{name:<10}", A), ("= ", M)]
        if isinstance(val, list):
            toks.append(("[", M))
            for i, v in enumerate(val):
                toks.append((f'"{v}"', S))
                if i < len(val) - 1:
                    toks.append((", ", M))
            toks.append(("]", M))
        else:
            toks.append((f'"{val}"', S))
        return toks

    lines = [
        [("$ ", C), ("cat ", T), ("about_me.py", A)],
        [("class ", K), ("Pariwartan", C), ("(", M), ("FullStackDeveloper", C), ("):", M)],
        attr("home", "Pokhara, Nepal"),
        attr("degree", "BIM · TU · CGPA 3.84"),
        attr("now", "ICT Helpdesk @ UNDP + freelance dev"),
        attr("backend", ["Python", "Django", "DRF", "Laravel"]),
        attr("frontend", ["React", "Next.js", "JavaScript"]),
        attr("motto", "Chase your dream. Then ship it."),
        [(">>> ", C), ("Pariwartan", C), ("().", M), ("say_hi", A), ("()", M)],
        [("'Namaste! Let us build something that lights up the sky.'", G)],
    ]
    WX, WY = 400, 30                      # terminal window origin (portrait sits on the left)
    WW, WH = W - WX - 40, H - 60
    X0, Y0, LH, FS, CW = WX + 30, 112, 29, 16.5, 10.1
    cycle, t = 22.0, 0.6
    rows, covers, kf = [], [], []
    for i, toks in enumerate(lines):
        y = Y0 + i * LH
        spans = "".join(f'<tspan fill="{c}">{escape(s)}</tspan>' for s, c in toks)
        rows.append(f'<text x="{X0}" y="{y}" xml:space="preserve">{spans}</text>')
        n = sum(len(s) for s, _ in toks)
        width = n * CW + 24
        dur = max(0.4, n * 0.035)
        s, e = t / cycle * 100, (t + dur) / cycle * 100
        t += dur + (0.5 if i in (0, 7, 8) else 0.15)
        kf.append(
            f"@keyframes l{i}{{0%{{transform:translateX(0)}}{s:.2f}%{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
            f"{e:.2f}%{{transform:translateX({width:.0f}px)}}95%{{transform:translateX({width:.0f}px)}}95.5%,100%{{transform:translateX(0)}}}}"
            f".c{i}{{animation:l{i} {cycle}s linear infinite}}"
        )
        covers.append(f'<rect class="cover c{i}" x="{X0 - 4}" y="{y - FS - 4}" width="{width:.0f}" height="{LH}" fill="{P["card"]}"/>')
    ycur = Y0 + len(lines) * LH
    kf.append("""
.orbit{transform-origin:200px 200px;animation:spin 26s linear infinite}
.orbit2{transform-origin:200px 200px;animation:spin 40s linear infinite reverse}
@keyframes spin{to{transform:rotate(360deg)}}
.ring{animation:glowp 4s ease-in-out infinite}
@keyframes glowp{0%,100%{opacity:.6}50%{opacity:1}}""")
    photo = portrait_data_uri()
    defs = sky_defs(W, H) + f"""<clipPath id="win"><rect x="{WX}" y="{WY + 32}" width="{WW}" height="{WH - 32}"/></clipPath>
<clipPath id="face"><circle cx="200" cy="200" r="128"/></clipPath>"""
    body = f"""
<g clip-path="url(#round)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{nebula([(200, 200, 200, 160, '#2b4bb8', .45), (1080, 400, 240, 90, '#1e6fb8', .3)])}
{stars(rng, 90, W, H - 6)}
{shooting([(60, -10, 1.5, 12, 120), (720, -20, 7.0, 13, 150)])}
<!-- portrait -->
<circle class="ring" cx="200" cy="200" r="137" fill="none" stroke="url(#bar)" stroke-width="4" filter="url(#glow)"/>
<image href="{photo}" x="72" y="72" width="256" height="256" clip-path="url(#face)" preserveAspectRatio="xMidYMid slice"/>
<g class="orbit"><circle cx="200" cy="200" r="156" fill="none" stroke="{P['violet']}" stroke-opacity=".45" stroke-dasharray="2 7"/>
  <circle cx="200" cy="44" r="6" fill="{P['gold']}" filter="url(#glow)"/></g>
<g class="orbit2"><circle cx="356" cy="200" r="4" fill="{P['cyan']}" filter="url(#glow)"/><circle cx="90" cy="310" r="3" fill="{P['pink']}"/></g>
<text x="200" y="398" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="800" fill="{P['text']}">{PROFILE['first']} {PROFILE['last']}</text>
<text x="200" y="426" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{P['muted']}">Full-Stack Developer · <tspan fill="{P['pink']}">{PROFILE['location'].split(',')[0]}</tspan></text>
<!-- terminal -->
<rect x="{WX}" y="{WY}" width="{WW}" height="{WH}" rx="16" fill="{P['card']}" stroke="{P['line']}" stroke-width="1.5"/>
<path d="M{WX},{WY + 16} a16,16 0 0 1 16,-16 h{WW - 32} a16,16 0 0 1 16,16 v16 h-{WW} Z" fill="#0f1b45"/>
<circle cx="{WX + 28}" cy="{WY + 17}" r="6.5" fill="#ff6b81"/><circle cx="{WX + 50}" cy="{WY + 17}" r="6.5" fill="{P['gold']}"/><circle cx="{WX + 72}" cy="{WY + 17}" r="6.5" fill="#86efac"/>
<text x="{WX + WW / 2}" y="{WY + 22}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{P['muted']}">pariwartan@pokhara: ~/about</text>
<g font-family="{MONO}" font-size="{FS}">{''.join(rows)}</g>
<g clip-path="url(#win)">{''.join(covers)}</g>
<text x="{X0}" y="{ycur}" font-family="{MONO}" font-size="{FS}" fill="{C}">$ </text>
<rect class="blink" x="{X0 + 21}" y="{ycur - 15}" width="10" height="19" fill="{C}"/>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="22" fill="none" stroke="{P['line']}" stroke-width="1.5"/>
"""
    return svg(W, H, defs, "".join(kf), body, "About Pariwartan — typed in a terminal")


# ────────────────────────────── titles ───────────────────────────────
def title(text):
    W, H = 1200, 72
    tw = len(text) * 19 + 64
    defs = f"""<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3d6fe8"/><stop offset="1" stop-color="#d9844f"/></linearGradient>
<linearGradient id="tl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3d6fe8" stop-opacity=".8"/><stop offset="1" stop-color="#d9844f" stop-opacity="0"/></linearGradient>"""
    body = f"""
{sparkle(22, 38, 14, '#3d6fe8', 0, 4)}{sparkle(44, 20, 6, '#5aa9ff', 1.5, 3)}
<text x="58" y="50" font-family="{SANS}" font-size="34" font-weight="800" fill="url(#tg)">{escape(text)}</text>
<rect x="{tw}" y="37" width="{W - tw - 10}" height="2" rx="1" fill="url(#tl)"/>
<circle class="tw" cx="{tw + 120}" cy="38" r="3" fill="#5aa9ff"/>"""
    return svg(W, H, defs, "", body, text)


# ────────────────────────────── projects ─────────────────────────────
def project(slug, name, accent, desc, tags, seed):
    W, H = 600, 230
    rng = random.Random(seed)
    lines = textwrap.wrap(desc, 50)
    desc_svg = "".join(f'<text x="34" y="{116 + i * 26}">{escape(l)}</text>' for i, l in enumerate(lines[:3]))
    x, chips = 34, ""
    for t in tags:
        cw = len(t) * 8.4 + 26
        chips += (f'<rect x="{x}" y="182" width="{cw:.0f}" height="28" rx="14" fill="{accent}" fill-opacity=".12" stroke="{accent}" stroke-opacity=".5"/>'
                  f'<text x="{x + cw / 2:.0f}" y="201" text-anchor="middle" font-family="{MONO}" font-size="13.5" fill="{accent}">{escape(t)}</text>')
        x += cw + 8
    defs = sky_defs(W, H, "") + f"""<linearGradient id="cardg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1638"/><stop offset="1" stop-color="#14224f"/></linearGradient>"""
    body = f"""
<g clip-path="url(#round)">
<rect width="{W}" height="{H}" fill="url(#cardg)"/>
{nebula([(560, 20, 160, 80, accent, .18)])}
{stars(rng, 34, W, H - 4)}
{shooting([(220, -10, round(rng.uniform(0, 8), 1), 12, 90)])}
<rect x="0" y="0" width="5" height="{H}" fill="{accent}"/>
{sparkle(46, 52, 12, accent, rng.uniform(0, 3))}
<text x="70" y="64" font-family="{SANS}" font-size="31" font-weight="800" fill="{P['text']}">{escape(name)}</text>
<text x="{W - 34}" y="62" text-anchor="end" font-family="{SANS}" font-size="26" fill="{accent}">↗</text>
<g font-family="{SANS}" font-size="18" fill="{P['soft']}">{desc_svg}</g>
{chips}
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="22" fill="none" stroke="{P['line']}" stroke-width="1.5"/>
"""
    return svg(W, H, defs, "", body, f"{name} — {desc}")


# ────────────────────────────── footer ───────────────────────────────
def footer():
    W, H = 1200, 260
    rng = random.Random(23)
    fcss, fall = falling(rng, 35, W, H, "fall2", 30)
    defs = sky_defs(W, H) + """<linearGradient id="fm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2b5e"/><stop offset="1" stop-color="#0c1433"/></linearGradient>"""
    body = f"""
<g clip-path="url(#round)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{nebula([(600, 230, 420, 90, '#8a5a3c', .3), (200, 60, 200, 80, '#2b4bb8', .3)])}
{stars(rng, 110, W, 230)}
{shooting([(120, -10, 1, 9, 130), (640, -20, 5, 10, 150)])}
<g transform="translate(0,96) scale(1,.38)">{mountains('url(#fm)', '#060a1c')[3]}</g>
<rect x="0" y="255" width="{W}" height="5" fill="url(#bar)"/>
{fall}
<text x="{W / 2}" y="92" text-anchor="middle" font-family="{SANS}" font-size="36" font-weight="800" fill="{P['text']}">Thanks for stopping by <tspan fill="{P['gold']}">✦</tspan></text>
<text x="{W / 2}" y="132" text-anchor="middle" font-family="{MONO}" font-size="17" fill="{P['soft']}">Let's build something that lights up the sky.</text>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="22" fill="none" stroke="{P['line']}" stroke-width="1.5"/>
"""
    return svg(W, H, defs, fcss, body, "Thanks for visiting")


def avatar_only():
    dd, dcss, dbody = developer()
    W, H = 400, 440
    rng = random.Random(5)
    defs = sky_defs(W, H) + dd
    body = f"""<g clip-path="url(#round)"><rect width="{W}" height="{H}" fill="url(#sky)"/>
{nebula([(200, 140, 160, 120, '#2b4bb8', .3)])}{stars(rng, 50, W, H)}{dbody}</g>"""
    return svg(W, H, defs, dcss, body, "Animated developer avatar")


# ─────────────────────────── CV sections ────────────────────────────
def panel(W, H, seed, inner, label, css="", extra_defs=""):
    """Shared night-sky card used by every CV section."""
    rng = random.Random(seed)
    body = f"""
<g clip-path="url(#round)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{nebula([(W * .15, 40, 260, 90, '#2b4bb8', .35), (W * .85, H - 30, 280, 90, '#1e6fb8', .28)])}
{stars(rng, int(W * H / 5200), W, H - 6)}
{shooting([(rng.uniform(80, W * .6), -10, round(rng.uniform(0, 7), 1), 12, 120)])}
{inner}
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="22" fill="none" stroke="{P['line']}" stroke-width="1.5"/>"""
    rise = (".rise{opacity:0;animation:rise 1s ease-out forwards}"
            "@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}"
            ".pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-in-out infinite}"
            "@keyframes pulse{0%,100%{transform:scale(1);opacity:.9}50%{transform:scale(1.6);opacity:.35}}"
            "@media (prefers-reduced-motion:reduce){.rise{opacity:1}}")
    defs = sky_defs(W, H) + f"""<linearGradient id="num" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{P['text']}"/><stop offset=".5" stop-color="{P['cyan']}"/><stop offset="1" stop-color="{P['gold']}"/></linearGradient>""" + extra_defs
    return svg(W, H, defs, rise + css, body, label)


def impact():
    W, H, n = 1200, 180, len(IMPACT)
    gap, x0 = 14, 30
    tw = (W - 2 * x0 - gap * (n - 1)) / n
    tiles = ""
    for i, (num, lab) in enumerate(IMPACT):
        x = x0 + i * (tw + gap)
        tiles += (f'<g class="rise" style="animation-delay:{i * .15:.2f}s">'
                  f'<rect x="{x:.0f}" y="28" width="{tw:.0f}" height="124" rx="16" fill="{P["card"]}" fill-opacity=".82" stroke="{P["line"]}"/>'
                  f'<text x="{x + tw / 2:.0f}" y="94" text-anchor="middle" font-family="{SANS}" font-size="48" font-weight="800" fill="url(#num)">{escape(num)}</text>'
                  f'<text x="{x + tw / 2:.0f}" y="126" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{P["soft"]}">{escape(lab)}</text></g>')
    return panel(W, H, 31, tiles, "Impact: " + ", ".join(f"{a} {b}" for a, b in IMPACT))


def timeline():
    W, row = 1200, 122
    H = 44 + row * len(EXPERIENCE)
    items = f'<rect x="78" y="44" width="2" height="{row * (len(EXPERIENCE) - 1) + 8}" fill="{P["line"]}"/>'
    for i, (when, role, org, desc, c) in enumerate(EXPERIENCE):
        y = 60 + i * row
        edu = i == len(EXPERIENCE) - 1
        items += (f'<g class="rise" style="animation-delay:{i * .25:.2f}s">'
                  f'<circle class="pulse" cx="79" cy="{y}" r="9" fill="{c}" opacity=".5"/>'
                  f'<circle cx="79" cy="{y}" r="{7 if not edu else 8}" fill="{c}" stroke="{P["sky1"]}" stroke-width="3"/>'
                  f'<text x="112" y="{y + 7}" font-family="{SANS}" font-size="25" font-weight="800" fill="{P["text"]}">{escape(role)}</text>'
                  f'<text x="{W - 50}" y="{y + 6}" text-anchor="end" font-family="{MONO}" font-size="15" fill="{c}">{escape(when)}</text>'
                  f'<text x="112" y="{y + 36}" font-family="{SANS}" font-size="17" font-weight="600" fill="{c}">{escape(org)}</text>'
                  f'<text x="112" y="{y + 64}" font-family="{SANS}" font-size="17" fill="{P["soft"]}">{escape(desc)}</text></g>')
    return panel(W, H, 41, items, "Experience and education: " + "; ".join(f"{r}, {o} ({w})" for w, r, o, _, _ in EXPERIENCE))


def toolkit():
    W, row = 1200, 66
    H = 34 + row * len(TOOLKIT)
    rows = ""
    accents = [P["cyan"], P["gold"], P["violet"], P["pink"]]
    for i, (lab, items) in enumerate(TOOLKIT):
        y, c = 40 + i * row, accents[i % len(accents)]
        rows += f'<text x="44" y="{y + 26}" font-family="{MONO}" font-size="16" font-weight="700" fill="{c}">{escape(lab)}</text>'
        x = 240
        for j, it in enumerate(items):
            cw = len(it) * 9.4 + 32
            rows += (f'<g class="rise" style="animation-delay:{(i * 6 + j) * .05:.2f}s">'
                     f'<rect x="{x:.0f}" y="{y}" width="{cw:.0f}" height="38" rx="19" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-opacity=".45"/>'
                     f'<text x="{x + cw / 2:.0f}" y="{y + 25}" text-anchor="middle" font-family="{MONO}" font-size="15.5" fill="{P["text"]}">{escape(it)}</text></g>')
            x += cw + 10
    return panel(W, H, 51, rows, "Toolkit: " + "; ".join(f"{a}: {', '.join(b)}" for a, b in TOOLKIT))


def recognition():
    W = 1200
    H = 96 + max(len(AWARDS) * 62, len(LEADERSHIP) * 92)
    L = (f'<text x="44" y="58" font-family="{MONO}" font-size="16" font-weight="700" fill="{P["gold"]}" letter-spacing="2">HONOURS &amp; AWARDS</text>'
         f'<text x="640" y="58" font-family="{MONO}" font-size="16" font-weight="700" fill="{P["cyan"]}" letter-spacing="2">LEADERSHIP</text>'
         f'<rect x="610" y="40" width="1.5" height="{H - 70}" fill="{P["line"]}"/>')
    for i, (t, sub, c) in enumerate(AWARDS):
        y = 100 + i * 62
        L += (f'<g class="rise" style="animation-delay:{i * .12:.2f}s">{sparkle(56, y - 6, 10, c, i * .5)}'
              f'<text x="80" y="{y}" font-family="{SANS}" font-size="20" font-weight="800" fill="{P["text"]}">{escape(t)}</text>'
              f'<text x="80" y="{y + 24}" font-family="{SANS}" font-size="15" fill="{P["soft"]}">{escape(sub)}</text></g>')
    for i, (t, org, when) in enumerate(LEADERSHIP):
        y = 100 + i * 92
        L += (f'<g class="rise" style="animation-delay:{.3 + i * .15:.2f}s">'
              f'<rect x="640" y="{y - 22}" width="4" height="56" rx="2" fill="{P["cyan"]}"/>'
              f'<text x="660" y="{y}" font-family="{SANS}" font-size="20" font-weight="800" fill="{P["text"]}">{escape(t)}</text>'
              f'<text x="{W - 44}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="14" fill="{P["cyan"]}">{escape(when)}</text>'
              f'<text x="660" y="{y + 26}" font-family="{SANS}" font-size="15" fill="{P["soft"]}">{escape(org)}</text></g>')
    return panel(W, H, 61, L, "Honours: " + "; ".join(a[0] for a in AWARDS) + ". Leadership: " + "; ".join(l[0] for l in LEADERSHIP))


TITLES = [("about", "01 · About Me"), ("impact", "02 · Impact"), ("journey", "03 · Experience & Education"),
          ("projects", "04 · Selected Work"), ("stack", "05 · Toolkit"), ("recognition", "06 · Recognition & Leadership"),
          ("publications", "07 · Publications"), ("stats", "08 · GitHub Constellation"), ("connect", "09 · Let's Connect")]


def main():
    (OUT / "titles").mkdir(parents=True, exist_ok=True)
    (OUT / "projects").mkdir(parents=True, exist_ok=True)
    files = {
        "header.svg": header(),
        "about.svg": terminal(),
        "impact.svg": impact(),
        "journey.svg": timeline(),
        "toolkit.svg": toolkit(),
        "recognition.svg": recognition(),
        "footer.svg": footer(),
        "developer.svg": avatar_only(),
    }
    for slug, t in TITLES:
        files[f"titles/{slug}.svg"] = title(t)
    for i, (slug, *rest) in enumerate(PROJECTS):
        files[f"projects/{slug}.svg"] = project(slug, *rest, seed=100 + i)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
        print(f"  wrote assets/{name}  ({len(content) / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
