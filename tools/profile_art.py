"""Artwork for the GitHub profile README: a woodblock-print style in the Rose Pine palette of
ethanjoule.com (Moon for dark, Dawn for light).

Writes light and dark SVGs to ../assets/rosepine/. All text is converted to outlines (Noto Serif Display
and Noto Sans, both SIL Open Font License) so it renders identically everywhere; the SVGs carry
no fonts, scripts or external references, as GitHub requires.

Usage: python3 tools/profile_art.py
"""

from __future__ import annotations

import math
import random
from functools import lru_cache
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ASSETS = Path(__file__).resolve().parent.parent / "assets" / "rosepine"
FONTS = {
    "display": "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Regular.ttf",
    "display-italic": "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Italic.ttf",
    "display-bold": "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
    "sans-bold": "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
}

# Rose Pine (rose-pine.github.io), matching ethanjoule.com: Moon for dark, Dawn for light.
PALETTE = {
    "dark": dict(paper="#232136", paper2="#2a273f", ink="#e0def4", soft="#c4a7e7", muted="#908caa", rule="#393552",
                 deep="#1f1d2e", wave1="#2a3f5a", wave2="#3e8fb0", wave3="#9ccfd8", foam="#e0def4", aqua="#9ccfd8",
                 red="#eb6f92", gold="#f6c177", sakura="#ea9a97", violet="#c4a7e7", green="#3e8fb0",
                 mountain="#393552", sky="#1f1d2e", sealtext="#faf4ed", grain="0.05"),
    "light": dict(paper="#faf4ed", paper2="#f2e9e1", ink="#575279", soft="#907aa9", muted="#797593", rule="#dfdad9",
                  deep="#f2e9e1", wave1="#b4d0d4", wave2="#56949f", wave3="#286983", foam="#fffaf3", aqua="#56949f",
                  red="#b4637a", gold="#ea9d34", sakura="#d7827e", violet="#907aa9", green="#286983",
                  mountain="#ddd2e3", sky="#f2e9e1", sealtext="#fffaf3", grain="0.08"),
}


# ------------------------------------------------------------------ text as outlines

@lru_cache(maxsize=None)
def _font(name: str):
    f = TTFont(FONTS[name])
    return f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm, f["hmtx"]


def text_width(txt: str, font: str, size: float, tracking: float = 0.0) -> float:
    _, _, cmap, upm, hmtx = _font(font)
    return sum(hmtx[cmap[ord(c)]][0] for c in txt) * size / upm + tracking * max(len(txt) - 1, 0)


def text(txt: str, font: str, size: float, x: float, y: float, fill: str, anchor: str = "start",
         tracking: float = 0.0, extra: str = "") -> str:
    """``txt`` as a single <path> of glyph outlines; ``y`` is the baseline."""
    _, gs, cmap, upm, hmtx = _font(font)
    w = text_width(txt, font, size, tracking)
    cx = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
    k = size / upm
    pen = SVGPathPen(gs)
    for ch in txt:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        cx += hmtx[g][0] * k + tracking
    return f'<path d="{pen.getCommands()}" fill="{fill}"{extra}/>'


# ------------------------------------------------------------------ shared pieces

def defs(p: dict, uid: str) -> str:
    """Paper grain and a rough-edged stamp filter."""
    return (f'<defs>'
            f'<filter id="grain-{uid}" x="0" y="0" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7" stitchTiles="stitch"/>'
            f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 {p["grain"]} 0"/></filter>'
            f'<filter id="stamp-{uid}" x="-10%" y="-10%" width="120%" height="120%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="2.2" xChannelSelector="R" yChannelSelector="G"/></filter>'
            f'</defs>')


def paper(p: dict, uid: str, w: float, h: float, r: float = 14) -> str:
    return (f'<rect width="{w}" height="{h}" rx="{r}" fill="{p["paper"]}"/>'
            f'<rect width="{w}" height="{h}" rx="{r}" filter="url(#grain-{uid})"/>')


