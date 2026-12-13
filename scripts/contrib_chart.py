"""Draw a pink Y2K contributions chart as an SVG.

Data comes from the github-contributions-chart API
(https://github.com/sallar/github-contributions-chart).

Usage: python scripts/contrib_chart.py alicepham01
Writes assets/contributions.svg. Uses only the Python standard library.
"""

import json
import sys
import urllib.request
from datetime import date, timedelta
from pathlib import Path

USER = sys.argv[1] if len(sys.argv) > 1 else "alicepham01"
OUT = Path(__file__).resolve().parent.parent / "assets" / "contributions.svg"

# Pink levels: no contributions -> lots of contributions
PINK = ["#ffffffaa", "#ffd1ec", "#ff9fd6", "#ff4fb8", "#c2187f"]
MONTHS = "JFMAMJJASOND"

CELL, GAP = 12, 3
STEP = CELL + GAP
LEFT = 145          # space for the year label
TOP = 62            # below the title bar
YEAR_H = 7 * STEP + 34
WIDTH = LEFT + 53 * STEP + 50


def fetch(user):
    url = f"https://github-contributions.vercel.app/api/v1/{user}"
    req = urllib.request.Request(url, headers={"User-Agent": "contrib-chart-script"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def year_grid(year, days, y0, today):
    """Return SVG for one year: label, month letters and day squares."""
    jan1 = date(int(year["year"]), 1, 1)
    offset = (jan1.weekday() + 1) % 7  # Sunday = 0, like GitHub
    parts = [
        f'<text x="24" y="{y0 + 40}" class="big" font-size="24" fill="#3b2a8a">{year["year"]}</text>',
        f'<text x="24" y="{y0 + 62}" class="mono" font-size="14" fill="#7a3cff">{year["total"]} contribs</text>',
    ]
    for m in range(12):
        first = date(jan1.year, m + 1, 1)
        col = ((first - jan1).days + offset) // 7
        parts.append(f'<text x="{LEFT + col * STEP}" y="{y0 + 10}" class="mono" font-size="12" fill="#4a3d80">{MONTHS[m]}</text>')

    d = jan1
    while d.year == jan1.year and d <= today:
        i = (d - jan1).days + offset
        level = days.get(d.isoformat(), 0)
        x, y = LEFT + (i // 7) * STEP, y0 + 18 + (i % 7) * STEP
        parts.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{PINK[level]}" stroke="#ff4fb855"/>')
        d += timedelta(days=1)
    return "\n".join(parts)


def draw(data):
    today = date.today()
    days = {c["date"]: int(c["intensity"]) for c in data["contributions"]}
    years = data["years"]
    total = sum(y["total"] for y in years)
    height = TOP + len(years) * YEAR_H + 50

    body = "\n".join(year_grid(y, days, TOP + i * YEAR_H, today) for i, y in enumerate(years))
    legend_x = WIDTH - 70 - 5 * STEP
    legend = "".join(
        f'<rect x="{legend_x + i * STEP}" y="{height - 34}" width="{CELL}" height="{CELL}" rx="3" fill="{c}" stroke="#ff4fb855"/>'
        for i, c in enumerate(PINK)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{USER} GitHub contributions: {total} in {len(years)} years">
  <style>
    .mono{{font-family:"Courier New",Courier,monospace}}
    .big{{font-family:"Arial Black","Arial Bold",Impact,sans-serif;font-weight:900}}
    .tw{{animation:tw 1.6s ease-in-out infinite}}.d1{{animation-delay:.8s}}
    @keyframes tw{{0%,100%{{opacity:.2}}50%{{opacity:1}}}}
  </style>
  <defs>
    <linearGradient id="holo" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ffc6ef"/><stop offset=".35" stop-color="#d9c8ff"/>
      <stop offset=".65" stop-color="#b8f3ff"/><stop offset="1" stop-color="#ffd9f0"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#7a3cff"/><stop offset=".6" stop-color="#ff4fb8"/><stop offset="1" stop-color="#33c8f0"/>
    </linearGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="#7a3cff" opacity=".2"/></pattern>
  </defs>
  <rect x="3" y="3" width="{WIDTH - 6}" height="{height - 6}" rx="16" fill="url(#holo)" stroke="#fff" stroke-width="4"/>
  <rect x="3" y="3" width="{WIDTH - 6}" height="{height - 6}" rx="16" fill="url(#dots)"/>
  <path d="M19 3 H{WIDTH - 19} A16 16 0 0 1 {WIDTH - 3} 19 V38 H3 V19 A16 16 0 0 1 19 3 Z" fill="url(#bar)"/>
  <text x="22" y="27" class="mono" font-size="18" fill="#fff">contributions.exe - {total} contributions &amp; counting</text>
  <g stroke="#0006" fill="#f2f2f2"><circle cx="{WIDTH - 78}" cy="20" r="8"/><circle cx="{WIDTH - 54}" cy="20" r="8"/><circle cx="{WIDTH - 30}" cy="20" r="8" fill="#ff8fd0"/></g>
{body}
  <text x="24" y="{height - 23}" class="mono" font-size="13" fill="#4a3d80">updated {today.isoformat()} ~*~ data: github-contributions-chart</text>
  <text x="{legend_x - 44}" y="{height - 23}" class="mono" font-size="13" fill="#4a3d80">less</text>
  {legend}
  <text x="{legend_x + 5 * STEP + 4}" y="{height - 23}" class="mono" font-size="13" fill="#4a3d80">more</text>
  <text x="{WIDTH - 150}" y="28" class="big tw" font-size="20" fill="#fff">&#10022;</text>
  <text x="{WIDTH - 125}" y="28" class="big tw d1" font-size="14" fill="#b6ff3b">&#10023;</text>
</svg>
'''


# Colour swaps that turn the day chart into the night one (dark-mode visitors)
NIGHT = {
    '"#ffc6ef"/><stop offset=".35" stop-color="#d9c8ff"/>': '"#2a0f5e"/><stop offset=".35" stop-color="#1b1450"/>',
    '"#b8f3ff"/><stop offset="1" stop-color="#ffd9f0"/>': '"#0b2a5e"/><stop offset="1" stop-color="#3a1450"/>',
    'fill="#3b2a8a"': 'fill="#f3ecff"',
    'fill="#4a3d80"': 'fill="#c9bcf5"',
    'fill="#7a3cff">': 'fill="#ff9fd6">',
    'fill="#ffffffaa"': 'fill="#ffffff1f"',
    'stroke="#fff" stroke-width="4"': 'stroke="#6b4fc7" stroke-width="4"',
}


if __name__ == "__main__":
    day = draw(fetch(USER))
    night = day
    for a, b in NIGHT.items():
        night = night.replace(a, b)
    OUT.write_text(day, encoding="utf-8")
    OUT.with_name("contributions-dark.svg").write_text(night, encoding="utf-8")
    print(f"wrote {OUT} and contributions-dark.svg")
