#!/usr/bin/env python3
"""Build the README diagrams in docs/images/ (light and dark variants).

    uv run scripts/build-readme-diagrams.py

Hand-authored SVG, stdlib only. Each diagram is written twice from one layout,
once per palette, and the README switches between them with <picture> and
prefers-color-scheme. Backgrounds are transparent; only the cards are filled.
Edit the text or layout here and re-run instead of editing the SVGs by hand.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "docs" / "images"

SANS = "Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# Palette follows the AI Engineer Sydney 2026 deck: blue lead accent, warm neutrals.
PALETTES = {
    "light": {
        "ink": "#18120c", "body": "#443e38", "muted": "#6f5236",
        "line": "#d9d2c7", "card": "#f6f2ee", "card2": "#faf8f4",
        "blue": "#2a48bf", "badge": "#2a48bf", "badge_text": "#ffffff",
        "halo": "#2a48bf", "hl": "#2a48bf", "hl_op": "0.10",
        "bad": "#a65a3f", "safe": "#2f7a57", "chip_bg": "#2a48bf", "chip_op": "0.06",
        "review": "#18120c",
    },
    "dark": {
        "ink": "#f2efea", "body": "#cfc8bf", "muted": "#b89c80",
        "line": "#3b352f", "card": "#1b1815", "card2": "#211d19",
        "blue": "#7d95ff", "badge": "#3756d6", "badge_text": "#ffffff",
        "halo": "#7d95ff", "hl": "#7d95ff", "hl_op": "0.14",
        "bad": "#e08a6a", "safe": "#5fbf8f", "chip_bg": "#7d95ff", "chip_op": "0.10",
        "review": "#f2efea",
    },
}


def text(x, y, s, *, size=14, weight=400, fill, family=SANS, anchor="start", ls=None):
    extra = f' letter-spacing="{ls}"' if ls is not None else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def arrow_right(x1, x2, y, c, w=2.5):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2 - 7}" y2="{y}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y} {x2 - 9},{y - 5.5} {x2 - 9},{y + 5.5}" fill="{c}"/>')


def arrow_down(x, y1, y2, c, w=2.5):
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2 - 7}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x},{y2} {x - 5.5},{y2 - 9} {x + 5.5},{y2 - 9}" fill="{c}"/>')


def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="t d">\n<title id="t">{escape(title)}</title>\n'
            f'<desc id="d">{escape(desc)}</desc>\n' + "\n".join(body) + "\n</svg>\n")


# --------------------------------------------------------------------------- pipeline

STEPS = [
    ("Incident", ["NVD, MITRE ATLAS,", "OWASP, arXiv,", "advisories"]),
    ("Threat pattern", ["one grammar: source,", "prerequisite, action,", "impact, asset"]),
    ("Controls", ["AI security controls", "that stop it,", "linked by id"]),
    ("ast-grep rule", ["generated with one", "bad and one safe", "example"]),
    ("Human review", ["a person reviews", "each daily batch", "before it merges"]),
    ("Ships here", ["plain YAML rules", "you can read,", "diff and run"]),
]

# One finding pattern, drawn identically for every run: that is the point.
FINDINGS = ["bad", "bad", "bad", "ok", "ok"]


def lane(x1, x2, y, label, color, p):
    mid = (x1 + x2) / 2
    return (f'<path d="M{x1} {y + 7} V{y} H{x2} V{y + 7}" fill="none" stroke="{color}" '
            f'stroke-width="1.6" stroke-opacity="0.6" stroke-linejoin="round"/>'
            + text(mid, y - 7, label, size=11.5, weight=700, fill=color, anchor="middle", ls=1.4))


def box(x, y, w, h, label, p, *, mono=False, strong=False, sub=None):
    fill, tc = (p["badge"], p["badge_text"]) if strong else (p["card2"], p["ink"])
    stroke = p["badge"] if strong else p["line"]
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>']
    ty = y + h / 2 + (5 if sub is None else -3)
    out.append(text(x + w / 2, ty, label, size=14.5, weight=700, fill=tc, anchor="middle",
                    family=MONO if mono else SANS))
    if sub:
        out.append(text(x + w / 2, ty + 18, sub, size=12, fill=p["badge_text"] if strong else p["muted"],
                        anchor="middle", family=MONO))
    return "".join(out)


def pipeline(p):
    W, H = 960, 470
    step = 160
    xs = [80 + i * step for i in range(len(STEPS))]
    cy, r = 74, 19
    b = []

    # Who does each part.
    b.append(lane(xs[0] - 50, xs[3] + 50, 22, "AUTOMATED PIPELINE  ·  RUNS DAILY", p["blue"], p))
    b.append(lane(xs[4] - 58, xs[4] + 58, 22, "A PERSON", p["review"], p))
    b.append(lane(xs[5] - 58, xs[5] + 58, 22, "THIS REPO", p["muted"], p))

    for a, c in zip(xs, xs[1:]):
        b.append(arrow_right(a + r + 6, c - r - 5, cy, p["blue"]))
    for i, (x, (title, lines)) in enumerate(zip(xs, STEPS), start=1):
        person = title == "Human review"
        if i == len(STEPS):
            b.append(f'<circle cx="{x}" cy="{cy}" r="{r + 6}" fill="none" stroke="{p["halo"]}" '
                     f'stroke-width="2" stroke-opacity="0.45"/>')
        b.append(f'<circle cx="{x}" cy="{cy}" r="{r}" fill="{p["review"] if person else p["badge"]}"/>')
        b.append(text(x, cy + 6, str(i), size=17, weight=800,
                      fill=p["card"] if person else p["badge_text"], anchor="middle"))
        b.append(text(x, 132, title, size=16.5, weight=750, fill=p["ink"], anchor="middle", ls=-0.2))
        for j, line in enumerate(lines):
            b.append(text(x, 156 + j * 19, line, size=13.5, weight=450, fill=p["body"], anchor="middle"))

    # Scan time: no model, same answer every run.
    ky, kh = 236, 222
    b.append(arrow_down(xs[5], 218, ky - 2, p["blue"]))
    b.append(f'<rect x="1" y="{ky}" width="958" height="{kh}" rx="16" fill="{p["card"]}" '
             f'stroke="{p["line"]}" stroke-width="1.5"/>')
    b.append(text(26, ky + 36, "At scan time it is deterministic", size=17, weight=750, fill=p["ink"], ls=-0.2))
    b.append(text(934, ky + 36, "no model in the loop", size=13, weight=600, fill=p["blue"],
                  anchor="end", family=MONO))

    row = ky + 64
    b.append(box(26, row, 170, 52, "your agent code", p, sub="Python · TypeScript"))
    b.append(text(212, row + 32, "+", size=22, weight=600, fill=p["muted"], anchor="middle"))
    b.append(box(228, row, 150, 52, "rule pack", p, sub="rules/*.yml"))
    b.append(arrow_right(386, 432, row + 26, p["blue"]))
    b.append(box(440, row, 150, 52, "ast-grep", p, mono=True, strong=True, sub="syntax tree match"))
    b.append(arrow_right(598, 640, row + 26, p["blue"]))

    # Three runs, identical findings.
    rx0 = 652
    for k in range(3):
        y = row - 6 + k * 26
        b.append(text(rx0, y + 15, f"run {k + 1}", size=12.5, weight=600, fill=p["muted"], family=MONO))
        for m, kind in enumerate(FINDINGS):
            cx = rx0 + 66 + m * 20
            if kind == "bad":
                b.append(f'<circle cx="{cx}" cy="{y + 10}" r="6.5" fill="{p["bad"]}"/>')
            else:
                b.append(f'<circle cx="{cx}" cy="{y + 10}" r="5.5" fill="none" stroke="{p["safe"]}" stroke-width="2"/>')
    bx = rx0 + 166
    b.append(f'<path d="M{bx} {row - 2} q6 0 6 8 v24 q0 6 6 6 q-6 0 -6 6 v24 q0 8 -6 8" fill="none" '
             f'stroke="{p["muted"]}" stroke-width="1.5"/>')
    b.append(text(bx + 18, row + 25, "same", size=13.5, weight=700, fill=p["ink"]))
    b.append(text(bx + 18, row + 43, "findings", size=13.5, weight=700, fill=p["ink"]))

    b.append(f'<line x1="26" y1="{ky + 160}" x2="934" y2="{ky + 160}" stroke="{p["line"]}" stroke-width="1.2"/>')
    b.append(text(26, ky + 188, "Same code and same rules give the same findings on every run.",
                  size=13.5, weight=500, fill=p["body"]))
    b.append(text(26, ky + 207, "Generated rules ship with a bad and a safe example, and CI checks both on every pull request.",
                  size=13.5, weight=500, fill=p["body"]))
    b.append(f'<circle cx="760" cy="{ky + 184}" r="6.5" fill="{p["bad"]}"/>')
    b.append(text(774, ky + 189, "finding", size=12.5, fill=p["muted"]))
    b.append(f'<circle cx="760" cy="{ky + 204}" r="5.5" fill="none" stroke="{p["safe"]}" stroke-width="2"/>')
    b.append(text(774, ky + 209, "no finding", size=12.5, fill=p["muted"]))

    return svg(W, H,
               "How the rules are made, and why the scan is deterministic",
               "An automated pipeline runs daily: an incident from NVD, MITRE ATLAS, OWASP, arXiv or an "
               "advisory becomes a threat pattern in one grammar, is linked to the AI security controls that "
               "stop it, and becomes an ast-grep rule generated with a bad and a safe example. A person reviews "
               "each daily batch before it merges, and the rules ship in this repo as plain YAML. At scan time "
               "there is no model in the loop: your code plus the rule pack go through ast-grep, and every run "
               "gives the same findings. Generated rules ship with a bad and a safe example, and CI checks both on every pull request.",
               b)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, build in (("rule-pipeline", pipeline),):
        for mode, pal in PALETTES.items():
            path = OUT / f"{name}-{mode}.svg"
            path.write_text(build(pal))
            print(f"wrote {path.relative_to(OUT.parent.parent)}")


if __name__ == "__main__":
    main()
