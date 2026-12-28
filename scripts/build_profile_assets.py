"""Draw the SVG cards in assets/ for my GitHub profile README, to match kimcaleb.com.

Every card is written twice, for GitHub's dark and light themes:
  hero            the same words as the hero on the site, beside the CK logo
  tools           the tools I use, in the four groups of my resume
  button-<name>   the links under the hero
The hero and tools also come as hero-phone and tools-phone, because the wide ones shrink too far to read there.

Images on GitHub can't run scripts, so what moves in the hero is CSS inside the SVG. With reduced motion it stands still.

    python scripts/build_profile_assets.py
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0c0c0e", "border": "#27272a", "text": "#f4f4f5", "body": "#d4d4d8", "muted": "#a1a1aa",
        "grid": "#ffffff", "grid_alpha": "0.035", "accent": "#fbbf24", "scarlet_ring": "#ffffff",
    },
    "light": {
        "bg": "#ffffff", "border": "#e4e4e7", "text": "#18181b", "body": "#3f3f46", "muted": "#71717a",
        "grid": "#0f172a", "grid_alpha": "0.04", "accent": "#d97706", "scarlet_ring": "#ffffff",
    },
}

# GitHub's own fonts, so the cards read like the rest of the page. The name alone is an outline (see NAME).
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

WIDTH = 840   # about how wide GitHub shows a profile README, so text appears at its real size
PHONE = 360   # and on a phone


def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">\n'
            f"<title>{title}</title>\n{body}\n</svg>\n")


def frame(t, width, height, radius=14):
    return (f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="{radius}" '
            f'fill="{t["bg"]}" stroke="{t["border"]}"/>')


def motion(css):
    return f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"


def text(x, y, size, fill, words, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" fill="{fill}"{extra}>{words}</text>'


# ── Hero ──────────────────────────────────────────────────────────────────────
# "Caleb Kim" and its period in Manrope Medium, the site's heading font (SIL Open Font License), as outlines
# because an image on GitHub can't load a font. 1000 units to the em, spaced -0.03em like the site.
NAME = "M366 15Q258 15 183 -32Q108 -80 69 -164Q30 -249 30 -360Q30 -471 69 -556Q108 -640 183 -688Q258 -735 366 -735Q491 -735 572 -671Q652 -608 683 -500L592 -476Q570 -557 514 -604Q457 -650 366 -650Q286 -650 232 -614Q178 -577 152 -512Q124 -446 124 -360Q124 -274 150 -208Q178 -143 232 -107Q286 -70 366 -70Q457 -70 514 -117Q570 -164 592 -244L683 -220Q652 -112 572 -49Q491 15 366 15ZM916 15Q856 15 815 -7Q774 -29 754 -66Q733 -102 733 -146Q733 -188 749 -220Q765 -251 795 -272Q824 -292 866 -304Q904 -315 952 -323Q999 -330 1048 -337Q1097 -343 1140 -350L1108 -331Q1109 -403 1079 -437Q1049 -472 975 -472Q926 -472 889 -450Q852 -427 838 -378L753 -403Q772 -474 828 -514Q884 -555 976 -555Q1049 -555 1102 -529Q1155 -502 1178 -450Q1190 -424 1192 -395Q1196 -366 1196 -334V0H1116V-130L1135 -118Q1104 -52 1050 -18Q995 15 916 15ZM930 -60Q978 -60 1013 -77Q1048 -94 1070 -122Q1092 -150 1098 -184Q1105 -209 1106 -240Q1107 -270 1107 -287L1138 -274Q1094 -267 1052 -262Q1010 -256 973 -250Q935 -244 906 -236Q883 -228 864 -217Q845 -206 833 -189Q822 -172 822 -146Q822 -124 833 -104Q844 -84 868 -72Q892 -60 930 -60ZM1306 0V-735H1394V0ZM1748 15Q1669 15 1610 -20Q1550 -55 1517 -119Q1484 -182 1484 -266Q1484 -355 1517 -420Q1549 -484 1608 -520Q1666 -555 1744 -555Q1826 -555 1883 -518Q1940 -480 1969 -410Q1998 -341 1994 -245H1904V-277Q1902 -376 1864 -426Q1824 -475 1748 -475Q1665 -475 1622 -422Q1579 -369 1579 -270Q1579 -174 1622 -122Q1665 -70 1744 -70Q1798 -70 1838 -94Q1877 -118 1900 -164L1985 -135Q1953 -64 1890 -24Q1827 15 1748 15ZM1549 -245V-316H1948V-245ZM2323 15Q2247 15 2195 -23Q2143 -60 2116 -125Q2090 -190 2090 -270Q2090 -352 2116 -416Q2143 -481 2195 -518Q2247 -555 2324 -555Q2398 -555 2453 -518Q2507 -480 2536 -416Q2565 -352 2565 -270Q2565 -190 2536 -125Q2507 -60 2453 -23Q2398 15 2323 15ZM2074 0V-720H2164V-398H2154V0ZM2312 -66Q2365 -66 2400 -94Q2436 -120 2453 -167Q2470 -213 2470 -270Q2470 -328 2453 -374Q2436 -420 2400 -446Q2364 -474 2310 -474Q2257 -474 2222 -448Q2188 -422 2171 -376Q2154 -330 2154 -270Q2154 -211 2171 -165Q2188 -119 2222 -93Q2258 -66 2312 -66ZM2815 0V-720H2904V-382L3219 -720H3331L3004 -370L3356 0H3242L2904 -352V0ZM3406 -636V-728H3496V-636ZM3406 0V-540H3496V0ZM4261 0 4262 -346Q4262 -406 4229 -440Q4197 -474 4146 -474Q4115 -474 4088 -461Q4062 -447 4044 -418Q4028 -388 4028 -343L3980 -362Q3979 -420 4004 -463Q4029 -506 4072 -530Q4115 -554 4169 -554Q4254 -554 4302 -503Q4350 -451 4350 -365L4350 0ZM3615 0V-540H3694V-396H3704V0ZM3938 0 3939 -342Q3939 -404 3907 -439Q3875 -474 3822 -474Q3769 -474 3737 -438Q3704 -402 3704 -343L3658 -371Q3658 -424 3682 -465Q3708 -506 3750 -530Q3794 -554 3848 -554Q3902 -554 3943 -531Q3983 -508 4005 -465Q4028 -422 4028 -364L4027 0Z"
NAME_WIDTH = 4380
PERIOD = "M86 0V-98H184V0Z"

LABEL = "SOFTWARE &amp; AI ENGINEER"
LINE = "I build AI agents and full-stack apps."
SCHOOL = "New computer science grad from Ohio State"

# The CK logo, the same one as the site's icon
LOGO = ("M0 0H156V156H0Z M5 5V151H151V5Z", "M76 5H78V151H76Z", "M5 76H151V78H5Z",
        "M40.86 62.34Q33.06 62.34 28.5 57.99Q23.94 53.64 23.94 45.54V35.46Q23.94 27.36 28.5 23.01Q33.06 18.66 40.86 18.66Q48.6 18.66 52.83 22.89Q57.06 27.12 57.06 34.5V34.86H49.26V34.26Q49.26 30.54 47.19 28.14Q45.12 25.74 40.86 25.74Q36.66 25.74 34.26 28.32Q31.86 30.9 31.86 35.34V45.66Q31.86 50.04 34.26 52.65Q36.66 55.26 40.86 55.26Q45.12 55.26 47.19 52.83Q49.26 50.4 49.26 46.74V45.66H57.06V46.5Q57.06 53.88 52.83 58.11Q48.6 62.34 40.86 62.34Z", "M97.82 135.5V93.5H105.74V110.18H106.82L120.44 93.5H130.58L113.06 114.2L131.18 135.5H120.74L106.82 118.46H105.74V135.5Z")


# The lines come up one after another. Then, now and again, the logo's C and K go once around its four squares like tiles in
# a puzzle: one slide is 73 units, from one square to the next.
HERO_MOTION = """
.up{animation:up .7s cubic-bezier(.16,1,.3,1) backwards}
@keyframes up{from{opacity:0;transform:translateY(8px)}}
.c,.k{animation:c 14s -7s cubic-bezier(.6,0,.2,1) infinite}.k{animation-name:k}
@keyframes c{0%,70%{transform:none}75%,77%{transform:translate(73px,0)}82%,84%{transform:translate(73px,73px)}89%,91%{transform:translate(0,73px)}96%,to{transform:none}}
@keyframes k{0%,70%{transform:none}75%,77%{transform:translate(-73px,0)}82%,84%{transform:translate(-73px,-73px)}89%,91%{transform:translate(0,-73px)}96%,to{transform:none}}
""".replace("\n", "")


def block_o(t):
    """Ohio State's Block O"""
    return ('<path transform="translate(-49 -6)" d="M94 15H157L193 51V195L157 231H94L58 195V51Z M107 47 90 64V182L107 199H144L161 182V64L144 47Z" '
            f'fill="#ba0c2f" fill-rule="evenodd" stroke="{t["scarlet_ring"]}" stroke-width="17" paint-order="stroke"/>')


