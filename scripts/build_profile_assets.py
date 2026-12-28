"""Draw the SVG cards in assets/ for my GitHub profile README, to match kimcaleb.com.

Every card is written twice, for GitHub's dark and light themes:
  hero            the same words as the hero on the site, beside the CK logo
  tools           the ten tools I use most, in two rows
  button-<name>   the links under the hero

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

WIDTH = 840   # about how wide GitHub shows a profile README, so text appears at its real size


def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">\n'
            f"<title>{title}</title>\n{body}\n</svg>\n")


def frame(t, height, radius=14):
    return (f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="{radius}" '
            f'fill="{t["bg"]}" stroke="{t["border"]}"/>')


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


def hero(t):
    h, x, size = 288, 44, 78
    lines = [f'<line x1="{n}" y1="1" x2="{n}" y2="{h - 1}"/>' for n in range(40, WIDTH, 40)]
    lines += [f'<line x1="1" y1="{n}" x2="{WIDTH - 1}" y2="{n}"/>' for n in range(40, h, 40)]
    scale, logo = size / 1000, 132
    lx, ly = WIDTH - 60 - logo, 70
    paths = "".join(f'<path fill-rule="evenodd" d="{d}"/>' for d in LOGO)
    body = f"""{frame(t, h)}
<g stroke="{t['grid']}" stroke-opacity="{t['grid_alpha']}">{"".join(lines)}</g>
{text(x, 66, 14.5, t['muted'], LABEL, ' font-weight="600" letter-spacing="0.4"')}
<g transform="translate({x - 4} 145) scale({scale})"><path fill="{t['text']}" d="{NAME}"/><path fill="{t['accent']}" transform="translate({NAME_WIDTH} 0)" d="{PERIOD}"/></g>
{text(x, 197, 22, t['text'], LINE)}
<g transform="translate({x} 217) scale(.107)"><path transform="translate(-49 -6)" d="M94 15H157L193 51V195L157 231H94L58 195V51Z M107 47 90 64V182L107 199H144L161 182V64L144 47Z" fill="#ba0c2f" fill-rule="evenodd" stroke="{t['scarlet_ring']}" stroke-width="17" paint-order="stroke"/></g>
{text(x + 27, 236, 18, t['muted'], SCHOOL)}
<rect x="{lx + 12}" y="{ly + 12}" width="{logo}" height="{logo}" fill="none" stroke="{t['border']}" stroke-width="2"/>
<rect x="{lx}" y="{ly}" width="{logo}" height="{logo}" fill="{t['bg']}"/>
<g transform="translate({lx} {ly}) scale({logo / 156:.4f})" fill="{t['text']}">{paths}</g>
<circle cx="{lx}" cy="{ly + logo}" r="19" fill="{t['text']}" stroke="{t['bg']}" stroke-width="4"/>
<path d="M{lx} {ly + logo - 9}V{ly + logo + 9}M{lx - 5.5} {ly + logo - 3.5}H{lx + 5.5}" stroke="{t['bg']}" stroke-width="2" stroke-linecap="round"/>"""
    return svg(WIDTH, h, body, f"Caleb Kim. Software and AI Engineer. {LINE} {SCHOOL}.")


# ── Buttons ───────────────────────────────────────────────────────────────────
BUTTONS = {"portfolio": ("kimcaleb.com", 106), "resume": ("R&#233;sum&#233;", 72),
           "linkedin": ("LinkedIn", 76), "email": ("Email", 58)}


def button(t, words, width, filled):
    h = 34
    fill, ink = (t["text"], t["bg"]) if filled else (t["bg"], t["text"])
    edge = t["text"] if filled else t["border"]
    body = (f'<rect x="0.5" y="0.5" width="{width - 1}" height="{h - 1}" rx="6" fill="{fill}" stroke="{edge}"/>'
            + text(width / 2, 22, 13.5, ink, words, ' font-weight="500" text-anchor="middle"'))
    return svg(width, h, body, words)


# ── Tools ─────────────────────────────────────────────────────────────────────
# Ten at most, and only ones my own projects or jobs use. Logos are Simple Icons (CC0), saved in scripts/icons.
TOOLS = [
    ("TypeScript", "typescript", "#3178C6"), ("Python", "python", "#3776AB"), ("React", "react", "#61DAFB"),
    ("Next.js", "nextdotjs", "#000000"), ("Claude API", "claude", "#D97757"),
    ("C++", "cplusplus", "#00599C"), ("PyTorch", "pytorch", "#EE4C2C"), ("Flask", "flask", "#3BABC3"),
    ("Supabase", "supabase", "#3FCF8E"), ("Git", "git", "#F03C2E"),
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
    if t is THEMES["light"] and lum > 0.6:      # pale logos (React) darken on white
        return "#{:02x}{:02x}{:02x}".format(*(round(c * 255 * 0.6 / lum) for c in (r, g, b)))
    return colour


def tools(t):
    columns, pad, pitch = 5, 36, 42
    rows = -(-len(TOOLS) // columns)
    h = rows * pitch + 32
    step = (WIDTH - 2 * pad + 24) / columns
    parts = [frame(t, h)]
    for i, (name, mark, colour) in enumerate(TOOLS):
        x, y = pad + (i % columns) * step, 27 + (i // columns) * pitch
        parts.append(f'<svg x="{x:.1f}" y="{y}" width="20" height="20" viewBox="0 0 24 24">'
                     f'<path fill="{readable(colour, t)}" d="{logo_path(mark)}"/></svg>')
        parts.append(text(f"{x + 31:.1f}", y + 15.5, 15.5, t["body"], name))
    return svg(WIDTH, h, "\n".join(parts), "Tools: " + ", ".join(name for name, _, _ in TOOLS) + ".")


def main():
    ASSETS.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        cards = {"hero": hero(theme), "tools": tools(theme)}
        for i, (key, (words, width)) in enumerate(BUTTONS.items()):
            cards[f"button-{key}"] = button(theme, words, width, filled=i == 0)
        for card, drawing in cards.items():
            (ASSETS / f"{card}-{name}.svg").write_text(drawing, encoding="utf-8")
    print(f"Wrote {len(cards) * len(THEMES)} cards to {ASSETS}")


if __name__ == "__main__":
    main()
