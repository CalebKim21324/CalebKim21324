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
# Brand logos are Simple Icons (CC0), saved in scripts/icons so the build works offline.
# Ideas without a logo (agents, RAG, SQL) get a line icon in GLYPHS instead.
ICONS = Path(__file__).resolve().parent / "icons"

GLYPHS = {
    "agents": '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/>'
              '<rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/>'
              '<path d="M12 12V8"/>',
    "rag": '<path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M4.3 21a2 2 0 0 0 1.7 1H18a2 2 0 0 0 2-2V7l-5-5H6a2 2 0 0 0-2 2v3"/>'
           '<path d="m9 18-1.5-1.5"/><circle cx="5" cy="14" r="3"/>',
    "sql": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
}

# (label, highlighted, [(caption, icon file or glyph, brand colour or None for the accent)])
TOOLKIT = [
    ("AI &amp; AGENTS", True, [
        ("Claude Code", "claude", "#D97757"), ("Claude API", "claude", "#D97757"),
        ("Multi-agent", "agents", None), ("RAG", "rag", None), ("Gemini API", "googlegemini", "#8E75B2")]),
    # One grid, logos only, a row each (None starts a new row): languages; frameworks and data;
    # workflow and cloud.
    ("STACK", False, [
        ("TypeScript", "typescript", "#3178C6"), ("Python", "python", "#3776AB"),
        ("JavaScript", "javascript", "#F7DF1E"), ("Java", "java", "#ED8B00"), ("C", "c", "#A8B9CC"),
        ("C++", "cplusplus", "#00599C"), ("SQL", "sql", "#336791"), None,
        ("React", "react", "#61DAFB"), ("Next.js", "nextdotjs", "#000000"), ("Node.js", "nodedotjs", "#5FA04E"),
        ("Flask", "flask", "#3BABC3"), ("Tailwind CSS", "tailwindcss", "#06B6D4"),
        ("Supabase", "supabase", "#3FCF8E"), ("PostgreSQL", "postgresql", "#4169E1"),
        ("DuckDB", "duckdb", "#FFF000"), ("PyTorch", "pytorch", "#EE4C2C"), None,
        ("Git", "git", "#F03C2E"), ("GitHub", "github", "#181717"), ("GitLab", "gitlab", "#FC6D26"),
        ("AWS", "amazonwebservices", "#FF9900"), ("Vercel", "vercel", "#000000"), ("pytest", "pytest", "#0A9EDC"),
        ("VS Code", "visualstudiocode", "#007ACC")]),
]


def logo_path(name):
    """The single <path d> of a Simple Icons SVG."""
    text = (ICONS / f"{name}.svg").read_text(encoding="utf-8")
    return text.split(' d="', 1)[1].split('"', 1)[0]


