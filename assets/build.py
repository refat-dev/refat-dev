"""
Generates the profile artwork in the CodevWare look (ink, paper, coral, cobalt).
Every picture has a dark and a light version; README.md picks one with <picture> and
prefers-color-scheme, so it matches the visitor's GitHub theme.
Run:  python3 assets/build.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "'Satoshi','Inter','Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'Geist Mono','JetBrains Mono',ui-monospace,Menlo,Consolas,monospace"
CORAL, COBALT, SUN, MINT = "#ff5a36", "#2e4bff", "#ffc83d", "#19a974"
THEMES = {
    "dark": {"bg": "#0d0d10", "card": "#17171c", "ink": "#f3efe6", "muted": "#a29f97", "line": "rgba(243,239,230,0.14)"},
    "light": {"bg": "#f3efe6", "card": "#fbf9f4", "ink": "#0f0f12", "muted": "#6c6a63", "line": "rgba(15,15,18,0.14)"},
}
LOGO = (f'<path d="M13 7 4 16l9 9" fill="none" stroke="{CORAL}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M19 25 28 7" fill="none" stroke="{COBALT}" stroke-width="3.4" stroke-linecap="round"/>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def pill(x, y, text, t, fill=None, color=None, size=15, pad=16, mono=False):
    w = int(len(text) * size * (0.62 if mono else 0.58)) + pad * 2
    fill = fill or "rgba(255,90,54,0.14)"
    color = color or CORAL
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{size * 2.2:.0f}" rx="{size * 1.1:.0f}" fill="{fill}"/>'
            f'<text x="{w / 2}" y="{size * 1.45:.0f}" text-anchor="middle" font-family="{MONO if mono else FONT}" font-size="{size}" font-weight="600" fill="{color}">{esc(text)}</text></g>'), w


def header(t, name):
    chips, x = [], 60
    for i, (label, col) in enumerate([("HTML", CORAL), ("CSS", COBALT), ("JavaScript", SUN), ("Next.js", t["ink"]), ("WordPress", MINT)]):
        w = len(label) * 10 + 44
        chips.append(f'<g class="chip" style="animation-delay:{i * 0.12:.2f}s"><rect x="{x}" y="300" width="{w}" height="40" rx="20" fill="none" stroke="{t["line"]}"/>'
                     f'<circle cx="{x + 20}" cy="320" r="5" fill="{col}"/><text x="{x + 32}" y="325" font-family="{FONT}" font-size="15" font-weight="600" fill="{t["ink"]}">{label}</text></g>')
        x += w + 10
    eyebrow, _ = pill(60, 92, "Web developer · Bangladesh", t)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380" role="img" aria-label="MD Refat Sheikh, web developer">
<style>
  .glow {{ animation: drift 9s ease-in-out infinite alternate; transform-origin: 980px 120px; }}
  @keyframes drift {{ to {{ transform: translate(-60px, 40px) scale(1.15); }} }}
  .rise {{ animation: rise .9s cubic-bezier(.2,.8,.2,1) both; }}
  .rise2 {{ animation: rise .9s .15s cubic-bezier(.2,.8,.2,1) both; }}
  .chip {{ animation: rise .7s cubic-bezier(.2,.8,.2,1) both; }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(18px); }} }}
  @media (prefers-reduced-motion: reduce) {{ .glow, .rise, .rise2, .chip {{ animation: none; }} }}
</style>
<defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{CORAL}" stop-opacity=".55"/><stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></radialGradient>
<radialGradient id="b" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{COBALT}" stop-opacity=".35"/><stop offset="1" stop-color="{COBALT}" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="1200" height="380" rx="28"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="1200" height="380" fill="{t["bg"]}"/>
<circle class="glow" cx="980" cy="120" r="260" fill="url(#g)"/>
<circle cx="1120" cy="360" r="200" fill="url(#b)"/>
<g transform="translate(60 34)"><svg width="30" height="30" viewBox="0 0 32 32">{LOGO}</svg>
<text x="42" y="22" font-family="{FONT}" font-size="20" font-weight="900" letter-spacing="-0.5" fill="{t["ink"]}">refat<tspan fill="{CORAL}">-dev</tspan></text></g>
<text x="1140" y="56" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["muted"]}">building CodevWare</text>
{eyebrow}
<text class="rise" x="56" y="208" font-family="{FONT}" font-size="92" font-weight="900" letter-spacing="-4" fill="{t["ink"]}">{esc(name)}<tspan fill="{CORAL}">.</tspan></text>
<text class="rise2" x="58" y="282" font-family="{FONT}" font-size="58" font-weight="800" letter-spacing="-2.5" fill="none" stroke="{t["ink"]}" stroke-width="1.6">builds for the web.</text>
{"".join(chips)}
</g></svg>'''


def heading(t, eyebrow, title):
    p, _ = pill(0, 0, eyebrow, t, size=20, pad=20)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="130" viewBox="0 0 900 130" role="img" aria-label="{esc(title)}">
{p}<text x="0" y="116" font-family="{FONT}" font-size="58" font-weight="900" letter-spacing="-2" fill="{t["ink"]}">{esc(title)}<tspan fill="{CORAL}">.</tspan></text></svg>'''


def spotlight(t):
    tag, _ = pill(44, 40, "Currently building", t, fill="rgba(255,90,54,0.16)", size=13, pad=14)
    steps = ["Niche", "Platform", "Dashboard", "Design", "Builder", "SEO", "Launch"]
    x, row = 44, []
    for i, s in enumerate(steps):
        w = len(s) * 9 + 36
        row.append(f'<rect x="{x}" y="226" width="{w}" height="34" rx="17" fill="{CORAL if i == 4 else "none"}" stroke="{CORAL if i == 4 else t["line"]}"/>'
                   f'<text x="{x + w / 2}" y="248" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="600" fill="{"#fff" if i == 4 else t["ink"]}">{s}</text>')
        x += w + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-label="CodevWare, a selection-based no-code website builder">
<defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{CORAL}" stop-opacity=".4"/><stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="1200" height="300" rx="28"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1200" height="300" fill="{t["card"]}"/><rect x=".75" y=".75" width="1198.5" height="298.5" rx="27.5" fill="none" stroke="{t["line"]}"/>
<circle cx="1080" cy="60" r="240" fill="url(#g)"/>
{tag}
<g transform="translate(44 92)"><svg width="44" height="44" viewBox="0 0 32 32">{LOGO}</svg></g>
<text x="100" y="128" font-family="{FONT}" font-size="54" font-weight="900" letter-spacing="-2.4" fill="{t["ink"]}">Codev<tspan fill="{CORAL}">Ware</tspan></text>
<text x="46" y="182" font-family="{FONT}" font-size="21" fill="{t["muted"]}">A selection-based no-code website builder: answer simple questions, get a real Next.js,</text>
<text x="46" y="208" font-family="{FONT}" font-size="21" fill="{t["muted"]}">WordPress or Shopify project you own.</text>
{"".join(row)}
<text x="1156" y="250" text-anchor="end" font-family="{FONT}" font-size="17" font-weight="700" fill="{CORAL}">See the project →</text>
</g></svg>'''


def footer(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="170" viewBox="0 0 1200 170" role="img" aria-label="Have a project in mind? Let's build it.">
<defs><clipPath id="c"><rect width="1200" height="170" rx="28"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1200" height="170" fill="{CORAL}"/>
<text x="56" y="82" font-family="{FONT}" font-size="46" font-weight="900" letter-spacing="-2" fill="#fff">Have a project in mind?</text>
<text x="58" y="126" font-family="{FONT}" font-size="22" fill="#fff" fill-opacity=".85">Let's build something great together.</text>
<g transform="translate(1000 58)"><rect width="150" height="54" rx="27" fill="{t["bg"] if t["bg"] == "#0d0d10" else "#0f0f12"}"/>
<text x="75" y="34" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="700" fill="#f3efe6">Say hello →</text></g>
</g></svg>'''


SECTIONS = {"about": ("About", "Hi, I'm Refat"), "stack": ("Tech stack", "What I work with"), "work": ("Featured work", "Live demos"),
            "services": ("Services", "What I can build for you"), "stats": ("Activity", "GitHub stats")}

for mode, t in THEMES.items():
    out = {f"header-{mode}.svg": header(t, "MD Refat Sheikh"), f"codevware-{mode}.svg": spotlight(t), f"footer-{mode}.svg": footer(t)}
    for k, (e, ti) in SECTIONS.items():
        out[f"h-{k}-{mode}.svg"] = heading(t, e, ti)
    for name, svg in out.items():
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            f.write(svg)
print("ok")