def seal(p: dict, uid: str, x: float, y: float, s: float, label: str, rot: float = -4.0,
         font: str = "sans-bold") -> str:
    """A red hanko-style seal: a square stamp with ``label`` knocked out of it."""
    size = s * (0.44 if len(label) <= 2 else 0.32)
    lab = text(label, font, size, s / 2, s / 2 + size * 0.36, p["sealtext"], anchor="middle", tracking=size * 0.08)
    return (f'<g transform="translate({x},{y}) rotate({rot} {s / 2} {s / 2})" filter="url(#stamp-{uid})" opacity="0.94">'
            f'<rect width="{s}" height="{s}" rx="{s * 0.08:.1f}" fill="{p["red"]}"/>'
            f'<rect x="{s * 0.08:.1f}" y="{s * 0.08:.1f}" width="{s * 0.84:.1f}" height="{s * 0.84:.1f}" rx="{s * 0.05:.1f}" '
            f'fill="none" stroke="{p["sealtext"]}" stroke-width="{max(1.0, s * 0.03):.1f}"/>{lab}</g>')


def svg(w: float, h: float, label: str, body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}">{body}</svg>')


# ------------------------------------------------------------------ the scene: sun, Table Mountain, waves

def wave_profile(x: float, phase: float, amp: float, length: float) -> float:
    """A woodblock-style swell: sharper crests than a sine."""
    t = (x / length + phase) * 2 * math.pi
    return -amp * (0.62 * math.sin(t) + 0.24 * math.sin(2 * t + 0.6) + 0.08 * math.sin(3 * t + 1.2))


