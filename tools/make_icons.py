#!/usr/bin/env python3
"""Site icons in the Poke*Plus family (DESIGN-SPEC §2, U10): flat shapes on a 256 grid, brand orange #F15A24 +
navy #1B1464, a "+" motif. Same approach as PokeGiftPlus's Tools/make_icon.py.
Writes img/<name>.svg and img/<name>.png (256 px) for each icon below. Needs Pillow.
Usage: python3 tools/make_icons.py   (from the repo root; any Python with Pillow, the .venv doesn't have it)"""

import math
import os

from PIL import Image, ImageDraw

ORANGE, NAVY = "#F15A24", "#1B1464"

# Shapes on a 256 grid, drawn in order:
#   ("rrect", (x0, y0, x1, y1), radius, colour)            filled rounded rectangle
#   ("ring",  (x0, y0, x1, y1), (radius, width), colour)   rounded-rectangle outline, drawn inside the box
#   ("disc",  (x0, y0, x1, y1), 0, colour)                 filled ellipse
#   ("oring", (x0, y0, x1, y1), width, colour)             ellipse outline, drawn inside the box
#   ("line",  [(x, y), …], width, colour)                  polyline with round ends
#   ("arc",   (cx, cy, r, start, end), width, colour)      clockwise arc from start to end (degrees, 0 = 3 o'clock),
#                                                          round ends


def question(cx, cy, r, w, c):
    """A question mark centred on (cx, cy): hook radius r, stroke width w."""
    a = cy - (2.5 * r + 2.6 * w) / 2 + r + w / 2  # centre of the hook
    dot = a + 1.5 * r + 1.5 * w
    return [("arc", (cx, a, r, 200, 90), w, c), ("line", [(cx, a + r), (cx, a + 1.5 * r)], w, c),
            ("disc", (cx - 0.6 * w, dot - 0.6 * w, cx + 0.6 * w, dot + 0.6 * w), 0, c)]


def plus(cx, cy, length, w, c):
    return [("rrect", (cx - w / 2, cy - length / 2, cx + w / 2, cy + length / 2), 3, c),
            ("rrect", (cx - length / 2, cy - w / 2, cx + length / 2, cy + w / 2), 3, c)]


def badge(x0, y0, size):
    """The suite's badge: a navy disc with an orange rim, holding an orange "?"."""
    g = size * 0.08
    return [("disc", (x0, y0, x0 + size, y0 + size), 0, ORANGE),
            ("disc", (x0 + g, y0 + g, x0 + size - g, y0 + size - g), 0, NAVY),
            *question(x0 + size / 2, y0 + size / 2, size * 0.16, size * 0.125, ORANGE)]


def lines(x0, y0, x1, y1, n, c):
    """n rounded text lines filling the box, every other one shorter."""
    h = (y1 - y0) / (2 * n - 1)
    return [("rrect", (x0, y0 + 2 * i * h, x1 - (i % 2) * (x1 - x0) * 0.3, y0 + (2 * i + 1) * h), h / 2, c)
            for i in range(n)]


ICONS = {
    # An open guide book: navy cover and spine, orange pages, text lines on the left page,
    # the suite's navy disc with an orange "+" on the right page.
    "pokeguideplus": ("PokeGuidePlus logo: an open guide book with the suite's +", [
        ("rrect", (12, 70, 244, 218), 18, NAVY),       # cover, seen around the pages
        ("rrect", (28, 42, 123, 200), 12, ORANGE),     # left page
        ("rrect", (133, 42, 228, 200), 12, ORANGE),    # right page
        ("rrect", (46, 74, 105, 88), 7, NAVY),         # text lines
        ("rrect", (46, 102, 105, 116), 7, NAVY),
        ("rrect", (46, 130, 105, 144), 7, NAVY),
        ("rrect", (46, 158, 88, 172), 7, NAVY),
        ("disc", (146, 86, 216, 156), 0, NAVY),        # the + badge
        ("rrect", (173, 101, 189, 141), 3, ORANGE),
        ("rrect", (161, 113, 201, 129), 3, ORANGE),
    ]),
    # A game in front of a console (the checker asks which Pokémon your games and consoles can still get): the "+" on
    # the game's label, a short list on the console's screen, a "?" badge on the console's corner (Victor's pick,
    # 2026-12-10, of seven variations). Generic shapes, no real console's outline or logo.
    "availability-checker": ("Availability Checker logo: a game and a console, a question-mark badge, the suite's +", [
        ("rrect", (84, 66, 222, 248), 22, ORANGE),       # console
        ("rrect", (100, 84, 206, 160), 10, NAVY),        # its screen…
        *lines(114, 100, 180, 144, 3, ORANGE),           # …showing a list
        *plus(162, 206, 34, 12, NAVY),                   # D-pad
        ("disc", (190, 196, 208, 214), 0, NAVY),         # button
        ("rrect", (10, 108, 126, 248), 14, NAVY),        # game cartridge, in front
        ("rrect", (24, 124, 112, 200), 8, ORANGE),       # its label…
        *plus(68, 162, 40, 14, NAVY),                    # …with the +
        *[("rrect", (x, 214, x + 8, 234), 4, ORANGE) for x in (38, 54, 70, 86)],  # grip ridges
        *badge(162, 2, 92),                              # the ? badge
    ]),
}


