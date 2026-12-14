"""Build the SVG cards in assets/ for my GitHub profile README.

Every card is written twice, for GitHub's dark and light themes:
  hero        name, role and availability, with the shapes from kimcaleb.com
  stats       four numbers
  pulse       the last 12 months of contributions drawn as a waveform

pulse needs the GitHub API: set GITHUB_TOKEN (and optionally GH_LOGIN).
Without a token it is skipped. A daily workflow
(.github/workflows/pulse.yml) reruns this script so the pulse stays current.

    GITHUB_TOKEN=... python scripts/build_profile_assets.py
"""

import json
import math
import os
import urllib.request
from datetime import date
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
LOGIN = os.environ.get("GH_LOGIN", "CalebKim21324")

THEMES = {
    "dark": {
        "bg": "#0c0c0e", "panel": "#131316", "border": "#27272a",
        "text": "#f4f4f5", "muted": "#a1a1aa", "faint": "#3f3f46",
        "grid": "#ffffff", "grid_alpha": "0.035",
        "accent": "#f59e0b", "accent_soft": "#fbbf24", "green": "#22c55e",
        "badge": "#18181b", "badge_ring": "#0c0c0e", "sheen": "#ffffff",
    },
    "light": {
        "bg": "#ffffff", "panel": "#fafafa", "border": "#e4e4e7",
        "text": "#18181b", "muted": "#71717a", "faint": "#d4d4d8",
        "grid": "#0f172a", "grid_alpha": "0.04",
        "accent": "#d97706", "accent_soft": "#b45309", "green": "#16a34a",
        "badge": "#111827", "badge_ring": "#ffffff", "sheen": "#ffffff",
    },
}

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# Shared CSS: elements rise in on load; nothing moves for reduced-motion users.
BASE_CSS = """
.rise { animation: rise .8s cubic-bezier(.2,.7,.2,1) both; }
@keyframes rise { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
"""


def svg(width, height, body, css, title):
    """Wrap a card body in an <svg> root with its own <style>."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">\n'
            f"<title>{title}</title>\n<style>{BASE_CSS}{css}</style>\n{body}\n</svg>\n")


def grid(t, width, height, step=40):
    """Faint square grid, like the background of kimcaleb.com."""
    lines = [f'<line x1="{x}" y1="0" x2="{x}" y2="{height}"/>' for x in range(step, width, step)]
    lines += [f'<line x1="0" y1="{y}" x2="{width}" y2="{y}"/>' for y in range(step, height, step)]
    return (f'<g stroke="{t["grid"]}" stroke-opacity="{t["grid_alpha"]}" stroke-width="1">'
            + "".join(lines) + "</g>")


# ── Hero ──────────────────────────────────────────────────────────────────────
def hero(t):
    w, h = 1200, 340
    css = f"""
.ping {{ transform-box: fill-box; transform-origin: center; animation: ping 2s ease-out infinite; }}
@keyframes ping {{ 0% {{ transform: scale(1); opacity: .7; }} 80%, 100% {{ transform: scale(2.6); opacity: 0; }} }}
.stairs {{ stroke-dasharray: 130; animation: draw 1.6s ease-out .7s both; }}
@keyframes draw {{ from {{ stroke-dashoffset: 130; }} to {{ stroke-dashoffset: 0; }} }}
.twinkle {{ animation: twinkle 2.8s ease-in-out infinite; }}
@keyframes twinkle {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .25; }} }}
.drift {{ animation: drift 6s ease-in-out infinite; }}
@keyframes drift {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-5px); }} }}
"""
    dots = "".join(f'<circle cx="{836 + 12 * i}" cy="{36 + 12 * j}" r="1.6"/>'
                   for i in range(6) for j in range(6))
    body = f"""
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="{t['bg']}" stroke="{t['border']}"/>
<clipPath id="card"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18"/></clipPath>
<g clip-path="url(#card)">{grid(t, w, h)}</g>

<g class="rise" style="animation-delay:.05s">
  <rect x="64" y="52" width="470" height="40" rx="20" fill="{t['panel']}" stroke="{t['border']}"/>
  <circle class="ping" cx="88" cy="72" r="5.5" fill="{t['green']}"/>
  <circle cx="88" cy="72" r="5.5" fill="{t['green']}"/>
  <text x="106" y="77.5" font-family="{MONO}" font-size="16" fill="{t['muted']}">Open to full-time software engineering roles</text>
