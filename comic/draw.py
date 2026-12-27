"""Draws the pictures in the profile README: a confident claim, and the question behind it.

    python comic/draw.py
"""
from pathlib import Path

HERE = Path(__file__).parent
README = (HERE.parent / "README.md").read_text(encoding="utf-8")
INK, RED, WHITE, GREY = "#1d2433", "#e63946", "#ffffff", "#5b6475"
YELLOW, BLUE, GREEN, PINK = "#ffd166", "#8ecae6", "#95d5b2", "#f7a8b8"
FONT = '-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif'
STYLE = f"text{{font-family:{FONT};fill:{INK}}}.i{{fill:none;stroke:{INK};stroke-width:4;stroke-linecap:round;stroke-linejoin:round}}"
CALM = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


# ---- small shapes
def line(d, more=""): return f'<path class="i" d="{d}" {more}/>'
def box(x, y, w, h, fill=WHITE, r=6, more=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="4" {more}/>'
def dot(x, y, r, fill=INK, more=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {more}/>'
def ring(x, y, r, fill=WHITE, more=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="4" {more}/>'
def text(x, y, s, size=16, more='text-anchor="middle" font-weight="700"'): return f'<text x="{x}" y="{y}" font-size="{size}" {more}>{s}</text>'
def rows(x, y, w, n, gap=11, colour=INK, wide=4): return "".join(f'<line x1="{x}" x2="{x + w * (1 if i % 3 != 2 else .6):.0f}" y1="{y + gap * i}" y2="{y + gap * i}" stroke="{colour}" stroke-width="{wide}" stroke-linecap="round"/>' for i in range(n))
def group(inner, x=0, y=0, cls=""): return f'<g transform="translate({x},{y})"><g class="{cls}">{inner}</g></g>'


def robot(x, y, eyes="", s=1.0):
    """feet at (x, y)"""
    return (f'<g transform="translate({x},{y}) scale({s})">' + line("M0-104V-92") + dot(0, -109, 6, RED, f'stroke="{INK}" stroke-width="3"') + box(-34, -92, 68, 48, WHITE, 12)
            + f'<g class="{eyes}">{dot(-13, -68, 6)}{dot(13, -68, 6)}</g>' + box(-24, -44, 48, 34, WHITE, 8) + line("M-12-10V0M12-10V0") + "</g>")


def bubble(x, y, w, h, tail):
    return f'<path d="M{x + 12} {y}H{x + w - 12}Q{x + w} {y} {x + w} {y + 12}V{y + h - 12}Q{x + w} {y + h} {x + w - 12} {y + h}H{x + 46}L{tail[0]} {tail[1]}L{x + 24} {y + h}H{x + 12}Q{x} {y + h} {x} {y + h - 12}V{y + 12}Q{x} {y} {x + 12} {y}Z" fill="{WHITE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'


COLOURS = {YELLOW: "churn explain ocr", BLUE: "procurement rbi research", GREEN: "restock drift campaign", PINK: "bank lexgate clauses tests", "#ffb58a": "soc logpulse", "#cdb4f6": "snow brain"}


def panel(name, claim, question, scene, css=""):
    if f"comic/{name}.svg" not in README:                         # only draw what the page shows
        return
    colour = next(c for c, names in COLOURS.items() if name in names.split())
    alt = f"{claim} {question}"
    (HERE / f"{name}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 282" role="img" aria-label="{alt}">
<style>{STYLE}{css}
.q{{animation:pop 9s ease-out infinite;transform-origin:22px 262px}}@keyframes pop{{0%,14%{{opacity:0;transform:scale(.8)}}18%{{opacity:1;transform:scale(1.05)}}21%,97%{{opacity:1;transform:scale(1)}}100%{{opacity:0}}}}
{CALM}</style>
<clipPath id="a"><rect x="3" y="3" width="414" height="276" rx="14"/></clipPath>
<g clip-path="url(#a)"><rect width="420" height="282" fill="{WHITE}"/><rect width="420" height="190" fill="{colour}"/>
<clipPath id="b"><rect width="420" height="188"/></clipPath><g clip-path="url(#b)">{scene}</g>
<line x1="0" x2="420" y1="190" y2="190" stroke="{INK}" stroke-width="4"/>
{text(22, 224, claim, 19, f'style="fill:{GREY}"')}
<g class="q">{text(22, 258, question, 24, f'font-weight="800" style="fill:{RED}"')}</g></g>
<rect x="3" y="3" width="414" height="276" rx="14" fill="none" stroke="{INK}" stroke-width="5"/>
</svg>
''', encoding="utf-8", newline="\n")


def header():
    claims = ["It&#8217;s 99% accurate", "It&#8217;s in the contract", "The coupon worked", "The AI explained why"]
    each, total = 4, 16
    css, body = [], []
    p = lambda s: f"{100 * s / total:.2f}%"  # noqa: E731
    for i, c in enumerate(claims):
        a = i * each
        off = f"0%,{p(a)}{{opacity:0}}" if i else "0%{opacity:0}"
        css.append(f"@keyframes c{i}{{{off}{p(a + .35)},{p(a + 3.7)}{{opacity:1}}{p(a + 3.95)},100%{{opacity:0}}}}.c{i}{{animation:c{i} {total}s infinite}}")
        body.append(text(742, 226, c, 58, f'class="c{i}" text-anchor="end" font-weight="800"{" opacity=\"0\"" if i else ""}'))
    # the full stop stays where it is, and the hook of a question mark grows out of it
    css.append(f".hook{{stroke-dasharray:130;animation:hook {each}s ease-in-out infinite}}@keyframes hook{{0%,38%{{stroke-dashoffset:130}}58%,93%{{stroke-dashoffset:0}}98%,100%{{stroke-dashoffset:-130}}}}"
               f".stop{{animation:stop {each}s infinite;transform-origin:776px 220px}}@keyframes stop{{0%,30%{{transform:scale(1)}}35%{{transform:scale(1.5,.7)}}40%{{transform:scale(.85,1.2)}}45%,100%{{transform:scale(1)}}}}")
    (HERE / "header.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 276" role="img" aria-label="Hari Samhita. Confident sentences go by, and each full stop turns into a question mark.">
<style>{STYLE}{"".join(css)}{CALM}</style>
<rect x="3" y="3" width="854" height="270" rx="18" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/>
{text(40, 72, "Hari Samhita", 46, 'font-weight="800"')}
{text(40, 110, "I build AI systems, and I question the answers they give.", 24, "")}
<line x1="3" x2="857" y1="140" y2="140" stroke="{INK}" stroke-width="4"/>
{"".join(body)}
<circle class="stop" cx="776" cy="220" r="9" fill="{RED}"/>
<path class="hook" d="M758 178C758 160 794 156 796 176C798 190 776 190 776 206" fill="none" stroke="{RED}" stroke-width="11" stroke-linecap="butt"/>
</svg>
''', encoding="utf-8", newline="\n")


def ending():
    """The header in reverse: the question is answered, so its hook folds back into a full stop."""
    claims, each = ["It showed me the paragraph", "The simple rule was enough", "It said it didn&#8217;t know"], 4
    total = each * len(claims)
    css, body = [], []
    p = lambda s: f"{100 * s / total:.2f}%"  # noqa: E731
    for i, c in enumerate(claims):
        a = i * each
        off = f"0%,{p(a)}{{opacity:0}}" if i else "0%{opacity:0}"
        css.append(f"@keyframes c{i}{{{off}{p(a + .35)},{p(a + 3.7)}{{opacity:1}}{p(a + 3.95)},100%{{opacity:0}}}}.c{i}{{animation:c{i} {total}s infinite}}")
        body.append(text(764, 96, c, 50, f'class="c{i}" text-anchor="end" font-weight="800"{" opacity=\"0\"" if i else ""}'))
    css.append(f".hook{{stroke-dasharray:130;stroke-dashoffset:130;animation:hook {each}s ease-in-out infinite}}@keyframes hook{{0%,3%{{stroke-dashoffset:130}}10%,34%{{stroke-dashoffset:0}}52%,100%{{stroke-dashoffset:130}}}}"
               f".stop{{animation:stop {each}s infinite;transform-origin:794px 90px}}@keyframes stop{{0%,50%{{transform:scale(1);fill:{RED}}}58%{{transform:scale(1.7);fill:#0b7a4b}}66%,96%{{transform:scale(1.15);fill:#0b7a4b}}100%{{transform:scale(1);fill:{RED}}}}}")
    (HERE / "ending.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 146" role="img" aria-label="Question marks fold back into full stops: it showed me the paragraph, the simple rule was enough, it said it didn&#8217;t know.">
<style>{STYLE}{"".join(css)}{CALM}</style>
<rect x="3" y="3" width="854" height="140" rx="18" fill="{GREEN}" stroke="{INK}" stroke-width="6"/>
{"".join(body)}
<path class="hook" d="M776 48C776 30 812 26 814 46C816 60 794 60 794 76" fill="none" stroke="{RED}" stroke-width="11"/>
<circle class="stop" cx="794" cy="90" r="9" fill="#0b7a4b"/>
</svg>
''', encoding="utf-8", newline="\n")


def looks_right():
    # a crystal ball with the answers hidden underneath
    panel("churn", "The model is 99% right.", "About the future? How?",
          group(box(0, 0, 118, 40, WHITE, 3) + text(66, 27, "answers", 19), 196, 142, "slip") + dot(210, 84, 62, "#cdb4f6", f'stroke="{INK}" stroke-width="4"') + line("M172 62Q182 42 204 38", 'style="stroke:#fff"')
          + text(210, 97, "99%", 36) + f'<path d="M158 142H262L280 188H140Z" fill="{INK}"/>' + "".join(f'<g class="tw t{i}">{line(f"M{x} {y - 11}V{y + 11}M{x - 11} {y}H{x + 11}")}</g>' for i, (x, y) in enumerate([(92, 60), (330, 46), (120, 122), (352, 106)])),
          ".slip{animation:slip 4.5s ease-in-out infinite}@keyframes slip{0%,30%{transform:translateX(-30px)}55%,80%{transform:translateX(74px)}100%{transform:translateX(-30px)}}.tw{animation:tw 1.6s infinite alternate}.t1{animation-delay:.5s}.t2{animation-delay:.9s}.t3{animation-delay:.2s}@keyframes tw{to{opacity:.1}}")
    # peeking at the answer key during the exam
    panel("bank", "The smarter model wins.", "Or did it see the answer key?",
          robot(150, 156, "peek") + box(70, 140, 160, 12, INK, 2) + line("M84 152V190M216 152V190") + box(106, 122, 54, 18, WHITE, 2)
          + group(box(0, 0, 104, 132, WHITE, 4) + text(52, 30, "how we", 17) + text(52, 50, "labelled it", 17) + rows(16, 72, 72, 5), 278, 34),
          ".peek{animation:peek 4s infinite}@keyframes peek{0%,35%{transform:translate(-4px,5px)}45%,80%{transform:translate(9px,-1px)}90%,100%{transform:translate(-4px,5px)}}")
    # a reason that changes when nothing much did
    panel("explain", "The AI explained why.", "And if I nudge it slightly?",
          robot(96, 184) + bubble(166, 28, 214, 66, (142, 108)) + text(273, 69, "Because of age.", 22, 'class="r1" text-anchor="middle" font-weight="700"') + text(273, 69, "Because of job.", 22, 'class="r2" text-anchor="middle" font-weight="700" opacity="0"')
          + line("M196 150H372") + group(ring(0, 0, 13, RED), 270, 150, "knob") + text(284, 182, "a tiny nudge", 15),
          ".r1{animation:r1 4s infinite}.r2{animation:r2 4s infinite}@keyframes r1{0%,46%{opacity:1}50%,96%{opacity:0}100%{opacity:1}}@keyframes r2{0%,46%{opacity:0}50%,96%{opacity:1}100%{opacity:0}}.knob{animation:knob 4s infinite}@keyframes knob{0%,42%{transform:translateX(0)}48%,92%{transform:translateX(12px)}100%{transform:translateX(0)}}")
    # two columns read straight across
    words = [["The", "cat", "sat."], ["Dogs", "chase", "cars."]]
    panel("ocr", "It read every word.", "In which order?",
          box(106, 16, 208, 190, WHITE, 4) + line("M210 34V190", f'style="stroke:#c9ced8;stroke-dasharray:2 9"')
          + "".join(f'<rect class="hl h{2 * r + c}" x="{120 + 100 * c}" y="{38 + 46 * r}" width="80" height="34" rx="5" fill="{RED}" opacity="0"/>' + text(160 + 100 * c, 62 + 46 * r, words[c][r], 20) for r in range(3) for c in range(2)),
          "".join(f".h{k}{{animation:h 4.8s {.7 * k:.1f}s infinite}}" for k in range(6)) + "@keyframes h{0%,13%{opacity:.4}16%,100%{opacity:0}}")


def in_there():
    bell = "M-15 12Q-11 8-11-3Q-11-15 0-15Q11-15 11-3Q11 8 15 12Z"
    bells = "".join(group(f'<path d="{bell}" fill="{RED if (r, c) == (2, 5) else WHITE}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>{dot(0, 16, 4)}', 38 + 43 * c, 32 + 45 * r, f"b b{(3 * r + 5 * c) % 5}") for r in range(4) for c in range(9))
    panel("soc", "The alarm went off.", "Which one of the 2,828?", bells, ".b{animation:b .5s infinite alternate ease-in-out}" + "".join(f".b{i}{{animation-delay:-{.13 * i:.2f}s}}" for i in range(5)) + "@keyframes b{from{transform:rotate(-13deg)}to{transform:rotate(13deg)}}")
    logs = "".join(f'<rect x="{24}" y="{16 * i}" width="{[250, 190, 310, 160, 280, 220][i % 6]}" height="7" rx="3" fill="{RED if i == 9 else "#8b97a8"}"/>' for i in range(18))
    panel("logpulse", "It&#8217;s all in the logs.", "Who reads a million lines?",
          box(44, 14, 332, 150, INK, 8) + '<clipPath id="s"><rect x="50" y="20" width="320" height="138"/></clipPath>' + f'<g clip-path="url(#s)"><g transform="translate(44,24)"><g class="roll">{logs}<g transform="translate(0,288)">{logs}</g></g></g></g>' + line("M180 166V190M240 166V190M150 188H270"),
          ".roll{animation:roll 5s linear infinite}@keyframes roll{to{transform:translateY(-288px)}}")
    stack = "".join(box(x, 168 - 15 * i, 150, 15, WHITE, 2) for i, x in enumerate([54, 62, 50, 58, 66, 52, 60, 56, 64]))
    panel("procurement", "It&#8217;s in the contract.", "Which contract? Which page?",
          stack + "".join(box(x, 168 - 15 * i, 130, 15, WHITE, 2) for i, x in enumerate([236, 242, 230, 238, 246, 234])) + group(ring(0, 0, 30, "#fff8d6") + line("M22 22L50 50", 'style="stroke-width:10"') + text(0, 10, "?", 28), 150, 70, "seek"),
          ".seek{animation:seek 6s ease-in-out infinite}@keyframes seek{0%,100%{transform:translate(-40px,30px)}30%{transform:translate(30px,-10px)}55%{transform:translate(120px,50px)}80%{transform:translate(170px,20px)}}")
    panel("clauses", "Both sides signed it.", "Did they read clause 19?",
          box(76, 14, 268, 190, WHITE, 4) + text(96, 48, "4. Pay within 30 days.", 20, 'font-weight="700"') + rows(98, 68, 220, 5, 13, "#c9ced8") + text(96, 154, "19. Pay within 60 days.", 20, 'font-weight="700"') + rows(98, 174, 220, 2, 13, "#c9ced8")
          + f'<path class="zap" d="M326 40L352 74L336 82L364 112L342 118L358 150" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>',
          ".zap{animation:zap 1.8s infinite}@keyframes zap{0%,40%{opacity:1}50%{opacity:.15}60%,75%{opacity:1}85%{opacity:.15}100%{opacity:1}}")


def moving():
    town = "".join(box(x, 176 - h, w, h + 10, c, 2) for x, h, w, c in [(0, 70, 54, WHITE), (66, 104, 44, "#d9f0e3"), (124, 48, 70, WHITE), (208, 88, 50, "#d9f0e3"), (272, 60, 60, WHITE), (346, 116, 46, "#d9f0e3")])
    panel("drift", "We trained it last year.", "Is it still last year?",
          f'<g class="town">{town}<g transform="translate(420,0)">{town}</g></g>' + line("M0 178H420") + robot(206, 180, "", 1.05) + group(box(-46, -20, 92, 38, YELLOW, 4) + text(0, 6, "last year", 18), 206, 152),
          ".town{animation:town 9s linear infinite}@keyframes town{to{transform:translateX(-420px)}}")
    tomato = lambda x, i: group(f'<circle class="fr f{i}" r="25" fill="{RED}" stroke="{INK}" stroke-width="4"/>' + line("M0-24V-34M0-26L-11-20M0-26L11-20"), x, 124)  # noqa: E731
    panel("restock", "Order extra, just in case.", "And when it rots?",
          box(24, 152, 372, 14, WHITE, 3) + line("M52 166V190M368 166V190") + "".join(tomato(66 + 56 * i, i) for i in range(5)) + f'<circle cx="352" cy="124" r="25" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 8"/>'
          + "".join(f'<g class="fly y{i}">{dot(x, y, 4)}{line(f"M{x} {y}l-7-7M{x} {y}l7-7", 'style="stroke-width:2"')}</g>' for i, (x, y) in enumerate([(108, 62), (206, 48), (286, 66)])),
          "".join(f".f{i}{{animation:rot 8s {.35 * i:.2f}s infinite}}" for i in range(5)) + f"@keyframes rot{{0%,25%{{fill:{RED}}}60%,90%{{fill:#7a6a3a}}100%{{fill:{RED}}}}}.fly{{animation:fly 8s infinite}}@keyframes fly{{0%,45%{{opacity:0;transform:translate(0,0)}}55%{{opacity:1;transform:translate(12px,14px)}}65%{{transform:translate(-10px,4px)}}75%{{transform:translate(10px,18px)}}90%{{opacity:1;transform:translate(-6px,8px)}}100%{{opacity:0}}}}")
    flakes = "".join(dot(20 + (i * 67) % 390, -10, 4, WHITE, f'class="fl" style="animation-delay:-{(i * 1.37) % 6:.2f}s"') for i in range(16))
    panel("snow", "The snow always comes back.", "How much, next month?",
          f'<path d="M-10 190L128 34L206 122L280 58L430 190Z" fill="#6b7f8f" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><g class="cap"><path d="M128 34L170 81L152 78L140 92L122 76L106 90L88 79Z" fill="{WHITE}"/></g><g class="cap k2"><path d="M280 58L322 95L304 92L290 104L274 92L252 88L250 84Z" fill="{WHITE}"/></g>'
          + line("M128 34L88 79M128 34L170 81M280 58L250 84M280 58L322 95") + f'<path d="M206 122Q196 150 222 164T214 192" fill="none" stroke="#3a86c8" stroke-width="10"/>' + flakes,
          ".cap{animation:cap 7s ease-in-out infinite;transform-origin:128px 34px}.k2{transform-origin:280px 58px}@keyframes cap{0%,100%{transform:scale(1)}50%{transform:scale(.45)}}.fl{animation:fl 6s linear infinite}@keyframes fl{to{transform:translate(-26px,210px)}}")
    cart = line("M0 0H14L28 44H72L84 10H18") + f'<path d="M24 14H78L69 38H31Z" fill="{RED}"/>' + dot(36, 58, 7) + dot(64, 58, 7)
    panel("campaign", "They got the coupon, and bought.", "Wouldn&#8217;t they have anyway?",
          f'<path d="M296 78H404V190H296Z" fill="{WHITE}" stroke="{INK}" stroke-width="4"/><path d="M284 78L298 42H402L416 78Z" fill="{YELLOW}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>' + text(350, 68, "SHOP", 20) + box(324, 112, 44, 78, INK, 2) + line("M0 184H420")
          + group(cart, 30, 118, "cart") + group(box(0, 0, 58, 36, WHITE, 3) + line("M2 3L29 21L56 3"), 0, 44, "mail"),
          ".cart{animation:cart 6s ease-in infinite}@keyframes cart{0%,8%{transform:translateX(0)}60%,92%{transform:translateX(210px)}100%{transform:translateX(0)}}.mail{animation:mail 6s linear infinite}@keyframes mail{0%,22%{transform:translate(-80px,20px)}40%{transform:translate(60px,-14px)}55%{transform:translate(130px,14px)}75%,92%{transform:translate(214px,6px)}100%{transform:translate(-80px,20px)}}")


def brain():
    head = f'<path d="M150 188V160C176 146 186 112 172 78C158 40 104 26 72 50C46 70 44 96 50 108L36 130L50 136V152Q52 164 78 160V188Z" fill="{WHITE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    folds = line("M72 88Q66 66 88 62Q98 46 118 56Q142 54 146 76Q162 92 146 106Q134 122 112 112Q88 122 78 106Q66 100 72 88Z", f'style="fill:{PINK}"') + line("M94 72Q104 84 94 98M118 64Q112 82 126 90M136 82Q124 98 132 106", 'style="stroke-width:3"')
    wave = "M0 0" + "l14 0l6-16l8 34l8-28l6 10l12 0l5-9l7 9" * 8
    panel("brain", "The brain scan looks fine.", "What do the brain waves say?",
          head + folds + box(214, 34, 182, 120, INK, 8) + '<clipPath id="w"><rect x="220" y="40" width="170" height="108"/></clipPath><g clip-path="url(#w)">'
          + "".join(f'<g transform="translate(220,{y})"><path class="wv" d="{wave}" fill="none" stroke="{c}" stroke-width="3" style="animation-duration:{d}s"/></g>' for y, c, d in [(62, "#3ddc97", 2.4), (96, YELLOW, 1.7), (128, "#ff8b80", 3.1)]) + "</g>" + line("M172 92H214", 'style="stroke-dasharray:2 9"'),
          ".wv{animation:wv 2.4s linear infinite}@keyframes wv{to{transform:translateX(-132px)}}")


def say_so():
    panel("rbi", "The chatbot sounds very sure.", "Can it show me the paragraph?",
          robot(84, 184) + bubble(136, 16, 122, 46, (112, 72)) + text(197, 46, "Trust me!", 20) + box(228, 74, 164, 150, WHITE, 4) + f'<rect class="mark" x="240" y="118" width="140" height="30" fill="{YELLOW}"/>' + rows(244, 92, 130, 9, 12),
          ".mark{animation:mark 5s infinite;transform-origin:240px 0}@keyframes mark{0%,25%{transform:scaleX(0)}45%,92%{transform:scaleX(1)}100%{transform:scaleX(0)}}")
    pan = lambda x: line(f"M{x} 62L{x - 34} 122M{x} 62L{x + 34} 122") + f'<path d="M{x - 42} 122H{x + 42}Q{x + 32} 146 {x} 146Q{x - 32} 146 {x - 42} 122Z" fill="{WHITE}" stroke="{INK}" stroke-width="4"/>'  # noqa: E731
    panel("lexgate", "The model picked the law.", "What if it isn&#8217;t sure?",
          line("M210 44V174M160 180H260", 'style="stroke-width:8"') + f'<g class="beam">{line("M100 62H320", 'style="stroke-width:7"')}<g class="hang hl">{pan(100)}</g><g class="hang hr">{pan(320)}</g></g>' + dot(210, 42, 11, RED, f'stroke="{INK}" stroke-width="4"'),
          ".beam{animation:beam 4s ease-in-out infinite;transform-origin:210px 62px}@keyframes beam{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(9deg)}}.hang{animation:hang 4s ease-in-out infinite}.hl{transform-origin:100px 62px}.hr{transform-origin:320px 62px}@keyframes hang{0%,100%{transform:rotate(9deg)}50%{transform:rotate(-9deg)}}")
    paper = lambda i: group(box(0, 0, 76, 100, WHITE, 4) + rows(14, 20, 48, 6, 12, "#8b97a8") + (f'<g class="ok o{i}">{ring(66, 90, 17, "#3ddc97")}{line("M58 90L64 97L75 83")}</g>' if i != 2 else f'<g class="ok o{i}">{ring(66, 90, 17, RED)}{line("M60 84L72 96M72 84L60 96")}</g>'), 28 + 96 * i, 34)  # noqa: E731
    panel("research", "The AI read the papers.", "Who chose which ones?",
          "".join(paper(i) for i in range(4)) + f'<g class="hand"><path d="M0 0V34L9 26L16 41L23 38L16 23H28Z" fill="{WHITE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g>',
          "".join(f".o{i}{{animation:o{i} 8s infinite}}@keyframes o{i}{{0%,{12 + 20 * i}%{{opacity:0}}{14 + 20 * i}%,95%{{opacity:1}}100%{{opacity:0}}}}" for i in range(4))
          + ".hand{transform:translate(388px,130px);animation:hand 8s ease-in-out infinite}@keyframes hand{0%{transform:translate(20px,150px)}" + "".join(f"{9 + 20 * i}%,{14 + 20 * i}%{{transform:translate({98 + 96 * i}px,130px)}}" for i in range(4)) + "95%{transform:translate(388px,130px)}100%{transform:translate(20px,150px)}}")
    bug = f'<ellipse rx="19" ry="14" fill="{RED}" stroke="{INK}" stroke-width="4"/>' + line("M0-14V14M-9 13L-13 21M9 13L13 21M0 14V22") + dot(20, 0, 8) + dot(-8, -4, 3) + dot(8, 4, 3)
    panel("tests", "All the tests pass.", "Do they test anything?",
          box(110, 12, 200, 150, WHITE, 6) + "".join(box(130, 28 + 32 * i, 22, 22, "#3ddc97", 4) + line(f"M135 {39 + 32 * i}L140 {45 + 32 * i}L148 {33 + 32 * i}", 'style="stroke-width:3"') + rows(168, 39 + 32 * i, 118, 1) for i in range(4)) + line("M0 184H420") + f'<g transform="translate(0,166)"><g class="bug">{bug}</g></g>',
          ".bug{transform:translateX(360px);animation:bug 7s linear infinite}@keyframes bug{from{transform:translateX(-40px)}to{transform:translateX(460px)}}")


for draw in (header, ending, looks_right, in_there, moving, brain, say_so):
    draw()