def arc_ends(geo):
    cx, cy, rad, start, end = geo
    point = lambda a: (cx + rad * math.cos(math.radians(a)), cy + rad * math.sin(math.radians(a)))
    return point(start), point(end), int((end - start) % 360 > 180)


def svg(title, shapes):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">',
             f"  <!-- {title}. Brand orange {ORANGE}, navy {NAVY}. Made by tools/make_icons.py. -->"]
    for kind, geo, r, c in shapes:
        if kind == "line":
            pts = " ".join(f"{x},{y}" for x, y in geo)
            parts.append(f'  <polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{r}" '
                         'stroke-linecap="round" stroke-linejoin="round"/>')
            continue
        if kind == "arc":
            (sx, sy), (ex, ey), large = arc_ends(geo)
            parts.append(f'  <path d="M{sx:.2f},{sy:.2f} A{geo[2]},{geo[2]} 0 {large} 1 {ex:.2f},{ey:.2f}" fill="none" '
                         f'stroke="{c}" stroke-width="{r}" stroke-linecap="round"/>')
            continue
        x0, y0, x1, y1 = geo
        if kind == "disc":
            parts.append(f'  <ellipse cx="{(x0 + x1) / 2}" cy="{(y0 + y1) / 2}" rx="{(x1 - x0) / 2}" '
                         f'ry="{(y1 - y0) / 2}" fill="{c}"/>')
        elif kind == "oring":
            parts.append(f'  <ellipse cx="{(x0 + x1) / 2}" cy="{(y0 + y1) / 2}" rx="{(x1 - x0 - r) / 2}" '
                         f'ry="{(y1 - y0 - r) / 2}" fill="none" stroke="{c}" stroke-width="{r}"/>')
        elif kind == "ring":
            rad, w = r
            h = w / 2
            parts.append(f'  <rect x="{x0 + h}" y="{y0 + h}" width="{x1 - x0 - w}" height="{y1 - y0 - w}" '
                         f'rx="{rad - h}" fill="none" stroke="{c}" stroke-width="{w}"/>')
        else:
            parts.append(f'  <rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="{r}" fill="{c}"/>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def render(shapes, size):
    big = 4096
    s = big / 256
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for kind, geo, r, c in shapes:
        if kind == "line":
            pts = [(x * s, y * s) for x, y in geo]
            w = int(r * s)
            d.line(pts, fill=c, width=w, joint="curve")
            for x, y in (pts[0], pts[-1]):
                d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=c)
            continue
        if kind == "arc":
            cx, cy, rad, start, end = geo
            w = r * s
            d.arc(((cx - rad - r / 2) * s, (cy - rad - r / 2) * s, (cx + rad + r / 2) * s, (cy + rad + r / 2) * s),
                  start, end, fill=c, width=int(w))
            for x, y in arc_ends(geo)[:2]:
                d.ellipse((x * s - w / 2, y * s - w / 2, x * s + w / 2, y * s + w / 2), fill=c)
            continue
        box = tuple(v * s for v in geo)
        if kind == "disc":
            d.ellipse(box, fill=c)
        elif kind == "oring":
            d.ellipse(box, outline=c, width=int(r * s))
        elif kind == "ring":
            d.rounded_rectangle(box, radius=r[0] * s, outline=c, width=int(r[1] * s))
        else:
            d.rounded_rectangle(box, radius=r * s, fill=c)
    return img.resize((size, size), Image.LANCZOS)


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for name, (title, shapes) in ICONS.items():
        with open(os.path.join(root, "img", f"{name}.svg"), "w") as f:
            f.write(svg(title, shapes))
        render(shapes, 256).save(os.path.join(root, "img", f"{name}.png"), optimize=True)