def readable(hex_colour, t):
    """Brand colour, adjusted so it stays visible on this theme's tiles."""
    r, g, b = (int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if t is THEMES["dark"] and lum < 0.12:
        return t["text"]                       # black logos (GitHub, Vercel, Next.js) go white
    if t is THEMES["light"] and lum > 0.8:
        return "#{:02x}{:02x}{:02x}".format(*(round(c * 255 * 0.88) for c in (r, g, b)))  # bright yellows deepen a touch
    return hex_colour


def toolkit(t):
    # Drawn at about the width GitHub shows a profile README (~840px), so text appears at its real size.
    w, pad = 840, 32
    tile, logo = 56, 30
    x0, x1 = 184, w - pad             # tiles wrap inside this band; group labels sit left of it
    css = """
.twinkle { animation: twinkle 2.8s ease-in-out infinite; }
@keyframes twinkle { 0%, 100% { opacity: 1; } 50% { opacity: .3; } }
"""
    y, parts = 108, []
    for gi, (label, hot, tools) in enumerate(TOOLKIT):
        if gi:
            parts.append(f'<line x1="{pad}" y1="{y - 20}" x2="{w - pad}" y2="{y - 20}" stroke="{t["border"]}"/>')
        pitch = 92 if hot else 68        # only the AI row has captions, so it needs the wider spacing
        lines = label.split("|")
        ly = y + tile / 2 + 4.5 - (len(lines) - 1) * 9
        spans = "".join(f'<tspan x="{pad}" dy="{0 if i == 0 else 18}">{ln}</tspan>' for i, ln in enumerate(lines))
        parts.append(f'<text class="rise" style="animation-delay:{0.15 + 0.1 * gi:.2f}s" y="{ly:.1f}" '
                     f'font-family="{MONO}" font-size="13" font-weight="600" letter-spacing="2" '
                     f'fill="{t["accent"] if hot else t["muted"]}">{spans}</text>')
        x, row_y = x0, y
        for k, item in enumerate(tools):
            if item is None or x + tile > x1:
                x, row_y = x0, row_y + tile + (40 if hot else 12)
                if item is None:
                    continue
            caption, icon, colour = item
            delay = 0.2 + 0.1 * gi + 0.035 * k
            ink = t["accent"] if colour is None else readable(colour, t)
            frame = (f'fill="{t["accent"]}" fill-opacity="0.08" stroke="{t["accent"]}" stroke-opacity="0.5"' if hot
                     else f'fill="{t["panel"]}" stroke="{t["border"]}"')
            ix, iy = x + (tile - logo) / 2, row_y + (tile - logo) / 2
            if icon in GLYPHS:
                mark = (f'<svg x="{ix}" y="{iy}" width="{logo}" height="{logo}" viewBox="0 0 24 24" fill="none" '
                        f'stroke="{ink}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
                        f'{GLYPHS[icon]}</svg>')
            else:
                mark = (f'<svg x="{ix}" y="{iy}" width="{logo}" height="{logo}" viewBox="0 0 24 24">'
                        f'<path fill="{ink}" d="{logo_path(icon)}"/></svg>')
            star = (f'<text class="twinkle" style="animation-delay:{0.4 * k:.1f}s" x="{x + tile - 8}" y="{row_y + 14}" '
                    f'text-anchor="middle" font-family="{SANS}" font-size="10" fill="{t["accent"]}">&#10022;</text>'
                    if hot else "")
            label_text = (f'<text x="{x + tile / 2}" y="{row_y + tile + 21}" text-anchor="middle" '
                          f'font-family="{SANS}" font-size="14" font-weight="500" fill="{t["accent"]}">{caption}</text>'
                          if hot else f"<title>{caption}</title>")
            parts.append(
                f'<g class="rise" style="animation-delay:{delay:.2f}s">'
                f'<rect x="{x}" y="{row_y}" width="{tile}" height="{tile}" rx="14" {frame}/>{mark}{star}'
                f'{label_text}</g>')
            x += pitch
        bottom = row_y + tile + (27 if hot else 0)
        y = bottom + 40
    h = y - 8
    head = f"""
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
<text class="rise" x="{pad}" y="44" font-family="{MONO}" font-size="13" font-weight="600" letter-spacing="3" fill="{t['accent']}">TOOLKIT</text>
<text class="rise" style="animation-delay:.08s" x="{pad - 1}" y="76" font-family="{SERIF}" font-size="26" font-weight="700" fill="{t['text']}">How I build<tspan fill="{t['accent']}">.</tspan></text>
"""

    def spoken(label):
        words = label.replace("|", " ").replace("&amp;", "and").lower().capitalize()
        return words.replace("Ai ", "AI ", 1).replace(" ml", " ML")
    names = "; ".join(f"{spoken(label)}: {', '.join(i[0] for i in tools if i)}" for label, _, tools in TOOLKIT)
    return svg(w, h, head + "".join(parts), css, f"Toolkit. {names}.")


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        for card, text in {"hero": hero(theme), "stats": stats(theme), "toolkit": toolkit(theme)}.items():
            (ASSETS / f"{card}-{name}.svg").write_text(text, encoding="utf-8")
    print(f"Wrote {3 * len(THEMES)} cards to {ASSETS}")


if __name__ == "__main__":
    main()
