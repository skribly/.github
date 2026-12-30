"""
Draws the pictures of the Skribly profile into profile/art/, each in a light and a dark version: the header, the way of a
task, the map of the ecosystem and the footer, in the light orange and yellow of skribly.pl.

The versions and numbers below repeat skribly.pl; change them here when a release changes them, then run:
  pip install fonttools brotli pillow
  python scripts/build-art.py <the fonts folder of Skribly UI>
"""
import re
import sys
from pathlib import Path

from art import PICTURES, ROOT, face, frame, photo, sizes, text, width

FONTS = Path(sys.argv[1])
MARKS = ROOT / "profile" / "marks"
face("b", FONTS / "bricolage-grotesque-latin-wght-normal.woff2", FONTS / "bricolage-grotesque-latin-ext-wght-normal.woff2")
face("i", FONTS / "inter-latin-wght-normal.woff2", FONTS / "inter-latin-ext-wght-normal.woff2")

LIGHT = dict(name="light", g1="#FFF6D9", g2="#FFE2A6", g3="#FBC26B", card="#FFFBF0", line="#E3B25F", ink="#2A1602",
             soft="#5B3A17", accent="#994A00", tile="#F09A2A", run="#C25B00")
DARK = dict(name="dark", g1="#1F1204", g2="#352006", g3="#5C3806", card="#2B1905", line="#80551A", ink="#FFF4DC",
            soft="#EACD9C", accent="#FFC766", tile="#FFC24D", run="#FFC766")
CSS = (".run{opacity:0;stroke-dasharray:12 188;animation:run 24s linear infinite}.step{stroke-dasharray:3 9;animation:step 5s linear infinite}"
       "@keyframes run{0%{stroke-dashoffset:12;opacity:0}1%{opacity:1}8%{opacity:1}9%,100%{stroke-dashoffset:-100;opacity:0}}@keyframes step{from{stroke-dashoffset:12}to{stroke-dashoffset:0}}")
SEEN = [0]


def mark(product, theme, x, y, size):
    """A product mark; the ids of its cut-outs stay unique in the picture."""
    source = (MARKS / f"{product}-mark-{theme['name']}.svg").read_text()
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", source.strip())
    SEEN[0] += 1
    inner = re.sub(r"sk-cut-[\w-]+", lambda m: f"{m[0]}-{SEEN[0]}", inner)
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size * 61.5 / 58:.1f}" viewBox="3 3 58 61.5">{inner}</svg>'


def card(theme, x, y, w, h, r=14):
    return f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{r}" fill="{theme["card"]}" stroke="{theme["line"]}" stroke-width="1.5"/>'


def blocks(theme, pieces, strength=0.16):
    """Blocks of the mark, large and quiet, on its own grid."""
    cells = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>' for x, y, w, h, r in pieces)
    return f'<g fill="{theme["tile"]}" opacity="{strength}">{cells}</g>'


def pulse(theme, path, start, every, line=3.4):
    """A short light that travels along a line now and then; it is not there when motion is off."""
    return (f'<path class="run" d="{path}" pathLength="100" style="animation-duration:{every}s;animation-delay:{start:g}s" fill="none" '
            f'stroke="{theme["run"]}" stroke-width="{line}" stroke-linecap="round"/>')


def draw(name, theme, w, h, label, body, defs="", css=CSS):
    ground = (f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{theme["g1"]}"/>'
              f'<stop offset=".55" stop-color="{theme["g2"]}"/><stop offset="1" stop-color="{theme["g3"]}"/></linearGradient>')
    frame(f"{name}-{theme['name']}", w, h, label, f'<rect width="{w}" height="{h}" fill="url(#g)"/>' + "".join(body), ground + defs, css)


def content(theme, product, words, left):
    """The logo and the name inside a card."""
    logo = (mark(product, theme, left + 11, -15, 28) if (MARKS / f"{product}-mark-light.svg").exists()
            else photo(MARKS / f"{product}.png", round(left + 11, 1), -14, 28, 28, scale=2.5, extra='clip-path="inset(0 round 6px)"'))
    return logo + text(left + 48, 7, words, 19, theme["ink"], "i", 600)