</g>
<text class="rise" style="animation-delay:.2s" x="64" y="146" font-family="{MONO}" font-size="18" letter-spacing="4" fill="{t['accent']}">HI, I&#8217;M CALEB KIM</text>
<text class="rise" style="animation-delay:.32s" x="60" y="214" font-family="{SERIF}" font-size="70" font-weight="700" fill="{t['text']}">Software Engineer<tspan fill="{t['accent']}">.</tspan></text>
<text class="rise" style="animation-delay:.45s" x="64" y="262" font-family="{SANS}" font-size="23" fill="{t['muted']}">Computer Science &amp; Engineering · The Ohio State University</text>
<text class="rise" style="animation-delay:.55s" x="64" y="298" font-family="{MONO}" font-size="18" fill="{t['muted']}" fill-opacity=".8">B.S. Dec 2026 · Columbus, OH · kimcaleb.com</text>

<g class="rise" style="animation-delay:.3s">
  <g fill="{t['faint']}">{dots}</g>
  <path class="drift" d="M818 196 L828 180 L838 196 L848 180 L858 196 L868 180 L878 196" fill="none" stroke="{t['faint']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="918" y="82" width="196" height="222" rx="20" fill="none" stroke="{t['faint']}" stroke-width="2"/>
  <rect x="902" y="66" width="196" height="222" rx="20" fill="{t['panel']}" stroke="{t['border']}"/>
  <text x="1000" y="196" text-anchor="middle" font-family="{SERIF}" font-size="84" font-weight="700" fill="{t['text']}">CK</text>
  <text x="1000" y="240" text-anchor="middle" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{t['muted']}">OHIO STATE &#8217;26</text>
  <circle cx="906" cy="284" r="24" fill="{t['badge']}" stroke="{t['badge_ring']}" stroke-width="4"/>
  <path d="M906 270 V298 M897 279 H915" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>
  <path class="stairs" d="M1098 70 V56 H1112 V42 H1126 V28 H1140 V20" fill="none" stroke="{t['accent']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
  <g transform="translate(1144 196)">
    <rect x="-5" y="0" width="10" height="10" transform="rotate(45)" fill="none" stroke="{t['faint']}" stroke-width="1.5"/>
    <rect x="-4" y="22" width="8" height="8" transform="rotate(45 0 26)" fill="{t['faint']}"/>
    <rect class="twinkle" x="-4" y="42" width="8" height="8" transform="rotate(45 0 46)" fill="{t['accent']}"/>
    <rect x="-4" y="62" width="8" height="8" transform="rotate(45 0 66)" fill="{t['faint']}"/>
  </g>
</g>
"""
    return svg(w, h, body, css, "Caleb Kim, Software Engineer. Computer Science and Engineering, "
               "The Ohio State University, December 2026. Open to full-time software engineering roles.")


# ── Stats ─────────────────────────────────────────────────────────────────────
STATS = [
    ("2&#215;", "HACKATHON WINS", "JPMC Code for Good · Lovable"),
    ("2", "SWE INTERNSHIPS", "Impiricus · O-I"),
    ("3 yrs", "TEACHING CSE", "TA at Ohio State"),
    ("0.723", "WEIGHTED F1", "Speech emotion recognition"),
]


def stats(t):
    w, h = 1200, 170
    css = """
.bar { transform-box: fill-box; transform-origin: center; animation: grow .9s cubic-bezier(.2,.7,.2,1) both; }
@keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
"""
    cols = []
    for i, (value, label, sub) in enumerate(STATS):
        cx, delay = 150 + 300 * i, 0.1 + 0.12 * i
        cols.append(f"""
<g class="rise" style="animation-delay:{delay:.2f}s">
  <text x="{cx}" y="72" text-anchor="middle" font-family="{SERIF}" font-size="50" font-weight="700" fill="{t['text']}">{value}</text>
  <text x="{cx}" y="110" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{t['accent']}">{label}</text>
  <text x="{cx}" y="140" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{t['muted']}">{sub}</text>
</g>
<rect class="bar" style="animation-delay:{delay + 0.3:.2f}s" x="{cx - 18}" y="86" width="40" height="2.5" rx="1" fill="{t['accent']}"/>""")
    seps = "".join(f'<line x1="{x}" y1="36" x2="{x}" y2="134" stroke="{t["border"]}"/>' for x in (300, 600, 900))
    body = (f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t["bg"]}" '
            f'stroke="{t["border"]}"/>{seps}{"".join(cols)}')
    return svg(w, h, body, css, "Two hackathon wins, two software engineering internships, "
               "three years teaching CSE, 0.723 weighted F1 on speech emotion recognition.")


# ── Pulse (live) ──────────────────────────────────────────────────────────────
QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }"""