def wave_layer(p: dict, x0: float, x1: float, base: float, amp: float, length: float, phase: float,
               fill: str, hatch: str, bottom: float, rng: random.Random, foam: bool = True) -> str:
    xs = [x0 + i * 3 for i in range(int((x1 - x0) / 3) + 1)]
    top = [(x, base + wave_profile(x, phase, amp, length)) for x in xs]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in top) + f" L{x1},{bottom} L{x0},{bottom} Z"
    out = [f'<path d="{d}" fill="{fill}"/>']
    # hatching: lines that follow the swell, fading with depth
    for k in range(1, 6):
        off = k * 5.5
        line = " L".join(f"{x:.1f},{y + off:.1f}" for x, y in top[::2])
        out.append(f'<path d="M{line}" fill="none" stroke="{hatch}" stroke-width="1.1" opacity="{0.55 - k * 0.08:.2f}"/>')
    out.append(f'<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in top) + f'" fill="none" stroke="{p["foam"]}" stroke-width="2"/>')
    if foam:
        for x, y in top:
            # foam fingers at the crests (where the swell is near its top)
            if y < base - amp * 0.55 and rng.random() < 0.35:
                r = rng.uniform(1.2, 2.6)
                out.append(f'<circle cx="{x + rng.uniform(-2, 2):.1f}" cy="{y - rng.uniform(1, 6):.1f}" r="{r:.1f}" fill="{p["foam"]}"/>')
    return "".join(out)


def table_mountain(p: dict, x: float, base: float, w: float, h: float) -> str:
    """Flat-topped Table Mountain with Devil's Peak (left) and Lion's Head (right), simplified."""
    def P(u: float, v: float) -> str:
        return f"{x + u * w:.1f},{base - v * h:.1f}"
    d = ("M" + P(0.0, 0.0) + " L" + P(0.07, 0.42) + " L" + P(0.13, 0.78) + " L" + P(0.17, 0.86) + " L" + P(0.21, 0.70)
         + " L" + P(0.27, 0.92) + " L" + P(0.30, 1.0) + " L" + P(0.66, 1.0) + " L" + P(0.70, 0.86) + " L" + P(0.76, 0.52)
         + " L" + P(0.80, 0.46) + " L" + P(0.85, 0.62) + " L" + P(0.88, 0.66) + " L" + P(0.92, 0.52) + " L" + P(1.0, 0.0) + " Z")
    out = [f'<path d="{d}" fill="{p["mountain"]}" stroke="{p["muted"]}" stroke-width="1.2" stroke-linejoin="round"/>']
    # ridge lines down the face, woodblock style
    for i in range(9):
        u = 0.31 + i * 0.04
        out.append(f'<path d="M{P(u, 0.98)} L{P(u - 0.02, 0.55)}" stroke="{p["muted"]}" stroke-width="0.9" opacity="0.5"/>')
    # the "tablecloth": a band of cloud spilling over the top
    cy = base - 1.0 * h
    cloud = (f'M{x + 0.28 * w:.1f},{cy + 2:.1f} q{0.06 * w:.1f},-12 {0.12 * w:.1f},-2 q{0.07 * w:.1f},-11 {0.14 * w:.1f},0 '
             f'q{0.07 * w:.1f},-9 {0.13 * w:.1f},2 q-4,10 -{0.39 * w:.1f},2 z')
    out.append(f'<path d="{cloud}" fill="{p["foam"]}" opacity="0.92"/>')
    return "".join(out)


def scene(p: dict, x0: float, y0: float, w: float, h: float, uid: str, seed: int = 4) -> str:
    rng = random.Random(seed)
    out = [f'<clipPath id="clip-{uid}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10"/></clipPath>',
           f'<g clip-path="url(#clip-{uid})">',
           f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{p["sky"]}"/>']
    # sky bands
    for i in range(4):
        out.append(f'<line x1="{x0}" y1="{y0 + 22 + i * 13}" x2="{x0 + w}" y2="{y0 + 22 + i * 13}" stroke="{p["rule"]}" stroke-width="1"/>')
    sx, sy = x0 + w * 0.60, y0 + h * 0.34
    out.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{h * 0.2:.1f}" fill="{p["red"]}" opacity="0.92"/>')
    out.append(table_mountain(p, x0 + w * 0.10, y0 + h * 0.70, w * 0.86, h * 0.34))
    # three swells, back to front, each drifting slowly (wider than the clip so no edge shows)
    layers = [(0.68, 8, 120, 0.10, p["wave1"], p["wave3"], 11), (0.79, 13, 165, 0.45, p["wave2"], p["foam"], 14),
              (0.92, 19, 230, 0.8, p["wave1"], p["wave3"], 17)]
    for base_f, amp, length, phase, fill, hatch, dur in layers:
        layer = wave_layer(p, x0 - 60, x0 + w + 60, y0 + h * base_f, amp, length, phase, fill, hatch, y0 + h + 4, rng)
        out.append(f'<g>{layer}<animateTransform attributeName="transform" type="translate" '
                   f'values="0 0; -18 0; 0 0" dur="{dur}s" repeatCount="indefinite"/></g>')
    out.append("</g>")
    out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="none" stroke="{p["muted"]}" stroke-width="1"/>')
    return "".join(out)


# ------------------------------------------------------------------ banner

def banner(theme: str) -> str:
    p, uid, W, H = PALETTE[theme], f"b{theme}", 860, 300
    o = [defs(p, uid), paper(p, uid, W, H)]
    o.append(f'<rect x="9" y="9" width="{W - 18}" height="{H - 18}" rx="9" fill="none" stroke="{p["rule"]}" stroke-width="1.2"/>')
    o.append(scene(p, 470, 30, 360, 240, uid))
    o.append(seal(p, uid, 44, 46, 50, "EJ"))
    o.append(text("Ethan Joule", "display", 58, 40, 168, p["ink"]))
    o.append(text("Machine learning engineer", "display-italic", 24, 42, 204, p["soft"]))
    o.append(f'<line x1="42" y1="222" x2="120" y2="222" stroke="{p["red"]}" stroke-width="2.5"/>')
    for i, line in enumerate(("Focused on LLM and retrieval systems, with a background",
                              "in reinforcement learning, recommender systems and",
                              "probabilistic models")):
        o.append(text(line, "sans", 13.5, 42, 242 + i * 18.5, p["muted"]))
    o.append(text("JOHANNESBURG · CAPE TOWN", "sans-bold", 10.5, 108, 70, p["muted"], tracking=1.6))
    o.append(text("Open to ML engineering roles", "sans", 12, 108, 88, p["muted"]))
    return svg(W, H, "Ethan Joule, machine learning engineer, Johannesburg and Cape Town", "".join(o))



# ------------------------------------------------------------------ brush stroke

def brush(x0: float, x1: float, y: float, width: float, colour: str, seed: int = 1, opacity: float = 0.9) -> str:
    """A tapered ink stroke with a dry, ragged tail."""
    rng = random.Random(seed)
    n = 60
    top, bot = [], []
    for i in range(n + 1):
        u = i / n
        x = x0 + (x1 - x0) * u
        taper = math.sin(math.pi * min(1.0, u * 1.15)) ** 0.6 * (1 - 0.65 * u)
        wob = math.sin(u * 7 + seed) * 0.6
        hw = width / 2 * max(taper, 0.04)
        top.append((x, y + wob - hw * rng.uniform(0.85, 1.0)))
        bot.append((x, y + wob + hw * rng.uniform(0.85, 1.0)))
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in top + bot[::-1]) + " Z"
    out = [f'<path d="{d}" fill="{colour}" opacity="{opacity}"/>']
    for k in range(4):  # dry-brush streaks in the tail
        u0 = rng.uniform(0.55, 0.75)
        yy = y + rng.uniform(-width * 0.25, width * 0.25)
        out.append(f'<line x1="{x0 + (x1 - x0) * u0:.1f}" y1="{yy:.1f}" x2="{x0 + (x1 - x0) * rng.uniform(0.9, 1.04):.1f}" '
                   f'y2="{yy + rng.uniform(-1, 1):.1f}" stroke="{colour}" stroke-width="{rng.uniform(0.6, 1.4):.1f}" opacity="{opacity * 0.7:.2f}"/>')
    return "".join(out)


# ------------------------------------------------------------------ section headings

def heading(theme: str, number: str, title: str, aside: str) -> str:
    p, uid, W, H = PALETTE[theme], f"h{number}{theme}", 860, 78
    tw = text_width(title, "display", 34)
    o = [defs(p, uid)]
    o.append(seal(p, uid, 2, 18, 40, number, rot=-3))
    o.append(text(title, "display", 34, 58, 52, p["ink"]))
    o.append(brush(58 + tw + 18, W - 8, 42, 9, p["red"], seed=int(number)))
    o.append(text(aside, "display-italic", 15, W - 8, 70, p["muted"], anchor="end"))
    return svg(W, H, title, "".join(o))


# ------------------------------------------------------------------ project card headers

PROJECTS = {
    "f1tenth": dict(kicker="REINFORCEMENT LEARNING", seal="RL", title=["Autonomous Racing", "with Deep RL"],
                    stats=[("+1.7%", "faster on familiar tracks"), ("12–28%", "laps finished on Yas Marina")],
                    tags=["PyTorch", "Stable-Baselines3", "Gymnasium"]),
    "recommender": dict(kicker="RECOMMENDER SYSTEMS", seal="RS", title=["Hybrid Movie", "Recommender"],
                        stats=[("+11%", "NDCG@10 over ALS alone"), ("+29%", "Recall@10 over ALS alone")],
                        tags=["NumPy", "SciPy", "Flask", "Docker", "CI"]),
    "wumpus": dict(kicker="PROBABILISTIC MODELS", seal="PGM", title=["Find the", "Wumpus"],
                   stats=[("94%", "of 200 steps tracked exactly"), ("< 0.25", "cells mean error, smoothed")],
                   tags=["C++", "Python", "HMMs", "Belief propagation", "EM"]),
    "research": dict(kicker="LLM AGENTS", seal="AI", title=["Multi-Agent", "Research Assistant"],
                     stats=[("14–19", "findings per question, up from 4–5"), ("106", "sources consulted by the fact checker")],
                     tags=["CrewAI", "OpenAI", "Pydantic"]),
}


def chips(p: dict, x: float, y: float, tags: list[str], max_x: float, size: float = 11.5) -> tuple[str, float]:
    out, cx = [], x
    for t in tags:
        w = text_width(t, "sans", size) + 16
        if cx + w > max_x:
            break
        out.append(f'<rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="22" rx="3" fill="none" stroke="{p["muted"]}" stroke-width="1"/>')
        out.append(text(t, "sans", size, cx + 8, y + 15, p["soft"]))
        cx += w + 6
    return "".join(out), cx


def card_header(theme: str, key: str) -> str:
    p, uid, W, H = PALETTE[theme], f"c{key}{theme}", 440, 200
    d = PROJECTS[key]
    o = [defs(p, uid)]
    o.append(text(d["kicker"], "sans-bold", 10.5, 0, 16, p["red"], tracking=1.5))
    o.append(seal(p, uid, W - 46, 2, 42, d["seal"], rot=4))
    for i, line in enumerate(d["title"]):
        o.append(text(line, "display", 27, 0, 50 + i * 31, p["ink"]))
    for i, (num, cap) in enumerate(d["stats"]):
        x = i * 222
        o.append(text(num, "display", 30, x, 130, p["red"] if i == 0 else p["ink"]))
        o.append(text(cap, "sans", 11.5, x + 1, 150, p["muted"]))
    o.append(f'<line x1="0" y1="164" x2="{W}" y2="164" stroke="{p["rule"]}" stroke-width="1"/>')
    c, _ = chips(p, 0, 174, d["tags"], W)
    o.append(c)
    return svg(W, H, " ".join(d["title"]), "".join(o))


# ------------------------------------------------------------------ toolkit (skills)

TOOLKIT = [
    ("MACHINE LEARNING", ["PyTorch", "TensorFlow", "scikit-learn", "Stable-Baselines3", "Gymnasium"]),
    ("LLMS AND AGENTS", ["OpenAI API", "RAG", "LLM evaluation", "CrewAI", "Qdrant"]),
    ("BACKEND AND DATA", ["Python", "FastAPI", "Pydantic", "PostgreSQL", "Pandas", "NumPy"]),
    ("SHIPPING", ["Docker", "GitHub Actions", "pytest", "Linux", "GCP", "Hugging Face"]),
    ("ALSO", ["SQL", "C/C++", "C#", "TypeScript", "R"]),
]


def toolkit(theme: str) -> str:
    p, uid, W = PALETTE[theme], f"t{theme}", 860
    H = 26 + len(TOOLKIT) * 34
    o = [defs(p, uid)]
    for i, (label, tools) in enumerate(TOOLKIT):
        y = 8 + i * 34
        o.append(text(label, "sans-bold", 10.5, 0, y + 15, p["muted"], tracking=1.4))
        c, _ = chips(p, 170, y, tools, W)
        o.append(c)
    return svg(W, H, "Toolkit: " + "; ".join(f"{l.title()}: {', '.join(t)}" for l, t in TOOLKIT), "".join(o))


# ------------------------------------------------------------------ interests

def icon(name: str, p: dict) -> str:
    """Original line drawings in a 100x100 box: ink outline, one or two flat fills."""
    ink, sw = p["ink"], 'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    if name == "rl":
        return (f'<path d="M12,80 C20,30 60,20 88,30" fill="none" stroke="{p["muted"]}" stroke-width="16" stroke-linecap="round" opacity="0.35"/>'
                f'<path d="M12,80 C20,30 60,20 88,30" fill="none" stroke="{p["red"]}" {sw} stroke-dasharray="2 7"/>'
                f'<path d="M80,22 L90,30 L79,37" fill="none" stroke="{p["red"]}" {sw}/>'
                f'<circle cx="12" cy="80" r="5" fill="{ink}"/>')
    if name == "recsys":
        pts = [(16, 70), (30, 40), (52, 56), (70, 26), (86, 48), (60, 82), (38, 86)]
        lines = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{p["muted"]}" stroke-width="1.6"/>'
                        for a, b in zip(pts, pts[1:]))
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{ink}"/>' for x, y in pts)
        star = (f'<path d="M70,12 L74,22 L85,26 L74,30 L70,40 L66,30 L55,26 L66,22 Z" fill="{p["gold"]}">'
                f'<animate attributeName="opacity" values="1;0.35;1" dur="3.5s" repeatCount="indefinite"/></path>')
        return lines + dots + star
    if name == "pgm":
        c = [(20, 30), (50, 70), (80, 30)]
        f = [(35, 50), (65, 50)]
        e = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{p["muted"]}" stroke-width="2"/>'
                    for a, b in [(c[0], f[0]), (f[0], c[1]), (c[1], f[1]), (f[1], c[2])])
        nodes = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{p["paper"] if i != 1 else p["wave2"]}" stroke="{ink}" stroke-width="2.5"/>'
                        for i, (x, y) in enumerate(c))
        facs = "".join(f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" fill="{p["red"]}"/>' for x, y in f)
        return e + nodes + facs
    if name == "agents":
        n0, n1, n2 = (50, 16), [(22, 50), (50, 50), (78, 50)], [(14, 84), (34, 84), (66, 84), (86, 84)]
        edges = [(n0, n1[0]), (n0, n1[1]), (n0, n1[2]), (n1[0], n2[0]), (n1[0], n2[1]), (n1[2], n2[2]), (n1[2], n2[3])]
        e = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{p["muted"]}" stroke-width="2"/>' for a, b in edges)
        nodes = f'<circle cx="{n0[0]}" cy="{n0[1]}" r="8" fill="{p["red"]}"/>' + "".join(
            f'<circle cx="{x}" cy="{y}" r="6" fill="{ink}"/>' for x, y in n1) + "".join(
            f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" rx="2" fill="{p["paper"]}" stroke="{ink}" stroke-width="2"/>' for x, y in n2)
        return e + nodes
    if name == "chess":
        return (f'<path d="M24,92 H76 V84 H24 Z M28,84 H72 L68,76 H32 Z" fill="{ink}"/>'
                f'<path d="M33,76 C30,60 34,47 44,37 L40,22 L51,30 C60,24 69,28 74,37 C79,46 80,54 75,59 '
                f'L63,56 C58,55 55,58 54,62 C61,67 65,71 67,76 Z" fill="{ink}"/>'
                f'<circle cx="60" cy="40" r="3" fill="{p["paper"]}"/>'
                f'<path d="M45,40 C42,48 40,58 41,70" fill="none" stroke="{p["paper"]}" stroke-width="2" opacity="0.6"/>')
    if name == "soccer":
        pent = " ".join(f"{50 + 11 * math.cos(math.radians(-90 + i * 72)):.1f},{52 + 11 * math.sin(math.radians(-90 + i * 72)):.1f}" for i in range(5))
        spokes = "".join(
            f'<line x1="{50 + 11 * math.cos(math.radians(-90 + i * 72)):.1f}" y1="{52 + 11 * math.sin(math.radians(-90 + i * 72)):.1f}" '
            f'x2="{50 + 30 * math.cos(math.radians(-90 + i * 72)):.1f}" y2="{52 + 30 * math.sin(math.radians(-90 + i * 72)):.1f}" stroke="{ink}" stroke-width="2.5"/>'
            for i in range(5))
        ball = (f'<g><circle cx="50" cy="52" r="32" fill="{p["paper"]}" stroke="{ink}" stroke-width="3"/>'
                f'<polygon points="{pent}" fill="{ink}"/>{spokes}'
                f'<animateTransform attributeName="transform" type="rotate" values="0 50 52; 360 50 52" dur="18s" repeatCount="indefinite"/></g>')
        return f'<ellipse cx="50" cy="90" rx="24" ry="4" fill="{p["muted"]}" opacity="0.35"/>' + ball
    if name == "movies":
        stripes = "".join(f'<path d="M{18 + i * 16},26 l8,0 l-8,12 l-8,0 Z" fill="{p["paper"]}"/>' for i in range(5))
        return (f'<rect x="14" y="42" width="72" height="46" rx="3" fill="{ink}"/>'
                f'<g transform="rotate(-12 14 40)"><rect x="14" y="26" width="72" height="12" rx="2" fill="{ink}"/>{stripes}</g>'
                f'<line x1="22" y1="58" x2="78" y2="58" stroke="{p["paper"]}" stroke-width="2" opacity="0.6"/>'
                f'<line x1="22" y1="70" x2="62" y2="70" stroke="{p["paper"]}" stroke-width="2" opacity="0.6"/>')
    if name == "scifi":
        stars = "".join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{ink}"/>' for x, y in [(14, 18), (86, 14), (80, 84), (20, 86), (90, 60)])
        return (stars + f'<ellipse cx="50" cy="52" rx="40" ry="11" fill="none" stroke="{p["gold"]}" stroke-width="3" transform="rotate(-18 50 52)"/>'
                f'<circle cx="50" cy="52" r="22" fill="{p["wave2"]}" stroke="{ink}" stroke-width="3"/>'
                f'<path d="M30,44 C40,40 60,42 72,48" fill="none" stroke="{p["foam"]}" stroke-width="2" opacity="0.6"/>'
                '')
    if name == "fantasy":
        return (f'<path d="M70,14 A14,14 0 1 0 84,30 A11,11 0 1 1 70,14 Z" fill="{p["gold"]}"/>'
                f'<path d="M30,90 V44 H60 V90 Z" fill="{ink}"/>'
                f'<path d="M28,44 V36 H34 V40 H40 V36 H46 V40 H52 V36 H58 V40 H62 V44 Z" fill="{ink}"/>'
                f'<path d="M45,14 L36,34 H54 Z" fill="{p["red"]}"/>'
                f'<line x1="45" y1="14" x2="45" y2="6" stroke="{ink}" stroke-width="2"/><path d="M45,6 L53,9 L45,12" fill="{p["red"]}"/>'
                f'<rect x="41" y="56" width="8" height="12" rx="4" fill="{p["gold"]}"/><path d="M40,90 V80 A5,5 0 0 1 50,80 V90 Z" fill="{p["paper"]}"/>')
    if name == "anime":
        rays = "".join(
            f'<line x1="{50 + 30 * math.cos(a):.1f}" y1="{50 + 30 * math.sin(a):.1f}" x2="{50 + 48 * math.cos(a):.1f}" '
            f'y2="{50 + 48 * math.sin(a):.1f}" stroke="{ink}" stroke-width="{1.5 + (i % 3) * 0.8:.1f}"/>'
            for i, a in enumerate(math.radians(d) for d in range(0, 360, 15)))
        return (f'<rect x="4" y="4" width="92" height="92" fill="none" stroke="{ink}" stroke-width="3"/>{rays}'
                f'<path d="M50,30 L56,44 L71,46 L60,56 L63,71 L50,63 L37,71 L40,56 L29,46 L44,44 Z" fill="{p["red"]}"/>'
                f'<path d="M50,38 L50,52" stroke="{p["paper"]}" stroke-width="3" stroke-linecap="round"/><circle cx="50" cy="58" r="1.8" fill="{p["paper"]}"/>')
    if name == "liverpool":
        stripes = "".join(f'<rect x="{x}" y="36" width="7" height="28" fill="{p["foam"]}"/>' for x in (24, 36, 109, 121))
        fringe = "".join(f'<line x1="{16 + i * 4}" y1="64" x2="{16 + i * 4}" y2="74" stroke="{p["red"]}" stroke-width="2"/>' for i in range(5)) + \
            "".join(f'<line x1="{120 + i * 4}" y1="64" x2="{120 + i * 4}" y2="74" stroke="{p["red"]}" stroke-width="2"/>' for i in range(5))
        return (f'<g transform="rotate(-8 70 50)"><path d="M14,36 H138 V64 H14 Z" fill="{p["red"]}"/>{stripes}'
                f'{text("YNWA", "sans-bold", 15, 76, 56, p["foam"], anchor="middle", tracking=2.5)}{fringe}</g>')
    raise KeyError(name)


INTERESTS = [
    ("AT THE DESK", [("rl", "Reinforcement learning"), ("recsys", "Recommender systems"),
                     ("pgm", "Probabilistic models"), ("agents", "LLM agents")]),
    ("OFF THE CLOCK", [("chess", "Chess"), ("soccer", "Soccer"), ("movies", "Movies"), ("anime", "Anime")]),
    ("", [("scifi", "Sci-fi"), ("fantasy", "Fantasy"), ("liverpool", "Liverpool supporter")]),
]


def interests(theme: str) -> str:
    p, uid, W = PALETTE[theme], f"i{theme}", 860
    tw, th, gap = 205, 150, 13
    o = [defs(p, uid)]
    y = 0
    for label, tiles in INTERESTS:
        if label:
            o.append(text(label, "sans-bold", 10.5, 0, y + 14, p["muted"], tracking=1.5))
            y += 24
        x = 0
        for key, name in tiles:
            w = tw * 2 + gap if key == "liverpool" else tw
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{th}" rx="8" fill="{p["paper2"]}" opacity="0.55"/>')
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{th}" rx="8" fill="none" stroke="{p["rule"]}" stroke-width="1.2"/>')
            icon_w, sc = (152, 1.25) if key == "liverpool" else (100, 0.8)
            o.append(f'<g transform="translate({x + (w - icon_w * sc) / 2:.1f},{y + (2 if key == "liverpool" else 12)}) scale({sc})">{icon(key, p)}</g>')
            o.append(text(name, "display", 15.5, x + w / 2, y + th - 20, p["ink"], anchor="middle"))
            x += w + gap
        y += th + gap
    return svg(W, y, "Interests: " + ", ".join(n for _, t in INTERESTS for _, n in t), "".join(o))


# ------------------------------------------------------------------ footer

def footer(theme: str) -> str:
    p, uid, W, H = PALETTE[theme], f"f{theme}", 860, 130
    rng = random.Random(9)
    o = [defs(p, uid)]
    o.append(f'<clipPath id="fc-{uid}"><rect width="{W}" height="{H}" rx="12"/></clipPath><g clip-path="url(#fc-{uid})">')
    o.append(f'<circle cx="{W * 0.78}" cy="62" r="30" fill="{p["red"]}" opacity="0.9"/>')
    for base_f, amp, length, phase, fill, hatch, dur in [(0.55, 7, 150, 0.2, p["wave1"], p["wave3"], 12),
                                                         (0.72, 10, 190, 0.6, p["wave2"], p["foam"], 15),
                                                         (0.9, 12, 240, 0.9, p["wave1"], p["wave3"], 19)]:
        layer = wave_layer(p, -60, W + 60, H * base_f, amp, length, phase, fill, hatch, H + 4, rng)
        o.append(f'<g>{layer}<animateTransform attributeName="transform" type="translate" values="0 0; -20 0; 0 0" '
                 f'dur="{dur}s" repeatCount="indefinite"/></g>')
    o.append("</g>")
    o.append(seal(p, uid, 18, 14, 34, "EJ", rot=-5))
    o.append(text("Thanks for stopping by.", "display-italic", 17, 64, 38, p["soft"]))
    return svg(W, H, "", "".join(o))

if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        (ASSETS / f"banner-{theme}.svg").write_text(banner(theme))
        (ASSETS / f"heading-projects-{theme}.svg").write_text(heading(theme, "01", "Projects", "built, measured, written up"))
        (ASSETS / f"heading-interests-{theme}.svg").write_text(heading(theme, "02", "Interests", "at the desk and off the clock"))
        for key in PROJECTS:
            (ASSETS / f"card-{key}-header-{theme}.svg").write_text(card_header(theme, key))
        (ASSETS / f"toolkit-{theme}.svg").write_text(toolkit(theme))
        (ASSETS / f"interests-{theme}.svg").write_text(interests(theme))
        (ASSETS / f"footer-{theme}.svg").write_text(footer(theme))
    print("ok")