def up(order, body):
    return f'<g class="up" style="animation-delay:{order * .1:.1f}s">{body}</g>'


def hero(t, phone=False):
    # Kept small on purpose: a big name looked zoomed in. Sizes are label, name, line, school; `ys` are their baselines.
    w, h, x = (PHONE, 158, 22) if phone else (WIDTH, 172, 36)
    label, name, line, school = (11, 34, 14.5, 13) if phone else (12.5, 42, 16, 14)
    ys = (36, 74, 104, 130) if phone else (45, 88, 117, 141)
    logo = 46 if phone else 80
    lx, ly = w - x - logo - (4 if phone else 8), 26 if phone else (h - logo) // 2 - 4
    step, scale, mark = 28, name / 1000, school / 168
    lines = [f'<line x1="{n}" y1="1" x2="{n}" y2="{h - 1}"/>' for n in range(step, w, step)]
    lines += [f'<line x1="1" y1="{n}" x2="{w - 1}" y2="{n}"/>' for n in range(step, h, step)]
    k = logo / 132
    paths = "".join(f'<path{c} fill-rule="evenodd" d="{d}"/>' for c, d in zip(("", "", "", ' class="c"', ' class="k"'), LOGO))
    body = f"""{motion(HERO_MOTION)}{frame(t, w, h)}
<g stroke="{t['grid']}" stroke-opacity="{t['grid_alpha']}">{"".join(lines)}</g>
{up(0, text(x, ys[0], label, t['muted'], LABEL, ' font-weight="600" letter-spacing="0.4"'))}
{up(1, f'<g transform="translate({x - 2} {ys[1]}) scale({scale})"><path fill="{t["text"]}" d="{NAME}"/><path fill="{t["accent"]}" transform="translate({NAME_WIDTH} 0)" d="{PERIOD}"/></g>')}
{up(2, text(x, ys[2], line, t['text'], LINE))}
{up(3, f'<g transform="translate({x} {ys[3] - school * 1.03:.1f}) scale({mark:.4f})">{block_o(t)}</g>' + text(x + round(school * 1.5), ys[3], school, t['muted'], SCHOOL))}
<rect x="{lx + 12 * k:.1f}" y="{ly + 12 * k:.1f}" width="{logo}" height="{logo}" fill="none" stroke="{t['border']}" stroke-width="1.5"/>
<rect x="{lx}" y="{ly}" width="{logo}" height="{logo}" fill="{t['bg']}"/>
<g transform="translate({lx} {ly}) scale({logo / 156:.4f})" fill="{t['text']}">{paths}</g>
<g transform="translate({lx} {ly + logo}) scale({k:.4f})"><circle r="19" fill="{t['text']}" stroke="{t['bg']}" stroke-width="4"/><path d="M0 -9V9M-5.5 -3.5H5.5" stroke="{t['bg']}" stroke-width="2" stroke-linecap="round"/></g>"""
    return svg(w, h, body, f"Caleb Kim. Software and AI Engineer. {LINE} {SCHOOL}.")