def fetch_weeks(token):
    """Return ([(first day of week, count)], total) for the last 12 months."""
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        calendar = json.load(response)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [(date.fromisoformat(w["contributionDays"][0]["date"]),
              sum(d["contributionCount"] for d in w["contributionDays"]))
             for w in calendar["weeks"]]
    return weeks, calendar["totalContributions"]


def smooth_path(points):
    """Catmull-Rom spline through points, as SVG cubic Bezier commands."""
    cmds = []
    for i in range(len(points) - 1):
        p0, p1 = points[max(i - 1, 0)], points[i]
        p2, p3 = points[i + 1], points[min(i + 2, len(points) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        cmds.append(f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return " ".join(cmds)


def pulse(t, weeks, total):
    w, h, left, right, cy, amp = 1200, 220, 48, 1152, 116, 56
    counts = [c for _, c in weeks]
    peak = max(counts) or 1
    step = (right - left) / max(len(counts) - 1, 1)
    # sqrt keeps quiet weeks visible next to busy ones; 1.5 px is the resting line
    half = [1.5 + (amp - 1.5) * math.sqrt(c / peak) for c in counts]
    top = [(left + i * step, cy - v) for i, v in enumerate(half)]
    bottom = [(left + i * step, cy + v) for i, v in enumerate(half)][::-1]
    shape = (f"M{top[0][0]:.1f} {top[0][1]:.1f} {smooth_path(top)} "
             f"L{bottom[0][0]:.1f} {bottom[0][1]:.1f} {smooth_path(bottom)} Z")

    months, seen = [], set()
    for i, (start, _) in enumerate(weeks):
        if start.day <= 7 and start.month not in seen and 0 < i < len(weeks) - 2:
            seen.add(start.month)
            months.append(f'<text x="{left + i * step:.0f}" y="{h - 18}" text-anchor="middle">'
                          f'{start.strftime("%b")}</text>')

    css = """
.sweep { animation: sweep 7s cubic-bezier(.45,0,.55,1) infinite; }
@keyframes sweep { from { transform: translateX(-260px); } to { transform: translateX(1300px); } }
.breathe { transform-box: fill-box; transform-origin: center; animation: breathe 7s ease-in-out infinite; }
@keyframes breathe { 0%, 100% { transform: scaleY(1); } 50% { transform: scaleY(.94); } }
"""
    body = f"""
<defs>
  <linearGradient id="ink" x1="0" x2="1">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity=".25"/>
    <stop offset=".5" stop-color="{t['accent']}" stop-opacity=".9"/>
    <stop offset="1" stop-color="{t['accent_soft']}" stop-opacity=".55"/>
  </linearGradient>
  <linearGradient id="sheen" x1="0" x2="1">
    <stop offset="0" stop-color="{t['sheen']}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{t['sheen']}" stop-opacity=".55"/>
    <stop offset="1" stop-color="{t['sheen']}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="wave"><path d="{shape}"/></clipPath>
</defs>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t['bg']}" stroke="{t['border']}"/>
<text x="{left}" y="42" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{t['accent']}">THE LAST 12 MONTHS, AS A WAVEFORM</text>
<text x="{right}" y="42" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t['muted']}">{total:,} contributions</text>
<line x1="{left}" y1="{cy}" x2="{right}" y2="{cy}" stroke="{t['faint']}" stroke-dasharray="2 6"/>
<g class="breathe">
  <path d="{shape}" fill="url(#ink)"/>
  <g clip-path="url(#wave)"><rect class="sweep" x="0" y="0" width="220" height="{h}" fill="url(#sheen)"/></g>
</g>
<g font-family="{MONO}" font-size="14" fill="{t['muted']}">{"".join(months)}</g>
"""
    return svg(w, h, body, css, f"{total} GitHub contributions in the last 12 months, "
               "drawn as a waveform of weekly totals.")


def main():
    ASSETS.mkdir(exist_ok=True)
    token = os.environ.get("GITHUB_TOKEN")
    weeks = fetch_weeks(token) if token else None
    for name, theme in THEMES.items():
        cards = {"hero": hero(theme), "stats": stats(theme)}
        if weeks:
            cards["pulse"] = pulse(theme, *weeks)
        for card, text in cards.items():
            (ASSETS / f"{card}-{name}.svg").write_text(text, encoding="utf-8")
    print(f"Wrote {len(cards) * len(THEMES)} cards to {ASSETS}"
          + ("" if weeks else " (no GITHUB_TOKEN: pulse skipped)"))


if __name__ == "__main__":
    main()
