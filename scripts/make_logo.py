"""Builds BrightWyre logo SVGs. Wordmark: Inter Display ExtraBold (SIL OFL) converted to outlines.

Mark: a house (the home) holding a lightning bolt, with a wire line across the base
ending in two terminals, plus a small four-point spark for "bright".
Colors: midnight #1b1f4b, volt yellow #facc15, amber #a16207 / #fde68a, white.
Run: python3 scripts/make_logo.py src/static/img/brand
"""
import os
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

NAVY, VOLT, AMBER, AMBER_SOFT, WHITE = "#1b1f4b", "#facc15", "#a16207", "#fde68a", "#ffffff"
font = TTFont("/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf")
gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
upm = font["head"].unitsPerEm


def text_paths(text, size, x0, baseline, tracking=-0.02):
    s = size / upm
    out, x = [], x0
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, baseline)))
        out.append(pen.getCommands())
        x += hmtx[g][0] * s + tracking * size
    return out, x - tracking * size


# ---- the mark (viewBox 64x64)
HOUSE = "M32 4.5 4.5 27.2c-1.7 1.4-.7 4.1 1.5 4.1H10V56a3.5 3.5 0 0 0 3.5 3.5h37A3.5 3.5 0 0 0 54 56V31.3h4c2.2 0 3.2-2.7 1.5-4.1L32 4.5z"
BOLT = "M35.5 15.5 21.5 37h9l-3.5 15.5 15.5-23h-9.5l2.5-14z"
WIRE = "M14 52.2h36v2.6H14z"
TERM_L = "M12 50.5h5v6h-5z"
TERM_R = "M47 50.5h5v6h-5z"
SPARK = "M49 8c.5 3 1.5 4 4.5 4.5-3 .5-4 1.5-4.5 4.5-.5-3-1.5-4-4.5-4.5 3-.5 4-1.5 4.5-4.5z"


def mark(house, bolt, wire, term, spark, small=False):
    sp = "" if small else f'<path d="{SPARK}" fill="{spark}"/>'
    wr = "" if small else (f'<path d="{WIRE}" fill="{wire}"/><path d="{TERM_L}" fill="{term}"/><path d="{TERM_R}" fill="{term}"/>')
    return f'<path d="{HOUSE}" fill="{house}"/>{wr}<path d="{BOLT}" fill="{bolt}"/>{sp}'


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')


OUT = sys.argv[1] if len(sys.argv) > 1 else "."
files = {}
std = (NAVY, VOLT, VOLT, AMBER_SOFT, AMBER)
files["brightwyre-mark.svg"] = svg(64, 64, mark(*std), "BrightWyre")
files["brightwyre-mark-small.svg"] = svg(64, 64, mark(*std, small=True), "BrightWyre")
files["brightwyre-mark-mono.svg"] = svg(64, 64, mark(NAVY, WHITE, WHITE, WHITE, NAVY), "BrightWyre")
app = (WHITE, NAVY, NAVY, AMBER, VOLT)
files["brightwyre-app-icon.svg"] = svg(64, 64,
    f'<rect width="64" height="64" rx="14" fill="{NAVY}"/><g transform="translate(8 7) scale(.75)">{mark(WHITE, "#d4a20c", NAVY, AMBER, VOLT)}</g>', "BrightWyre")
files["brightwyre-app-icon-small.svg"] = svg(64, 64,
    f'<rect width="64" height="64" rx="14" fill="{NAVY}"/><g transform="translate(6.4 5.6) scale(.8)"><path d="{HOUSE}" fill="{VOLT}"/><path d="{BOLT}" fill="{NAVY}"/></g>', "BrightWyre")


def lockup(a_c, b_c, m):
    size, base = 46, 48
    a, x = text_paths("Bright", size, 76, base)
    b, x2 = text_paths("Wyre", size, x + 0.5, base)
    w = int(x2 + 4)
    body = (mark(*m) + f'<g fill="{a_c}">' + "".join(f'<path d="{d}"/>' for d in a)
            + f'</g><g fill="{b_c}">' + "".join(f'<path d="{d}"/>' for d in b) + "</g>")
    return svg(w, 64, body, "BrightWyre"), w


files["brightwyre-logo.svg"], W = lockup(NAVY, AMBER, std)
files["brightwyre-logo-reversed.svg"], _ = lockup(WHITE, VOLT, (VOLT, NAVY, WHITE, AMBER_SOFT, VOLT))
files["brightwyre-logo-mono.svg"], _ = lockup(NAVY, NAVY, (NAVY, WHITE, WHITE, WHITE, NAVY))

for name, data in files.items():
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(data)
print("lockup width", W)
