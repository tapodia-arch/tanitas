"""Mintaképek: rácsok, forgatós ház, öko „fotók”."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


NAVY = (11, 45, 62)
TEAL = (26, 122, 116)
CORAL = (201, 92, 66)
GOLD = (196, 149, 69)
CREAM = (246, 241, 230)
GREEN = (46, 125, 90)
RED = (168, 56, 48)
WHITE = (255, 255, 255)
WALL = (55, 70, 78)


def _font(size: int):
    for name in ("calibri.ttf", "Calibri.ttf", "arial.ttf", "C:\\Windows\\Fonts\\calibri.ttf", "C:\\Windows\\Fonts\\arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _cell(draw, x, y, s, fill, label=None):
    draw.rounded_rectangle([x + 4, y + 4, x + s - 4, y + s - 4], radius=10, fill=fill, outline=NAVY, width=2)
    if label:
        f = _font(22)
        bbox = draw.textbbox((0, 0), label, font=f)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((x + (s - tw) / 2, y + (s - th) / 2 - 2), label, fill=WHITE, font=f)


def grid(path: Path, cells: list[list[str]], caption: str):
    """cells: '' empty, 'W' wall, 'S' start, 'G' goal, 'A' start A, 'B' start B, 'a' goal A, 'b' goal B, '*' star."""
    rows, cols = len(cells), len(cells[0])
    s = 88
    pad_top = 70
    im = Image.new("RGB", (cols * s + 40, rows * s + pad_top + 36), CREAM)
    d = ImageDraw.Draw(im)
    d.text((20, 18), caption, fill=NAVY, font=_font(22))
    colors = {
        "": (232, 236, 232),
        "W": WALL,
        "S": TEAL,
        "G": GOLD,
        "*": GOLD,
        "A": TEAL,
        "B": CORAL,
        "a": (120, 180, 170),
        "b": (220, 150, 130),
    }
    labels = {"S": "S", "G": "Cél", "*": "*", "A": "A", "B": "B", "a": "A+", "b": "B+", "W": ""}
    for r in range(rows):
        for c in range(cols):
            k = cells[r][c]
            _cell(d, 20 + c * s, pad_top + r * s, s, colors.get(k, WHITE), labels.get(k))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)


def house(path: Path):
    im = Image.new("RGB", (640, 480), (190, 220, 235))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 320, 640, 480], fill=(110, 160, 90))
    d.polygon([(120, 260), (320, 80), (520, 260)], fill=CORAL)
    d.rectangle([160, 260, 480, 430], fill=(245, 236, 214))
    d.rectangle([280, 320, 360, 430], fill=NAVY)
    d.rectangle([190, 300, 250, 360], fill=(140, 200, 220))
    d.rectangle([390, 300, 450, 360], fill=(140, 200, 220))
    d.ellipse([40, 40, 120, 120], fill=GOLD)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)


def nature(path: Path, kind: str):
    im = Image.new("RGB", (800, 500), (210, 230, 245))
    d = ImageDraw.Draw(im)
    if kind == "fa":
        d.rectangle([0, 360, 800, 500], fill=(90, 140, 70))
        d.rectangle([370, 250, 430, 400], fill=(90, 60, 40))
        d.ellipse([280, 80, 520, 300], fill=(40, 110, 55))
        cap = "udvar_fa"
    elif kind == "level":
        d.ellipse([180, 80, 620, 400], fill=(40, 130, 70))
        d.line([(400, 400), (400, 80)], fill=(40, 80, 40), width=8)
        cap = "level"
    elif kind == "madar":
        d.ellipse([300, 200, 500, 320], fill=NAVY)
        d.polygon([(500, 250), (620, 220), (500, 280)], fill=CORAL)
        d.ellipse([340, 230, 370, 260], fill=WHITE)
        cap = "madar"
    else:
        d.rectangle([0, 280, 800, 500], fill=(70, 120, 80))
        d.rectangle([80, 160, 720, 280], fill=(180, 170, 150))
        cap = "udvar"
    d.text((24, 18), cap, fill=NAVY, font=_font(28))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)


def make_all(root: Path):
    h = root / "halozat"
    grid(
        h / "o27" / "o27_racs.png",
        [
            ["S", "", "", "W", ""],
            ["", "W", "", "W", ""],
            ["", "W", "", "", ""],
            ["", "", "W", "", ""],
            ["", "", "", "", "*"],
        ],
        "27. óra — Start (S) a Csillagig. Falnak nem megyünk.",
    )
    grid(h / "o28" / "o28_a.png", [["S", "", ""], ["W", "W", ""], ["", "", "G"]], "28/A — könnyű")
    grid(
        h / "o28" / "o28_b.png",
        [["S", "", "W", ""], ["", "W", "", ""], ["", "", "W", ""], ["W", "", "", "G"]],
        "28/B — közepes",
    )
    grid(
        h / "o28" / "o28_c.png",
        [
            ["S", "W", "", "", ""],
            ["", "W", "", "W", ""],
            ["", "", "", "W", ""],
            ["W", "W", "", "", ""],
            ["", "", "W", "", "G"],
        ],
        "28/C — plusz",
    )
    grid(
        h / "o30" / "o30_racs.png",
        [
            ["A", "", "", "W", "B"],
            ["", "W", "", "", ""],
            ["", "", "W", "", ""],
            ["", "", "", "W", ""],
            ["b", "", "", "", "a"],
        ],
        "30. óra — A kék Start→A+   B piros Start→B+. Ne ütközzenek.",
    )
    house(h / "o12" / "o12_minta.png")
    nature(h / "o15" / "o15_fa.png", "fa")
    nature(h / "o15" / "o15_level.png", "level")
    nature(h / "o15" / "o15_madar.png", "madar")
    nature(h / "o15" / "o15_udvar.png", "udvar")
