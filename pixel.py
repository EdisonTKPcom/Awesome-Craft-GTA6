#!/usr/bin/env python3
"""Dusk-workshop pixel banner for Awesome Craft GTA6. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "V": ["101", "101", "101", "101", "010"],
    "Y": ["101", "101", "010", "010", "010"],
    "6": ["011", "100", "110", "101", "011"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#f3e6d0"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Dusk sky
sky = ["#1a0e18", "#241426", "#2e1830", "#3a1c2c", "#4a2430", "#5a2c2c", "#6a3828"]
for i, c in enumerate(sky):
    r(0, i * 4, W, 4, c)
# horizon glow
r(0, 22, W, 2, "#c4844a")
r(0, 24, W, 2, "#8a4a38")
r(0, 26, W, 8, "#121018")
r(0, 26, W, 1, "#3a2a28")

title = "CRAFT GTA6"
tx, ty = 28, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#f3e6d0")

# Distant city blocks
for i, x in enumerate(range(4, 96, 5)):
    h = 3 + (i * 3) % 6
    r(x, 22 - h, 3, h, "#1c141c")
    if i % 2 == 0:
        r(x + 1, 22 - h + 1, 1, 1, "#e07a9a", "led")
    if i % 3 == 0:
        r(x + 1, 22 - 2, 1, 1, "#7ec8c4", "led2")

# Palm silhouettes, left and right
for base, flip in ((8, 1), (88, -1)):
    r(base, 18, 1, 8, "#0e0c10")
    r(base + flip, 17, 3, 1, "#0e0c10")
    r(base - flip, 18, 2, 1, "#0e0c10")
    r(base + flip, 19, 2, 1, "#0e0c10")
    r(base, 16, 1, 2, "#0e0c10")

# Workbench
r(2, 26, 96, 2, "#3a2e2a")
r(2, 28, 96, 5, "#161218")
r(2, 28, 96, 1, "#6a5040")

# Left: a street-map grid, as if opened on the bench
r(6, 13, 24, 13, "#141018")
r(6, 13, 24, 1, "#e07a9a")
for y in range(16, 24, 2):
    for x in range(8, 28, 2):
        col = "#2a8f7a" if (x + y) % 8 == 0 else "#2a2030"
        cls = "glow" if (x + y) % 8 == 0 else None
        r(x, y, 1, 1, col if (x + y) % 8 else "#7ec8c4", cls)

# Centre: archive drawers and a file lane
r(34, 13, 32, 13, "#141018")
r(34, 13, 32, 1, "#c4844a")
r(36, 16, 8, 6, "#1c1824")
r(37, 17, 6, 1, "#e07a9a", "led")
r(37, 19, 6, 1, "#c4844a", "led2")
r(46, 16, 8, 6, "#1c1824")
r(47, 17, 6, 1, "#7ec8c4", "glow")
r(47, 19, 6, 1, "#e0b070", "glow2")
r(56, 16, 8, 6, "#1c1824")
r(57, 17, 6, 1, "#3dbea0", "led3")
r(57, 19, 6, 1, "#e07a9a", "sweep")
r(36, 23, 28, 1, "#1a1420")
r(37, 23, 10, 1, "#c4844a", "sweep")
r(48, 23, 8, 1, "#7ec8c4", "led")

# Right: a script / hook workbench
r(70, 13, 24, 13, "#141018")
r(70, 13, 24, 1, "#7ec8c4")
r(72, 16, 20, 8, "#0e0c14")
r(74, 18, 4, 1, "#e07a9a", "led")
r(79, 17, 3, 1, "#7ec8c4", "led2")
r(83, 19, 5, 1, "#c4844a", "glow")
r(74, 21, 8, 1, "#3dbea0", "glow2")
r(84, 21, 4, 1, "#e0b070", "sweep")

# Ceiling neon ticks
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#e07a9a", "#7ec8c4", "#e0b070", "#c4844a"][i % 4]
    r(x, 8, 1, 1, col, cls)

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d8c4b4">'
    f"&gt; open tools, official vi pc sdk is not"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-gta6.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
