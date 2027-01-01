"""palette.py — section hues for 编辑部图解.

usage: python -I palette.py <n_sections> [brand_hex ...] [--bg=cream|white]   (default white; cream = very light beige)
Prints CSS for n section hues + tints, plus paper/ink tokens.

Rule: every section gets ONE muted hue (navigation colour).
- With a brand colour, section 1 is the brand hue, muted to "printed ink".
- The other sections are spaced around the wheel at the same lightness and chroma, so no section shouts louder than another.
- A second brand colour becomes section 2.
- Each tint is the same hue at ~94% lightness: the panel fill on paper.
- Without a brand colour it falls back to the editorial set: forest, ink-blue, teal, rust, ochre, plum.
"""
import sys, math

def srgb_to_lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def lin_to_srgb(c): c = max(0, min(1, c)); return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055

def hex_to_oklch(h):
    h = h.lstrip('#'); r, g, b = (srgb_to_lin(int(h[i:i+2], 16) / 255) for i in (0, 2, 4))
    l = 0.4122214708*r + 0.5363325363*g + 0.0514459929*b
    m = 0.2119034982*r + 0.6806995451*g + 0.1073969566*b
    s = 0.0883024619*r + 0.2817188376*g + 0.6299787005*b
    l, m, s = (x ** (1/3) for x in (l, m, s))
    L = 0.2104542553*l + 0.7936177850*m - 0.0040720468*s
    A = 1.9779984951*l - 2.4285922050*m + 0.4505937099*s
    B = 0.0259040371*l + 0.7827717662*m - 0.8086757660*s
    return L, math.hypot(A, B), math.degrees(math.atan2(B, A)) % 360

def oklch_to_hex(L, C, H):
    for _ in range(40):  # reduce chroma until in gamut
        a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
        l = (L + 0.3963377774*a + 0.2158037573*b) ** 3
        m = (L - 0.1055613458*a - 0.0638541728*b) ** 3
        s = (L - 0.0894841775*a - 1.2914855480*b) ** 3
        rgb = (4.0767416621*l - 3.3077115913*m + 0.2309699292*s,
               -1.2684380046*l + 2.6097574011*m - 0.3413193965*s,
               -0.0041960863*l - 0.7034186147*m + 1.7076147010*s)
        if all(-0.001 <= x <= 1.001 for x in rgb): break
        C *= 0.92
    return '#' + ''.join(f'{round(lin_to_srgb(x) * 255):02X}' for x in rgb)

FALLBACK = [150, 262, 35, 200, 70, 330]  # green, cobalt, brick, teal, amber, plum (OKLCH hue)
WARM = lambda h: h < 110 or h > 300
# bold but printable (her ask 2026-11-11: richer, more distinct section colours)
INK_L, INK_C = 0.50, 0.135      # --h   headline / accents / key numbers
TINT_L, TINT_C = 0.925, 0.045   # --t   panel fill (clearly coloured, not grey)
SOFT_L, SOFT_C = 0.965, 0.022   # --f   figure-box fill, so the whole unit is colour-coded

args = sys.argv[1:]
bg = "white"  # default white (her choice 2026-11-11); --bg=cream for very light beige
for a in list(args):
    if a.startswith("--bg="): bg = a[5:]; args.remove(a)
PAPER = {"cream": "--paper:#FBF8F2; --paper2:#F2EDE4; --rule:#E2DBCF;",   # alternative
         "white": "--paper:#FFFFFF; --paper2:#F5F3EF; --rule:#E4E0D8;"}[bg]
n = int(args[0]) if args else 4
brands = [hex_to_oklch(h) for h in args[1:]]
hues = [b[2] for b in brands]
if not hues: hues = FALLBACK[:n]
dist = lambda a, b: min(abs(a - b), 360 - abs(a - b))
while len(hues) < n:  # far from all chosen hues, and opposite temperature to the previous section
    hues.append(max(FALLBACK, key=lambda h: min(dist(h, x) for x in hues) + (60 if WARM(h) != WARM(hues[-1]) else 0)))
print(":root{ " + PAPER + " --ink:#1F1D1A; --mute:#6E685F;")
for i, h in enumerate(hues[:n], 1):
    print(f"  --h{i}:{oklch_to_hex(INK_L, INK_C, h)}; --t{i}:{oklch_to_hex(TINT_L, TINT_C, h)}; --f{i}:{oklch_to_hex(SOFT_L, SOFT_C, h)};")
print("}")
print("/* use: <section class=\"u\" style=\"--h:var(--h1);--t:var(--t1);--f:var(--f1)\"> */")
