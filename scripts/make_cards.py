"""Draw the Windows XP style images for the profile README.

Edit the text in ABOUT, TOOLS and TITLES below, then run:
    python scripts/make_cards.py

Writes into assets/:
    about.svg, about-dark.svg          about_me card (day / night desktop)
    toolbox.svg, toolbox-dark.svg      toolbox card
    title-<name>.svg                   XP title bars for the sections with links
    banner-xp-dark.svg                 night version of banner-xp.svg
Uses only the Python standard library.
"""

from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"
W = 1000

ABOUT = [
    ("C:\\> whoami", ""),
    ("name", "Pham Minh Tam (aka Alice)"),
    ("role", "urban studies researcher"),
    ("based in", "Ho Chi Minh City, Vietnam"),
    ("research", "public transport, urban networks, policy-making"),
    ("also into", "urban planning, human mobility, governance,"),
    ("", "population & land law"),
    ("off-duty", "life adventures + photography"),
    ("fun fact", "this page is always under construction"),
]

TOOLS = ["Python", "OSMnx", "GeoPandas", "Pandas", "QGIS", "Rhino + UNA",
         "Space Syntax", "GTFS", "Jupyter", "Git"]
PILLS = ["#7a3cff", "#ff4fb8", "#33c8f0", "#7ad600", "#ff8a00"]

# file name -> text on the title bar
TITLES = {
    "projects": "projects.exe",
    "publications": "publications.bib",
    "latest-post": "latest_post.txt",
    "bookmarks": "bookmarks.htm",
    "stats": "stats.dat",
    "connect": "connect.lnk",
    "hit-counter": "hit_counter.cgi",
}

DAY = dict(sky=("#0a4fd0", "#4f9cf0", "#c4e3ff"), hill=("#8be043", "#4fae25", "#2a7a16"),
           cloud="#ffffff", body="#ece9d8", panel="#ffffff", ink="#1a1a4a", key="#b0127a", edge="#7f9db9")
NIGHT = dict(sky=("#030a26", "#13286a", "#3a2a6e"), hill=("#2f6e22", "#1c4a14", "#0d2a09"),
             cloud="#8fa3d9", body="#2a2d4f", panel="#14163a", ink="#eef0ff", key="#ff9fd6", edge="#4a5a9c")

STYLE = """<style>
  .ui{font-family:Tahoma,Verdana,"Segoe UI",sans-serif}
  .mono{font-family:"Courier New",Courier,monospace}
  .tw{animation:tw 1.6s ease-in-out infinite}.d1{animation-delay:.8s}
  @keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}
</style>"""


def defs(p):
    s, h = p["sky"], p["hill"]
    return f"""<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{s[0]}"/><stop offset=".6" stop-color="{s[1]}"/><stop offset="1" stop-color="{s[2]}"/></linearGradient>
  <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{h[0]}"/><stop offset=".5" stop-color="{h[1]}"/><stop offset="1" stop-color="{h[2]}"/></linearGradient>
  <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d95ff"/><stop offset=".12" stop-color="#0a5ee8"/><stop offset=".8" stop-color="#0050dc"/><stop offset="1" stop-color="#003fb8"/></linearGradient>
  <filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="drop"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-color="#00205a" flood-opacity=".45"/></filter>
</defs>"""


def desktop(h, p, night):
    """Sky, clouds or stars, and two rolling hills."""
    out = [f'<rect width="{W}" height="{h}" rx="14" fill="url(#sky)"/>']
    if night:
        stars = [(60, 30), (180, 70), (330, 22), (470, 55), (610, 28), (760, 64), (900, 26), (960, 90), (40, 120), (930, 150)]
        out += [f'<circle cx="{x}" cy="{y}" r="1.6" fill="#fff" class="tw{" d1" if i % 2 else ""}"/>' for i, (x, y) in enumerate(stars)]
        out.append('<circle cx="905" cy="48" r="16" fill="#fff6c9"/><circle cx="912" cy="42" r="14" fill="url(#sky)"/>')
    out.append(f'<g fill="{p["cloud"]}" filter="url(#soft)" opacity="{.35 if night else .85}">'
               '<ellipse cx="110" cy="50" rx="90" ry="20"/><ellipse cx="860" cy="70" rx="110" ry="22"/></g>')
    out.append(f'<path d="M0 {h - 70} Q 260 {h - 120} 560 {h - 80} Q 800 {h - 55} {W} {h - 95} V{h - 14} Q{W} {h} {W - 14} {h} H14 Q0 {h} 0 {h - 14} Z" fill="url(#hill)" opacity=".75"/>')
    out.append(f'<path d="M0 {h - 45} Q 300 {h - 105} 640 {h - 55} Q 840 {h - 30} {W} {h - 60} V{h - 14} Q{W} {h} {W - 14} {h} H14 Q0 {h} 0 {h - 14} Z" fill="url(#hill)"/>')
    return "\n".join(out)


