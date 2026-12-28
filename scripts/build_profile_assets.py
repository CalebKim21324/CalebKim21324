"""Build the SVG cards in assets/ for my GitHub profile README.

Every card is written twice, for GitHub's dark and light themes:
  hero        name, role and availability, with the shapes from kimcaleb.com
  stats       the numbers row
  toolkit     a one-line motto, then the tools I build with in five columns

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
<text class="rise" style="animation-delay:.55s" x="64" y="298" font-family="{MONO}" font-size="18" fill="{t['muted']}" fill-opacity=".8">B.S. Dec 2026 · University Heights, OH · kimcaleb.com</text>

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
    w, h = 840, 132                   # drawn at GitHub's display width, so text shows at true size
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
  <text x="{cx}" y="52" text-anchor="middle" font-family="{SERIF}" font-size="36" font-weight="700" fill="{t['text']}">{value}</text>
  <text x="{cx}" y="84" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="600" letter-spacing="2" fill="{t['accent']}">{label}</text>
  <text x="{cx}" y="106" text-anchor="middle" font-family="{SANS}" font-size="14" fill="{t['muted']}">{sub}</text>
</g>
<rect class="bar" style="animation-delay:{delay + 0.3:.2f}s" x="{cx - 14}" y="63" width="28" height="2" rx="1" fill="{t['accent']}"/>""")
    seps = "".join(f'<line x1="{x}" y1="28" x2="{x}" y2="104" stroke="{t["border"]}"/>' for x in (round(col * k) for k in range(1, len(STATS))))
    body = (f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{t["bg"]}" '
            f'stroke="{t["border"]}"/>{seps}{"".join(cols)}')
    return svg(w, h, body, css, "Four hackathon wins, three industry roles (two internships and a co-op), "
               "three years teaching CSE at Ohio State.")


# ── Toolkit ───────────────────────────────────────────────────────────────────
# Five columns, one per kind of tool, under a one-line motto. Logos are Simple Icons (CC0), saved in
# scripts/icons so the build works offline; the AI column and SQL use line icons from GLYPHS instead.
ICONS = Path(__file__).resolve().parent / "icons"

MOTTO = "Find out what&#8217;s true, then build what works"   # the card's headline; an amber period follows

GLYPHS = {   # Lucide line icons, 24×24
    "sparkles": '<path d="M9.94 15.5A2 2 0 0 0 8.5 14.06l-6.14-1.58a.5.5 0 0 1 0-.96L8.5 9.94A2 2 0 0 0 9.94 8.5'
                'l1.58-6.14a.5.5 0 0 1 .96 0l1.58 6.14a2 2 0 0 0 1.44 1.44l6.14 1.58a.5.5 0 0 1 0 .96l-6.14 1.58'
                'a2 2 0 0 0-1.44 1.44l-1.58 6.14a.5.5 0 0 1-.96 0z"/><path d="M20 3v4M22 5h-4M4 17v2M5 18H3"/>',
    "sql": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
}

# (column label, AI column?, [(name, icon file in scripts/icons or a GLYPHS key, brand colour or None)]).
# None draws the icon in the theme's accent (AI) or muted grey (SQL).
TOOLKIT = [
    ("AI &amp; AGENTS", True, [(n, "sparkles", None) for n in
                               ("Claude Code", "Claude API", "Multi-agent", "RAG", "Gemini API")]),
    ("LANGUAGES", False, [("TypeScript", "typescript", "#3178C6"), ("Python", "python", "#3776AB"),
                          ("JavaScript", "javascript", "#F7DF1E"), ("Java", "java", "#ED8B00"),
                          ("C", "c", "#A8B9CC"), ("C++", "cplusplus", "#00599C")]),
    ("FRAMEWORKS", False, [("React", "react", "#61DAFB"), ("React Native", "react", "#61DAFB"),
                           ("Next.js", "nextdotjs", "#000000"), ("Node.js", "nodedotjs", "#5FA04E"),
                           ("Flask", "flask", "#3BABC3"), ("Tailwind CSS", "tailwindcss", "#06B6D4")]),
    ("DATA &amp; ML", False, [("SQL", "sql", None), ("PostgreSQL", "postgresql", "#4169E1"),
                              ("Supabase", "supabase", "#3FCF8E"),
                              ("DuckDB", "duckdb", "#FFF000"), ("PyTorch", "pytorch", "#EE4C2C")]),
    ("TOOLS &amp; CLOUD", False, [("Git", "git", "#F03C2E"), ("GitHub", "github", "#181717"),
                                  ("GitLab", "gitlab", "#FC6D26"), ("AWS", "amazonwebservices", "#FF9900"),
                                  ("Vercel", "vercel", "#000000"), ("pytest", "pytest", "#0A9EDC"),
                                  ("VS Code", "visualstudiocode", "#007ACC")]),
]


