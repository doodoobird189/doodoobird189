"""Rebuild the four project-card images (light and dark, all 16:9) in the Rose Pine palette of
ethanjoule.com, into assets/rosepine/.

Sources:
- F1TENTH: replays of final-evaluation episodes (F1Tenth repo, scripts/record_laps.py),
  rendered by the portfolio's tools/f1tenth_replay_gif.py in the site's own themes.
- Wumpus: the portfolio's tools/wumpus_gif.py on the wumpus-tracker repo, in the site's own
  palettes, then each frame centred on a 16:9 canvas.
- Recommender: the portfolio's full-size app screenshot, mounted on a 16:9 paper mat.
- Research: tools/src/card-research-*.svg (the Rose Pine pipeline diagram), widened to 16:9.

Usage: python3 tools/card_images.py [~/portfolio] [~/projects/F1Tenth] [~/projects/wumpus-tracker]
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageSequence

TOOLS = Path(__file__).resolve().parent
ASSETS = TOOLS.parent / "assets" / "rosepine"
HOME = Path.home()
PORTFOLIO = Path(sys.argv[1]) if len(sys.argv) > 1 else HOME / "portfolio"
F1TENTH = Path(sys.argv[2]) if len(sys.argv) > 2 else HOME / "projects/F1Tenth"
WUMPUS = Path(sys.argv[3]) if len(sys.argv) > 3 else HOME / "projects/wumpus-tracker"
# Paper mat and rule: Rose Pine Moon (dark) and Dawn (light)
MAT = {"dark": ((35, 33, 54), (68, 65, 90)), "light": ((250, 244, 237), (223, 218, 217))}
WUMPUS_PALETTE = {"dark": "rosepine", "light": "rosepine-light"}


def f1tenth(theme: str) -> None:
    replays, tracks = F1TENTH / "results/replays/main", F1TENTH / "data/tracks"
    out = ASSETS / f"card-f1tenth-{theme}.gif"
    subprocess.run([sys.executable, "-I", str(PORTFOLIO / "tools/f1tenth_replay_gif.py"),
                    str(tracks / "YasMarina/YasMarina_centerline.csv"), str(out), theme,
                    "--car", str(replays / "td3_1_YasMarina_0.npz"), "TD3 · seed 1", "rl",
                    "--car", str(replays / "follow_the_gap_-_YasMarina_0.npz"), "Follow-the-Gap (tuned)", "base",
                    "--title", "Yas Marina · same start, same sensor noise", "--after-crash", "2.5",
                    "--crash-label", "TD3 crashes at corner A", "--lidar", "0", "--rotate", "-90"], check=True)
    for extra in ("_last.png", "_mid.png"):
        Path(str(out).replace(".gif", extra)).unlink(missing_ok=True)


def wumpus(theme: str) -> None:
    out = ASSETS / f"card-wumpus-{theme}.gif"
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "raw.gif"
        subprocess.run([sys.executable, "-I", str(PORTFOLIO / "tools/wumpus_gif.py"), str(WUMPUS), "2",
                        WUMPUS_PALETTE[theme], str(raw)], check=True)
        g = Image.open(raw)
        durations, frames = [], []
        for fr in ImageSequence.Iterator(g):
            durations.append(fr.info.get("duration", 100))
            rgb = fr.convert("RGB")
            small = rgb.resize((round(rgb.width * 450 / rgb.height), 450), Image.LANCZOS)
            canvas = Image.new("RGB", (800, 450), rgb.getpixel((2, 2)))
            canvas.paste(small, ((800 - small.width) // 2, 0))
            frames.append(canvas)
    pal = frames[len(frames) // 2].quantize(colors=128, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    q[0].save(out, save_all=True, append_images=q[1:], duration=durations, loop=0, optimize=True)


def recommender(theme: str) -> None:
    src = Image.open(PORTFOLIO / "assets/recommender/screenshot.png").convert("RGB")
    mat, rule = MAT[theme]
    H = 540
    W = H * 16 // 9
    img = src.resize((round(src.width * (H - 48) / src.height), H - 48), Image.LANCZOS)
    im = Image.new("RGB", (W, H), mat)
    x, y = (W - img.width) // 2, (H - img.height) // 2
    im.paste(img, (x, y))
    ImageDraw.Draw(im).rectangle([x - 7, y - 7, x + img.width + 6, y + img.height + 6], outline=rule, width=1)
    im.save(ASSETS / f"card-recommender-{theme}.jpg", quality=88)


def research(theme: str) -> None:
    s = (TOOLS / "src" / f"card-research-{theme}.svg").read_text()
    for a, b in (('viewBox="-20 -75 960 600" width="800" height="500"', 'viewBox="-73.33 -75 1066.67 600" width="800" height="450"'),
                 ('<rect x="-20" y="-75" width="960" height="600"', '<rect x="-73.33" y="-75" width="1066.67" height="600"')):
        if s.count(a) != 1:
            raise SystemExit(f"card-research-{theme}.svg: expected one {a[:30]!r}")
        s = s.replace(a, b)
    (ASSETS / f"card-research-{theme}.svg").write_text(s)


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        f1tenth(theme)
        wumpus(theme)
        recommender(theme)
        research(theme)
    print("ok")