def window(x, y, w, h, title, p):
    """An XP style window frame; returns SVG and the inner panel's box."""
    r = x + w
    svg = f"""<g filter="url(#drop)">
  <path d="M{x + 10} {y} H{r - 10} A10 10 0 0 1 {r} {y + 10} V{y + h} H{x} V{y + 10} A10 10 0 0 1 {x + 10} {y} Z" fill="#0a5ee8"/>
  <rect x="{x + 4}" y="{y + 30}" width="{w - 8}" height="{h - 34}" fill="{p['body']}"/>
</g>
<path d="M{x + 10} {y} H{r - 10} A10 10 0 0 1 {r} {y + 10} V{y + 30} H{x} V{y + 10} A10 10 0 0 1 {x + 10} {y} Z" fill="url(#bar)"/>
<rect x="{x + 12}" y="{y + 8}" width="16" height="14" rx="2" fill="#fff" stroke="#9cc3ff"/><rect x="{x + 12}" y="{y + 8}" width="16" height="4" fill="#ff4fb8"/>
<text x="{x + 36}" y="{y + 21}" class="ui" font-size="14" font-weight="bold" fill="#fff" stroke="#00267a" stroke-width=".6">{escape(title)}</text>
{buttons(r, y + 5)}
<rect x="{x + 12}" y="{y + 40}" width="{w - 24}" height="{h - 52}" fill="{p['panel']}" stroke="{p['edge']}"/>"""
    return svg, (x + 12, y + 40, w - 24, h - 52)


def buttons(right, y):
    return f"""<g stroke="#fff" stroke-width="1.5">
  <rect x="{right - 76}" y="{y}" width="20" height="20" rx="3" fill="#2a6cf0"/><path d="M{right - 71} {y + 14} h9"/>
  <rect x="{right - 52}" y="{y}" width="20" height="20" rx="3" fill="#2a6cf0"/><rect x="{right - 47}" y="{y + 5}" width="10" height="9" fill="none"/>
  <rect x="{right - 28}" y="{y}" width="20" height="20" rx="3" fill="#e0442b"/><path d="M{right - 23} {y + 5} l10 10 M{right - 13} {y + 5} l-10 10" stroke-width="2.2"/>
</g>"""


def svg(h, label, inner, p):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label)}">\n'
            f"{STYLE}\n{defs(p)}\n{inner}\n</svg>\n")


def about_card(p, night):
    line_h = 27
    win_h = 52 + 24 + len(ABOUT) * line_h
    h = win_h + 90
    frame, (px, py, pw, ph) = window(70, 24, W - 140, win_h, "about_me.txt - Notepad", p)
    rows = []
    for i, (k, v) in enumerate(ABOUT):
        y = py + 30 + i * line_h
        if not v:  # the prompt line
            rows.append(f'<text x="{px + 20}" y="{y}" class="mono" font-size="19" font-weight="bold" fill="{p["key"]}">{escape(k)}<tspan class="tw" fill="{p["ink"]}">_</tspan></text>')
            continue
        label = (k + " " + "." * (12 - len(k))) if k else ""
        rows.append(f'<text x="{px + 40}" y="{y}" class="mono" font-size="18"><tspan fill="{p["key"]}">{escape(label)}</tspan>'
                    f'<tspan x="{px + 210}" fill="{p["ink"]}">{escape(v)}</tspan></text>')
    sparkle = f'<text x="{px + pw - 40}" y="{py + 40}" class="ui tw" font-size="26" fill="#ff4fb8">&#10022;</text>'
    return svg(h, "about me: Pham Minh Tam (aka Alice), urban studies researcher in Ho Chi Minh City",
               desktop(h, p, night) + "\n" + frame + "\n" + "\n".join(rows) + "\n" + sparkle, p)