def header(theme):
    """Six cards and their lines turn slowly round the mark; a card stays upright and shows its next product every five
    seconds. The circle is flattened into an ellipse, so every card is turned back and stretched back by as much."""
    cx, cy, stay, turn, wide, high = 878, 215, 5, 72, 208, 163
    places = [(210, "agent", "Skribly Agent", "core", "Skribly Core", "venue", "Venue"),
              (270, "skills", "agent-skills", "ui", "Skribly UI", "recruitscout", "RecruitScout"),
              (330, "tracker", "Tracker", "newsletter", "Newsletter", "archive", "Archive"),
              (30, "hub", "Hub", "api", "Skribly API", "som", "SOM"),
              (90, "id", "Skribly ID", "docs", "Docs", "lex", "Lex"),
              (150, "feedback", "Feedback", "agent", "Skribly Agent", "skills", "agent-skills")]
    turns = [0, 3, 1, 4, 2, 5]
    cycle = 3 * stay
    still = ' opacity="0"'
    lines, cards = [], []
    for i, (angle, *products) in enumerate(places):
        shown = list(zip(products[::2], products[1::2]))
        path = f"M0 0Q{wide / 2:g} 34 {wide} 0"
        lines.append(f'<g transform="rotate({angle})"><path d="{path}" fill="none" stroke="{theme["line"]}" stroke-width="1.8"/>{pulse(theme, path, turns[i] * 3 + 1, 24)}</g>')
        size = max(width(words, 19, "i", 600) for _, words in shown) + 64
        change = 0.4 + turns[i] * stay / 6
        faces = "".join(f'<g class="face"{"" if k == 0 else still} style="animation-delay:{(k - 1) * stay + change - cycle:.2f}s">{content(theme, *one, -size / 2)}</g>'
                        for k, one in enumerate(shown))
        cards.append(f'<g transform="rotate({angle}) translate({wide} 0) rotate({-angle})"><g class="back"><g transform="scale(1 {wide / high:.5f})">{card(theme, -size / 2, -24, size, 48, 11)}{faces}</g></g></g>')
    ring = lambda inside: f'<g transform="translate({cx} {cy}) scale(1 {high / wide:.5f})"><g class="turn">{"".join(inside)}</g></g>'
    out = [blocks(theme, [(1040, -60, 220, 220, 26), (-70, 330, 200, 160, 24), (470, 372, 190, 120, 22), (520, -70, 110, 120, 18)]),
           ring(lines), card(theme, cx - 70, cy - 70, 140, 140, 28), mark("skribly", theme, cx - 50, cy - 52, 100), ring(cards)]
    out += [text(54, 180, "Skribly", 116, theme["ink"], "b", 800, track=-0.025), text(60, 236, "An open ecosystem", 36, theme["accent"], "b", 700),
            text(60, 276, "around AI agents", 36, theme["accent"], "b", 700),
            text(60, 326, "Private and non-commercial,", 22, theme["soft"], "i", 500), text(60, 356, "built by five developers.", 22, theme["soft"], "i", 500)]
    css = CSS + (f".turn{{animation:turn {turn}s linear infinite}}.back{{animation:turn {turn}s linear infinite reverse}}@keyframes turn{{to{{transform:rotate(360deg)}}}}"
                 f".face{{animation:face {cycle}s linear infinite}}@keyframes face{{0%{{opacity:0}}2.4%,33.3%{{opacity:1}}35.2%,100%{{opacity:0}}}}")
    draw("header", theme, 1200, 430, "Skribly, an open ecosystem around AI agents. Round the Skribly mark: Skribly Agent, agent-skills, Tracker, Hub, Skribly ID, Feedback, Newsletter and Docs, taking turns with Core, UI, API, RecruitScout, Lex, Venue, SOM and Archive.", out, css=css)


def flow(theme):
    steps = [("tracker", "A task", "with its description", "and acceptance criteria"), ("agent", "An agent session", "on its own branch", "and worktree"),
             ("skills", "Work with skills", "tests, review", "and checks on the way"), ("skribly", "A reviewed commit", "nothing leaves", "without your yes")]
    out = [blocks(theme, [(-30, -40, 150, 150, 20), (1090, 210, 160, 160, 20), (980, -30, 90, 70, 12), (300, 290, 260, 60, 12)]),
           text(48, 64, "From a task to an approved commit", 34, theme["ink"], "b", 800, track=-0.012)]
    for i, (product, title, one, two) in enumerate(steps):
        x = 48 + i * 282
        out += [card(theme, x, 98, 258, 184), mark(product, theme, x + 18, 116, 46), text(x + 238, 148, str(i + 1), 32, theme["line"], "b", 800, "end"),
                text(x + 20, 200, title, 23, theme["ink"], "b", 700), text(x + 20, 230, one, 18.5, theme["soft"], "i", 500), text(x + 20, 256, two, 18.5, theme["soft"], "i", 500)]
        if i < 3:
            out.append(f'<path class="step" d="M{x + 259} 190H{x + 281}" stroke="{theme["run"]}" stroke-width="4" stroke-linecap="round" fill="none"/>')
    draw("flow", theme, 1200, 328, "How work goes in Skribly: a task from the Tracker, an agent session on its own branch, work with skills, and a reviewed commit approved by a person.", out)