# ── Buttons ───────────────────────────────────────────────────────────────────
# Together they just fit on one line of a phone.
BUTTONS = {"portfolio": ("kimcaleb.com", 98), "resume": ("R&#233;sum&#233;", 66),
           "linkedin": ("LinkedIn", 70), "email": ("Email", 52)}


def button(t, words, width, filled):
    h = 30
    fill, ink = (t["text"], t["bg"]) if filled else (t["bg"], t["text"])
    edge = t["text"] if filled else t["border"]
    body = (f'<rect x="0.5" y="0.5" width="{width - 1}" height="{h - 1}" rx="6" fill="{fill}" stroke="{edge}"/>'
            + text(width / 2, 19.5, 12.5, ink, words, ' font-weight="500" text-anchor="middle"'))
    return svg(width, h, body, words)


# ── Tools ─────────────────────────────────────────────────────────────────────
# Four rows of five, grouped like my resume. All 29 was too long and ten was too few. Only tools my projects or jobs use.
# Logos are Simple Icons (CC0), saved in scripts/icons; the ones in GLYPHS are Lucide line icons.
GLYPHS = {
    "sparkles": '<path d="M9.94 15.5A2 2 0 0 0 8.5 14.06l-6.14-1.58a.5.5 0 0 1 0-.96L8.5 9.94A2 2 0 0 0 9.94 8.5'
                'l1.58-6.14a.5.5 0 0 1 .96 0l1.58 6.14a2 2 0 0 0 1.44 1.44l6.14 1.58a.5.5 0 0 1 0 .96l-6.14 1.58'
                'a2 2 0 0 0-1.44 1.44l-1.58 6.14a.5.5 0 0 1-.96 0z"/><path d="M20 3v4M22 5h-4M4 17v2M5 18H3"/>',
    "sql": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
}
TOOLS = [
    ("AI", [("Claude API", "claude", "#D97757"), ("Claude Code", "claude", "#D97757"), ("AI agents", "sparkles", None),
            ("RAG", "sparkles", None), ("PyTorch", "pytorch", "#EE4C2C")]),
    ("LANGUAGES", [("TypeScript", "typescript", "#3178C6"), ("Python", "python", "#3776AB"),
                   ("JavaScript", "javascript", "#F7DF1E"), ("C++", "cplusplus", "#00599C"), ("SQL", "sql", None)]),
    ("FRAMEWORKS", [("React", "react", "#61DAFB"), ("Next.js", "nextdotjs", "#000000"), ("React Native", "react", "#61DAFB"),
                    ("Node.js", "nodedotjs", "#5FA04E"), ("Flask", "flask", "#3BABC3")]),
    ("DATA &amp; DEVOPS", [("Supabase", "supabase", "#3FCF8E"), ("PostgreSQL", "postgresql", "#4169E1"),
                           ("DuckDB", "duckdb", "#FFF000"), ("AWS", "amazonwebservices", "#FF9900"), ("Git", "git", "#F03C2E")]),
]