def toolbox_card(p, night):
    x0, maxw, pill_h, gap = 110, W - 220, 40, 14
    pills, x, y = [], x0, 0
    for i, t in enumerate(TOOLS):
        w = int(len(t) * 10.5) + 40
        if x + w > x0 + maxw:
            x, y = x0, y + pill_h + gap
        pills.append((x, y, w, t, PILLS[i % len(PILLS)]))
        x += w + gap
    rows = y // (pill_h + gap) + 1
    win_h = 52 + 26 + rows * (pill_h + gap)
    h = win_h + 90
    frame, (px, py, pw, ph) = window(70, 24, W - 140, win_h, "my_toolbox.exe", p)
    body = []
    for x, y, w, t, c in pills:
        top = py + 20 + y
        body.append(f'<rect x="{x}" y="{top}" width="{w}" height="{pill_h}" rx="{pill_h // 2}" fill="{c}" stroke="#fff" stroke-width="2"/>'
                    f'<rect x="{x + 8}" y="{top + 4}" width="{w - 16}" height="{pill_h // 2 - 6}" rx="8" fill="#fff" opacity=".35"/>'
                    f'<text x="{x + w / 2}" y="{top + 26}" text-anchor="middle" class="ui" font-size="16" font-weight="bold" fill="#fff" stroke="#0004" stroke-width=".8">{escape(t)}</text>')
    return svg(h, "toolbox: " + ", ".join(TOOLS), desktop(h, p, night) + "\n" + frame + "\n" + "\n".join(body), p)


def title_bar(text):
    h = 40
    inner = f"""<path d="M10 4 H{W - 10} A10 10 0 0 1 {W} 14 V{h} H0 V14 A10 10 0 0 1 10 4 Z" fill="url(#bar)"/>
<rect x="12" y="14" width="16" height="14" rx="2" fill="#fff" stroke="#9cc3ff"/><rect x="12" y="14" width="16" height="4" fill="#ff4fb8"/>
<text x="38" y="27" class="ui" font-size="15" font-weight="bold" fill="#fff" stroke="#00267a" stroke-width=".6">{escape(text)}</text>
<text x="{W - 110}" y="29" class="ui tw" font-size="18" fill="#ffc6ef">&#10022;</text>
{buttons(W, 11)}"""
    return svg(h, text, inner, DAY)


def night_banner():
    """Turn the day banner into a night one by swapping its sky and hill colours."""
    src = (ASSETS / "banner-xp.svg").read_text(encoding="utf-8")
    swaps = {
        '#0a4fd0"/><stop offset=".55" stop-color="#4f9cf0"/><stop offset="1" stop-color="#c4e3ff"':
            '#030a26"/><stop offset=".55" stop-color="#13286a"/><stop offset="1" stop-color="#3a2a6e"',
        '#8be043"/><stop offset=".5" stop-color="#4fae25"/><stop offset="1" stop-color="#2a7a16"':
            '#2f6e22"/><stop offset=".5" stop-color="#1c4a14"/><stop offset="1" stop-color="#0d2a09"',
        '#5fb62f"/><stop offset="1" stop-color="#2f7f1a"':
            '#24561a"/><stop offset="1" stop-color="#0f2f0b"',
        'fill="#fff" filter="url(#soft)" opacity=".85"': 'fill="#8fa3d9" filter="url(#soft)" opacity=".35"',
    }
    for a, b in swaps.items():
        assert a in src, f"banner-xp.svg changed; could not find: {a[:40]}"
        src = src.replace(a, b)
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#fff" class="tw{" d1" if i % 2 else ""}"/>'
                    for i, (x, y) in enumerate([(60, 30), (240, 20), (330, 70), (620, 18), (700, 60), (900, 30), (960, 100), (120, 190), (880, 190)]))
    moon = '<circle cx="940" cy="40" r="16" fill="#fff6c9"/>'
    return src.replace("<!-- desktop icons -->", stars + moon + "\n  <!-- desktop icons -->")


if __name__ == "__main__":
    files = {
        "about.svg": about_card(DAY, False),
        "about-dark.svg": about_card(NIGHT, True),
        "toolbox.svg": toolbox_card(DAY, False),
        "toolbox-dark.svg": toolbox_card(NIGHT, True),
        "banner-xp-dark.svg": night_banner(),
    }
    files.update({f"title-{k}.svg": title_bar(v) for k, v in TITLES.items()})
    for name, text in files.items():
        (ASSETS / name).write_text(text, encoding="utf-8")
        print("wrote", name)