def logo_path(name):
    """The single <path d> of a Simple Icons SVG."""
    text = (ICONS / f"{name}.svg").read_text(encoding="utf-8")
    return text.split(' d="', 1)[1].split('"', 1)[0]


def readable(hex_colour, t):
    """Brand colour, adjusted so it stays visible on this theme's background."""
    r, g, b = (int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if t is THEMES["dark"] and lum < 0.12:
        return t["text"]                       # black logos (GitHub, Vercel, Next.js) go white
    if t is THEMES["light"] and lum > 0.6:      # pale logos (React, C, JavaScript, DuckDB) darken on white
        return "#{:02x}{:02x}{:02x}".format(*(round(c * 255 * 0.6 / lum) for c in (r, g, b)))
    return hex_colour


def toolkit(t):
    # Drawn at about the width GitHub shows a profile README (~840px), so text appears at its real size.
    w, pad, gutter = 840, 32, 28
    cw = (w - 2 * pad - gutter * (len(TOOLKIT) - 1)) / len(TOOLKIT)
    top, pitch, icon = 152, 31, 16             # column labels' baseline, item spacing, icon size
    longest = max(len(tools) for _, _, tools in TOOLKIT)
    bottom = top + 18 + longest * pitch
    parts = []
    for i, (label, hot, tools) in enumerate(TOOLKIT):
        x = pad + i * (cw + gutter)
        if i:
            sx = x - gutter / 2
            parts.append(f'<line x1="{sx:.1f}" y1="{top - 18}" x2="{sx:.1f}" y2="{bottom - 10}" stroke="{t["border"]}"/>')
        items = [f'<text x="{x:.1f}" y="{top}" font-family="{MONO}" font-size="12" font-weight="600" letter-spacing="2" '
                 f'fill="{t["accent"] if hot else t["muted"]}">{label}</text>']
        for k, (name, mark, colour) in enumerate(tools):
            iy = top + 20 + k * pitch
            ink = readable(colour, t) if colour else (t["accent"] if hot else t["muted"])
            if mark in GLYPHS:
                items.append(f'<svg x="{x:.1f}" y="{iy}" width="{icon}" height="{icon}" viewBox="0 0 24 24" fill="none" '
                             f'stroke="{ink}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
                             f'{GLYPHS[mark]}</svg>')
            else:
                items.append(f'<svg x="{x:.1f}" y="{iy}" width="{icon}" height="{icon}" viewBox="0 0 24 24">'
                             f'<path fill="{ink}" d="{logo_path(mark)}"/></svg>')
            items.append(f'<text x="{x + icon + 10:.1f}" y="{iy + 13}" font-family="{SANS}" font-size="14.5" '
                         f'fill="{t["text"]}">{name}</text>')
        parts.append(f'<g class="rise" style="animation-delay:{0.2 + 0.08 * i:.2f}s">{"".join(items)}</g>')
    h = bottom + 22
    head = f"""
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
<text class="rise" x="{pad}" y="44" font-family="{MONO}" font-size="13" font-weight="600" letter-spacing="3" fill="{t['accent']}">TOOLKIT</text>
<text class="rise" style="animation-delay:.08s" x="{pad - 1}" y="80" font-family="{SERIF}" font-size="26" font-weight="700" fill="{t['text']}">{MOTTO}<tspan fill="{t['accent']}">.</tspan></text>
<line x1="{pad}" y1="108" x2="{w - pad}" y2="108" stroke="{t['border']}"/>
"""

    def spoken(label):
        return label.replace("&amp;", "and").lower().capitalize().replace("Ai ", "AI ", 1).replace(" ml", " ML")
    names = "; ".join(f"{spoken(label)}: {', '.join(n for n, _, _ in tools)}" for label, _, tools in TOOLKIT)
    motto = MOTTO.replace("&#8217;", "'")
    return svg(w, h, head + "".join(parts), "", f"Toolkit. {motto}. {names}.")


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        for card, text in {"hero": hero(theme), "stats": stats(theme), "toolkit": toolkit(theme)}.items():
            (ASSETS / f"{card}-{name}.svg").write_text(text, encoding="utf-8")
    print(f"Wrote {3 * len(THEMES)} cards to {ASSETS}")


if __name__ == "__main__":
    main()