def logo_path(name):
    """The single <path d> of a Simple Icons SVG."""
    source = (HERE / "icons" / f"{name}.svg").read_text(encoding="utf-8")
    return source.split(' d="', 1)[1].split('"', 1)[0]


def readable(colour, t):
    """Brand colour, adjusted so it stays visible on this theme's background."""
    r, g, b = (int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if t is THEMES["dark"] and lum < 0.12:
        return t["text"]                       # black logos (Next.js) go white
    if t is THEMES["light"] and lum > 0.6:      # pale logos (React, JavaScript, DuckDB) darken on white
        return "#{:02x}{:02x}{:02x}".format(*(round(c * 255 * 0.6 / lum) for c in (r, g, b)))
    return colour


def tool(t, x, y, name, mark, colour, size, icon):
    """One logo and its name. No colour means a line icon in the accent colour."""
    if mark in GLYPHS:
        drawing = (f' fill="none" stroke="{t["accent"] if mark == "sparkles" else t["muted"]}" stroke-width="2" '
                   f'stroke-linecap="round" stroke-linejoin="round">{GLYPHS[mark]}')
    else:
        drawing = f'><path fill="{readable(colour, t)}" d="{logo_path(mark)}"/>'
    return (f'<svg x="{x:.1f}" y="{y - icon / 2 - size * 0.35:.1f}" width="{icon}" height="{icon}" viewBox="0 0 24 24"{drawing}</svg>'
            + text(f"{x + icon + 9:.1f}", y, size, t["body"], name))


def tools(t, phone=False):
    label = lambda x, y, size, words: text(x, y, size, t["muted"], words, ' font-weight="600" letter-spacing="1.2"').replace(SANS, MONO)
    parts = []
    if phone:                                  # each label over its tools, three to a line
        w, pad, block = PHONE, 22, 92
        h = len(TOOLS) * block + 18
        for g, (group, items) in enumerate(TOOLS):
            top = 34 + g * block
            parts.append(label(pad, top, 10.5, group))
            for i, item in enumerate(items):
                parts.append(tool(t, pad + (i % 3) * 110, top + 27 + (i // 3) * 26, *item, size=13, icon=14))
    else:                                      # each label beside its tools
        w, pad, first, pitch = WIDTH, 36, 176, 36
        h = len(TOOLS) * pitch + 32
        for g, (group, items) in enumerate(TOOLS):
            y = 39 + g * pitch
            parts.append(label(pad, y, 11, group))
            for i, item in enumerate(items):
                parts.append(tool(t, first + i * (w - pad - first + 14) / 5, y, *item, size=14, icon=16))
    names = "; ".join(f"{group.replace('&amp;', 'and').capitalize().replace('Ai', 'AI').replace('devops', 'DevOps')}: "
                      + ", ".join(name for name, _, _ in items) for group, items in TOOLS)
    return svg(w, h, "\n".join([frame(t, w, h), *parts]), f"Tools. {names}.")


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        cards = {"hero": hero(theme), "tools": tools(theme),
                 "hero-phone": hero(theme, phone=True), "tools-phone": tools(theme, phone=True)}
        for i, (key, (words, width)) in enumerate(BUTTONS.items()):
            cards[f"button-{key}"] = button(theme, words, width, filled=i == 0)
        for card, drawing in cards.items():
            (ASSETS / f"{card}-{name}.svg").write_text(drawing, encoding="utf-8")
    print(f"Wrote {len(cards) * len(THEMES)} cards to {ASSETS}")


if __name__ == "__main__":
    main()
