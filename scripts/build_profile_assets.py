"""Build the SVG cards in assets/ for my GitHub profile README.

Every card is written twice, for GitHub's dark and light themes:
  hero        name, role and availability, with the shapes from kimcaleb.com
  stats       the numbers row
  toolkit     the tools I build with, AI and workflow first

    python scripts/build_profile_assets.py
"""

from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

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
<text class="rise" style="animation-delay:.2s" x="64" y="142" font-family="{MONO}" font-size="18" letter-spacing="4" fill="{t['accent']}">SOFTWARE ENGINEER</text>
<text class="rise" style="animation-delay:.32s" x="58" y="222" font-family="{SERIF}" font-size="88" font-weight="700" fill="{t['text']}">Caleb Kim<tspan fill="{t['accent']}">.</tspan></text>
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
    ("4&#215;", "HACKATHON WINS", "Since high school"),
    ("3", "INDUSTRY ROLES", "2 internships · 1 co-op"),
    ("3 yrs", "TEACHING CSE", "TA at Ohio State"),
]


def stats(t):
    w, h = 1200, 170
    css = """
.bar { transform-box: fill-box; transform-origin: center; animation: grow .9s cubic-bezier(.2,.7,.2,1) both; }
@keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
"""
    col = w / len(STATS)
    cols = []
    for i, (value, label, sub) in enumerate(STATS):
        cx, delay = round(col * (i + 0.5)), 0.1 + 0.12 * i
        cols.append(f"""
<g class="rise" style="animation-delay:{delay:.2f}s">
  <text x="{cx}" y="72" text-anchor="middle" font-family="{SERIF}" font-size="50" font-weight="700" fill="{t['text']}">{value}</text>
  <text x="{cx}" y="110" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="2.5" fill="{t['accent']}">{label}</text>
  <text x="{cx}" y="140" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{t['muted']}">{sub}</text>
</g>
<rect class="bar" style="animation-delay:{delay + 0.3:.2f}s" x="{cx - 18}" y="86" width="40" height="2.5" rx="1" fill="{t['accent']}"/>""")
    seps = "".join(f'<line x1="{x}" y1="36" x2="{x}" y2="134" stroke="{t["border"]}"/>' for x in (round(col * k) for k in range(1, len(STATS))))
    body = (f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t["bg"]}" '
            f'stroke="{t["border"]}"/>{seps}{"".join(cols)}')
    return svg(w, h, body, css, "Four hackathon wins, three industry roles (two internships and a co-op), "
               "three years teaching CSE at Ohio State.")


# ── Toolkit ───────────────────────────────────────────────────────────────────
# (label, highlighted, tools). Highlighted groups get amber pills with a ✦.
TOOLKIT = [
    ("AI &amp; AGENTS", True, ["Claude Code", "Claude API", "Multi-agent workflows", "RAG", "Gemini API"]),
    ("WORKFLOW &amp; CLOUD", False, ["Git", "GitHub", "GitLab", "AWS", "Vercel", "pytest", "VS Code"]),
    ("LANGUAGES", False, ["TypeScript", "Python", "JavaScript", "Java", "C / C++", "SQL"]),
    ("FRAMEWORKS &amp; DATA", False, ["React", "Next.js", "React Native", "Node.js", "Flask", "Tailwind CSS",
                               "Supabase", "PostgreSQL", "DuckDB", "PyTorch"]),
]


def toolkit(t):
    w, pad = 1200, 56
    font, char_w = 16, 9.8          # mono: every character is about the same width
    pill_h, gap, star_w = 36, 10, 20
    x0, x1 = 270, w - pad           # pills wrap inside this band; group labels sit left of it
    css = """
.twinkle { animation: twinkle 2.8s ease-in-out infinite; }
@keyframes twinkle { 0%, 100% { opacity: 1; } 50% { opacity: .3; } }
"""
    y = 150
    parts = []
    for gi, (label, hot, tools) in enumerate(TOOLKIT):
        delay = 0.15 + 0.12 * gi
        if gi:
            parts.append(f'<line x1="{pad}" y1="{y - 22}" x2="{w - pad}" y2="{y - 22}" stroke="{t["border"]}"/>')
        parts.append(f'<g class="rise" style="animation-delay:{delay:.2f}s">')
        parts.append(f'<text x="{pad}" y="{y + 23}" font-family="{MONO}" font-size="14" letter-spacing="2.5" '
                     f'fill="{t["accent"] if hot else t["muted"]}">{label}</text>')
        x, row_y = x0, y
        for k, name in enumerate(tools):
            pw = round(len(name) * char_w + 34 + (star_w if hot else 0))
            if x + pw > x1:
                x, row_y = x0, row_y + pill_h + gap
            fill, stroke, ink = ((t["accent"], t["accent"], t["accent"]) if hot
                                 else (t["panel"], t["border"], t["text"]))
            parts.append(f'<rect x="{x}" y="{row_y}" width="{pw}" height="{pill_h}" rx="{pill_h // 2}" '
                         f'fill="{fill}" fill-opacity="{0.1 if hot else 1}" stroke="{stroke}" '
                         f'stroke-opacity="{0.45 if hot else 1}"/>')
            tx = x + pw / 2 + (star_w / 2 if hot else 0)
            if hot:
                parts.append(f'<text class="twinkle" style="animation-delay:{0.35 * k:.2f}s" x="{x + 22}" '
                             f'y="{row_y + 24}" text-anchor="middle" font-family="{SANS}" font-size="14" '
                             f'fill="{ink}">&#10022;</text>')
            parts.append(f'<text x="{tx:.0f}" y="{row_y + 23.5}" text-anchor="middle" font-family="{MONO}" '
                         f'font-size="{font}" fill="{ink}">{name}</text>')
            x += pw + gap
        parts.append("</g>")
        y = row_y + pill_h + 44
    h = y - 8
    head = f"""
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="{t['bg']}" stroke="{t['border']}"/>
<text class="rise" x="{pad}" y="64" font-family="{MONO}" font-size="15" letter-spacing="4" fill="{t['accent']}">TOOLKIT</text>
<text class="rise" style="animation-delay:.08s" x="{pad - 2}" y="104" font-family="{SERIF}" font-size="34" font-weight="700" fill="{t['text']}">How I build<tspan fill="{t['accent']}">.</tspan></text>
"""
    def spoken(label):
        words = label.replace("&amp;", "and").lower().capitalize()
        return words.replace("Ai ", "AI ", 1)
    names = "; ".join(f"{spoken(label)}: {', '.join(tools)}" for label, _, tools in TOOLKIT)
    return svg(w, h, head + "".join(parts), css, f"Toolkit. {names}.")


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        for card, text in {"hero": hero(theme), "stats": stats(theme), "toolkit": toolkit(theme)}.items():
            (ASSETS / f"{card}-{name}.svg").write_text(text, encoding="utf-8")
    print(f"Wrote {3 * len(THEMES)} cards to {ASSETS}")


if __name__ == "__main__":
    main()