def ecosystem(theme):
    apps = [("tracker", "Skribly Tracker", "0.7.0, live in the browser", ["Issues, boards, a Gantt chart", "REST API with 116 operations", "MCP tools for agents"]),
            ("agent", "Skribly Agent", "1.3.0, open source", ["Coding agents side by side", "A worktree for every session", "No account, no telemetry"]),
            ("skills", "agent-skills", "0.6.0, open source", ["60 skills for 15 coding agents", "One command installs them", "Zero runtime dependencies"])]
    platform = [("id", "Skribly ID", "one sign-in for the apps"), ("hub", "Skribly Hub", "organisations and roles"), ("api", "Skribly API", "one address for the APIs"), ("feedback", "Skribly Feedback", "a public plan with votes")]
    base = [("core", "Skribly Core", "shared contracts"), ("ui", "Skribly UI", "275 React components"), ("docs", "Skribly Docs", "guides in two languages"), ("newsletter", "Newsletter", "AI news with sources")]
    people = [("dawid", "Dawid Olko"), ("piotr", "Piotr Smoła"), ("michal", "Michał Pilecki"), ("konrad", "Konrad Pluta"), ("mateusz", "Mateusz Olko")]
    out = [blocks(theme, [(-50, 60, 180, 180, 22), (1080, -60, 200, 200, 24), (1050, 640, 240, 60, 14), (-60, 700, 170, 130, 18), (1090, 860, 160, 190, 20)]),
           text(48, 72, "The Skribly ecosystem", 40, theme["ink"], "b", 800, track=-0.015), text(48, 106, "Three tools, one platform under them and the five people who build it", 21, theme["soft"], "i", 500)]
    ends = [48 + 129 + i * 282 for i in range(4)]
    for i in range(3):
        a = 48 + 176 + i * 376
        for j, b in enumerate(ends):
            path = f"M{a} 374C{a} 420 {b} 410 {b} 452"
            out.append(f'<path d="{path}" fill="none" stroke="{theme["line"]}" stroke-width="1.4" opacity=".75"/>')
            if (i + j) % 3 == 0:
                out.append(pulse(theme, path, 1 + (i * 4 + j) // 3 * 5, 20, 3))
    out += [f'<path class="step" d="M{b} 562V628" stroke="{theme["run"]}" stroke-width="3" stroke-linecap="round" fill="none"/>' for b in ends]
    for i, (product, title, state, facts) in enumerate(apps):
        x = 48 + i * 376
        out += [card(theme, x, 134, 352, 240, 16), mark(product, theme, x + 20, 154, 54), text(x + 90, 181, title, 27, theme["ink"], "b", 800), text(x + 90, 207, state, 17, theme["accent"], "i", 600)]
        for n, fact in enumerate(facts):
            y = 260 + n * 38
            out += [f'<rect x="{x + 24}" y="{y - 12}" width="10" height="10" rx="2.5" fill="{theme["run"]}"/>', text(x + 46, y, fact, 19, theme["soft"], "i", 500)]
    for row, items in ((452, platform), (628, base)):
        for i, (product, title, line) in enumerate(items):
            x = 48 + i * 282
            out += [card(theme, x, row, 258, 110), mark(product, theme, x + 16, row + 16, 38), text(x + 64, row + 43, title, 20, theme["ink"], "b", 700), text(x + 18, row + 87, line, 17.5, theme["soft"], "i", 500)]
    clips = ""
    for i, (file, person) in enumerate(people):
        x = 48 + 110 + i * 221
        clips += f'<clipPath id="p{i}"><circle cx="{x}" cy="850" r="52"/></clipPath>'
        out += [photo(next(PICTURES.glob(f"{file}.*")).name, x - 52, 798, 104, 104, scale=2, extra=f'clip-path="url(#p{i})"'),
                f'<circle cx="{x}" cy="850" r="53" fill="none" stroke="{theme["run"]}" stroke-width="4"/>', text(x, 944, person, 22, theme["ink"], "b", 700, "middle")]
    draw("ecosystem", theme, 1200, 990, "The Skribly ecosystem: Skribly Tracker 0.7.0, Skribly Agent 1.3.0 and agent-skills 0.6.0; under them Skribly ID, Hub, API and Feedback, then Core, UI, Docs and the Newsletter; built by Dawid Olko, Piotr Smoła, Michał Pilecki, Konrad Pluta and Mateusz Olko.", out, clips)


def footer(theme):
    out = [blocks(theme, [(1050, -30, 110, 110, 18), (1080, 96, 160, 60, 12), (860, 70, 90, 90, 14)]), mark("skribly", theme, 44, 30, 58),
           text(124, 57, "The agents write, and you decide what stays.", 27, theme["ink"], "b", 800), text(124, 88, "skribly.pl", 20, theme["accent"], "i", 600)]
    draw("footer", theme, 1200, 120, "The agents write, and you decide what stays. skribly.pl", out)


for colours in (LIGHT, DARK):
    header(colours)
    flow(colours)
    ecosystem(colours)
    footer(colours)
sizes()
