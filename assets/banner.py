"""Draws the banner: scattered points settle around a clear line, except one. python assets/banner.py"""
import math
import random
from pathlib import Path

THEMES = {"light": ("#1f2328", "#59636e", "#0969da", "#8c959f"), "dark": ("#f0f6fc", "#9198a1", "#4493f8", "#6e7681")}
OUTLIER = "#e8710a"
W, H, X0, X1 = 860, 190, 540, 850


def trend(x):
    u = (x - X0) / (X1 - X0)
    return 150 - 105 / (1 + math.exp(-7 * (u - .5))) - 12 * u


for theme, (ink, dim, accent, point) in THEMES.items():
    rng = random.Random(7)
    css, dots = [], []
    for i in range(46):
        x = X0 + (X1 - X0) * (i + .5) / 46
        y = trend(x) + rng.gauss(0, 7)
        dx, dy = rng.uniform(-45, 45), rng.uniform(18, 172) - y
        css.append(f"@keyframes p{i}{{from{{transform:translate({dx:.0f}px,{dy:.0f}px);opacity:.25}}}}.p{i}{{animation-name:p{i}}}")
        dots.append(f'<circle class="p p{i}" cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{point}"/>')
    # the one that won't settle: it drifts in with the rest, then stays off the line
    css.append(".o{animation:o 2.2s cubic-bezier(.3,0,.2,1) .5s both,sway 5s ease-in-out 3.8s infinite}@keyframes o{from{transform:translate(-40px,30px);opacity:.25}}@keyframes sway{50%{transform:translateY(-6px)}}")
    dots.append(f'<circle class="o" cx="772" cy="136" r="5" fill="{OUTLIER}"/>')
    curve = "M" + "L".join(f"{x} {trend(x):.1f}" for x in range(X0, X1 + 1, 5))
    Path(__file__).with_name(f"banner-{theme}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Hari Samhita. Machine learning, LLM systems and data">
<style>text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}
.p{{animation:2.2s cubic-bezier(.3,0,.2,1) .5s both}}.c{{stroke-dasharray:420;animation:c 1.6s ease-in-out 2.1s both}}@keyframes c{{from{{stroke-dashoffset:420}}}}
{"".join(css)}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<text x="0" y="84" font-size="50" font-weight="700" fill="{ink}">Hari Samhita</text>
<text x="1" y="122" font-size="22" fill="{dim}">Machine learning, LLM systems and data</text>
{"".join(dots)}
<path class="c" d="{curve}" fill="none" stroke="{accent}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
''', encoding="utf-8", newline="\n")
