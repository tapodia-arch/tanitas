"""Kiterjesztések oktatóanyag — 6. szakkör (6szk)."""

from __future__ import annotations

import shutil
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Cm, Inches as DocInches, Pt, RGBColor
from openpyxl import Workbook
from pptx.dml.color import RGBColor as PptRGB
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Emu

from theme import (
    CORAL,
    CREAM,
    GOLD,
    INK,
    MUTED,
    NAVY,
    SOFT,
    TEAL,
    WHITE,
    W_HEADER,
    W_NAVY,
    W_TEAL,
    W_YELLOW,
    blank_slide,
    cell_text,
    content_slide,
    fill_shape,
    footer,
    header_bar,
    new_prs,
    para,
    rounded,
    set_box_text,
    tb,
    title_slide,
)
from word_lib import _new_doc, save_doc, student_doc

FONT = Path("/usr/share/fonts/truetype/macos/Inter-Regular.ttf")
FONT_B = Path("/usr/share/fonts/truetype/macos/Inter-Bold.ttf")

DOC = (43, 87, 154)
XLS = (33, 115, 70)
PPTC = (183, 71, 42)
TXT = (90, 99, 104)
ZIPC = (196, 149, 69)
EXE = (168, 56, 48)
AUD = (102, 80, 140)
VID = (201, 92, 66)
IMG = (26, 122, 116)

LEARNINGAPPS = "https://learningapps.org/6636364"
LEARNINGAPPS_VIEW = "https://learningapps.org/view6636364"
COURSE = "Digitális kultúra  ·  6. szakkör"
N = 6


def _f(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    p = FONT_B if bold else FONT
    try:
        return ImageFont.truetype(str(p), size)
    except OSError:
        return ImageFont.load_default()


def _center(d, xywh, text, font, fill):
    x, y, w, h = xywh
    bb = d.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text((x + (w - tw) / 2 - bb[0], y + (h - th) / 2 - bb[1]), text, font=font, fill=fill)


def ext_badge(path: Path, ext: str, color: tuple[int, int, int]) -> Path:
    s = 280
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([12, 16, 268, 272], 32, fill=(11, 45, 62, 50))
    d.rounded_rectangle([4, 4, 260, 260], 30, fill=color)
    d.rounded_rectangle([18, 92, 246, 246], 22, fill=(255, 255, 255))
    label = ext if ext.startswith(".") else f".{ext}"
    _center(d, (4, 8, 256, 84), label.upper(), _f(36, True), (255, 255, 255))
    _center(d, (18, 92, 228, 154), label, _f(44, True), color)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    return path


def mini_photo(path: Path, kind: str) -> Path:
    im = Image.new("RGB", (640, 400), (210, 230, 245))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 260, 640, 400], fill=(90, 140, 70))
    d.ellipse([40, 36, 130, 126], fill=(196, 149, 69))
    if kind == "jpg":
        d.polygon([(80, 260), (220, 120), (340, 260)], fill=(80, 110, 90))
        d.polygon([(280, 260), (420, 90), (560, 260)], fill=(50, 90, 70))
        cap = "minta.jpg — fénykép"
    elif kind == "png":
        d.rounded_rectangle([180, 80, 460, 300], 24, fill=(26, 122, 116))
        d.ellipse([250, 130, 390, 250], fill=(246, 241, 230))
        cap = "minta.png — ábra, átlátszó is lehet"
    elif kind == "bmp":
        d.rectangle([60, 80, 580, 300], fill=(43, 87, 154))
        d.rectangle([60, 80, 580, 120], fill=(11, 45, 62))
        cap = "minta.bmp — nagy, tömörítetlen kép"
    else:
        d.ellipse([200, 90, 440, 300], fill=(201, 92, 66))
        cap = "minta.gif"
    d.text((20, 16), cap, fill=(11, 45, 62), font=_f(22, True))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    return path


def mini_gif(path: Path) -> Path:
    a = Image.new("RGB", (480, 300), (26, 122, 116))
    b = Image.new("RGB", (480, 300), (201, 92, 66))
    da, db = ImageDraw.Draw(a), ImageDraw.Draw(b)
    da.text((70, 120), "GIF  1", fill=(255, 255, 255), font=_f(48, True))
    db.text((70, 120), "GIF  2", fill=(255, 255, 255), font=_f(48, True))
    path.parent.mkdir(parents=True, exist_ok=True)
    a.save(path, save_all=True, append_images=[b], duration=500, loop=0)
    return path


def win_extensions_mock(path: Path) -> Path:
    im = Image.new("RGB", (1400, 780), (246, 241, 230))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1400, 70], fill=(11, 45, 62))
    d.text((28, 18), "Intéző   ·   Nézet", fill=(255, 255, 255), font=_f(28, True))
    d.rounded_rectangle([40, 110, 1360, 720], 18, fill=(255, 255, 255))
    d.rectangle([40, 110, 1360, 200], fill=(26, 122, 116))
    d.text((70, 132), "Pipáld be:  Fájlnévkiterjesztések", fill=(255, 255, 255), font=_f(32, True))
    rows = [
        ("dolgozat.docx", "Microsoft Word"),
        ("foto.jpg", "Fényképek"),
        ("zene.mp3", "Groove Zene"),
        ("jatek.exe", "Alkalmazás"),
    ]
    y = 230
    d.rectangle([70, y, 1330, y + 54], fill=(11, 45, 62))
    d.text((90, y + 12), "Név", fill=(255, 255, 255), font=_f(22, True))
    d.text((720, y + 12), "Típus / program", fill=(255, 255, 255), font=_f(22, True))
    y += 54
    for i, (name, typ) in enumerate(rows):
        bg = (230, 240, 238) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([70, y, 1330, y + 70], fill=bg)
        d.text((90, y + 18), name, fill=(11, 45, 62), font=_f(26, True))
        d.text((720, y + 18), typ, fill=(90, 99, 104), font=_f(24))
        y += 70
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    return path


def win_defaults_mock(path: Path) -> Path:
    im = Image.new("RGB", (1400, 780), (246, 241, 230))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 320, 780], fill=(11, 45, 62))
    d.text((28, 28), "Beállítások", fill=(196, 149, 69), font=_f(22, True))
    for i, name in enumerate(["Rendszer", "Eszközök", "Alkalmazások", "Fiókok"]):
        y = 90 + i * 70
        if name == "Alkalmazások":
            d.rectangle([0, y, 320, y + 64], fill=(26, 122, 116))
        d.text((36, y + 16), name, fill=(255, 255, 255), font=_f(24, True))
    d.text((360, 28), "Alapértelmezett alkalmazások", fill=(11, 45, 62), font=_f(32, True))
    d.text((360, 78), "Windows 10  ·  egy kiterjesztéshez egy program", fill=(90, 99, 104), font=_f(20))
    rows = [
        ("Fényképnézegető", "Fényképek", ".jpg  .png  .bmp  .gif"),
        ("Videolejátszó", "Filmek és TV", ".mp4  .mov  .avi"),
        ("Zenelejátszó", "Groove Zene", ".mp3  .wav"),
        ("Webböngésző", "böngésző", "a honlapok"),
    ]
    y = 140
    for title, app, exts in rows:
        d.rounded_rectangle([360, y, 1360, y + 130], 16, fill=(255, 255, 255))
        d.rectangle([360, y, 378, y + 130], fill=(26, 122, 116))
        d.text((408, y + 18), title, fill=(11, 45, 62), font=_f(26, True))
        d.text((408, y + 58), f"{app}     ·     {exts}", fill=(90, 99, 104), font=_f(22))
        y += 148
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    return path


def win_openwith_mock(path: Path) -> Path:
    im = Image.new("RGB", (1400, 780), (246, 241, 230))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([80, 50, 560, 730], 16, fill=(255, 255, 255))
    d.rectangle([80, 50, 560, 110], fill=(11, 45, 62))
    d.text((110, 64), "foto.jpg  —  jobb klikk", fill=(255, 255, 255), font=_f(22, True))
    items = [
        "Megnyitás",
        "Megnyitás ezzel  ▸",
        "Másolás",
        "Átnevezés",
        "Tulajdonságok",
    ]
    for i, it in enumerate(items):
        y = 130 + i * 70
        if "ezzel" in it:
            d.rectangle([80, y - 10, 560, y + 54], fill=(230, 240, 238))
            d.text((120, y), it, fill=(26, 122, 116), font=_f(24, True))
        else:
            d.text((120, y), it, fill=(28, 35, 41), font=_f(24))
    d.rounded_rectangle([620, 50, 1320, 730], 16, fill=(255, 255, 255))
    d.rectangle([620, 50, 1320, 130], fill=(26, 122, 116))
    d.text((650, 72), "Másik alkalmazás választása", fill=(255, 255, 255), font=_f(26, True))
    apps = ["Fényképek", "Paint", "böngésző", "Word (nem erre való)"]
    for i, app in enumerate(apps):
        y = 170 + i * 80
        d.rounded_rectangle([660, y, 1280, y + 64], 12, fill=(246, 241, 230))
        d.text((690, y + 16), app, fill=(11, 45, 62), font=_f(24, True))
    d.rounded_rectangle([660, 520, 1280, 680], 12, fill=(255, 242, 204))
    d.text((690, 545), "☑  Mindig ez az alkalmazás", fill=(11, 45, 62), font=_f(24, True))
    d.text((690, 595), "nyissa meg a(z) .jpg fájlokat", fill=(11, 45, 62), font=_f(22))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    return path


def zip_flow_mock(path: Path) -> Path:
    im = Image.new("RGB", (1600, 420), (246, 241, 230))
    d = ImageDraw.Draw(im)
    steps = [
        ("1", "Másold", "dolgozat.docx"),
        ("2", "Nevezd át", "dolgozat.zip"),
        ("3", "Bontsd ki", "word / media"),
        ("4", "Képek", "kep1.png"),
    ]
    colors = [(26, 122, 116), (201, 92, 66), (196, 149, 69), (11, 45, 62)]
    for i, ((n, title, sub), col) in enumerate(zip(steps, colors)):
        x = 30 + i * 400
        d.rounded_rectangle([x, 40, x + 340, 380], 24, fill=(255, 255, 255))
        d.ellipse([x + 24, 64, x + 88, 128], fill=col)
        _center(d, (x + 24, 64, 64, 64), n, _f(28, True), (255, 255, 255))
        d.text((x + 110, 78), title, fill=(11, 45, 62), font=_f(28, True))
        d.rounded_rectangle([x + 28, 180, x + 312, 300], 16, fill=col)
        _center(d, (x + 28, 180, 284, 120), sub, _f(22, True), (255, 255, 255))
        if i < 3:
            d.polygon([(x + 352, 190), (x + 388, 210), (x + 352, 230)], fill=(11, 45, 62))
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    return path


def pic(slide, path, l, t, w, h):
    slide.shapes.add_picture(str(path), l, t, w, h)


def _rgb(t):
    return PptRGB(*t)


def ext_row(slide, y, items, icon_dir):
    n = len(items)
    gap = Inches(0.18)
    w = (Inches(12.2) - gap * (n - 1)) / n
    x = Inches(0.55)
    for ext, apps, color in items:
        rounded(slide, x, y, w, Inches(2.35), WHITE)
        fill_shape(slide, x, y, w, Inches(0.1), _rgb(color))
        ip = icon_dir / f"{ext.replace('.', '')}.png"
        if ip.exists():
            pic(slide, ip, x + Inches(0.18), y + Inches(0.22), Inches(0.72), Inches(0.72))
        tb(slide, x + Inches(0.98), y + Inches(0.28), w - Inches(1.15), Inches(0.55), f".{ext}", size=22, color=NAVY, bold=True)
        tb(slide, x + Inches(0.16), y + Inches(1.1), w - Inches(0.3), Inches(1.1), apps, size=13, color=MUTED)
        x += w + gap


def slide(prs, kicker, title, page=""):
    return content_slide(prs, N, kicker, title, page, course=COURSE)


def family_slide(prs, n, kicker, title, lead, items, icon_dir, page):
    s = slide(prs, kicker, title, page)
    tb(s, Inches(0.55), Inches(1.38), Inches(12.2), Inches(0.42), lead, size=16, color=MUTED)
    ext_row(s, Inches(1.9), items[:5], icon_dir)
    if len(items) > 5:
        ext_row(s, Inches(4.4), items[5:], icon_dir)
    return s


def build_ppt(icon_dir: Path, img_dir: Path) -> object:
    n = N
    prs = new_prs()
    title_slide(
        prs,
        n,
        "Szakkör",
        "A fájl vége mesél",
        "Kiterjesztések, programok, társítás — Windows 10",
        "",
        badge="6. szakkör",
        meta="6szk  ·  kiterjesztések  ·  társítás  ·  Windows 10",
    )

    s = slide(prs, "Egy pont, és utána jön", "Mi a kiterjesztés?", "2")
    rounded(s, Inches(0.55), Inches(1.7), Inches(12.2), Inches(2.0), WHITE)
    tb(s, Inches(0.9), Inches(2.05), Inches(11.5), Inches(1.3), "dolgozat  .  docx", size=40, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
    tb(s, Inches(0.9), Inches(3.15), Inches(5.4), Inches(0.4), "a fájl neve", size=16, color=MUTED, align=PP_ALIGN.CENTER)
    tb(s, Inches(6.5), Inches(3.15), Inches(5.4), Inches(0.4), "a kiterjesztés — a típus", size=16, color=TEAL, align=PP_ALIGN.CENTER)
    for i, (h, b, c) in enumerate(
        [
            ("Mit árul el?", "Milyen adat van a fájlban, és melyik program nyissa meg.", TEAL),
            ("Hol van?", "A név végén, az utolsó pont után. Mindig ott van — ha látod.", CORAL),
            ("Egy szabály", "A kiterjesztést nem töröljük. Ha eltűnik, a gép nem tudja, mivel nyissa.", GOLD),
        ]
    ):
        x = Inches(0.55) + i * Inches(4.15)
        rounded(s, x, Inches(4.0), Inches(3.95), Inches(2.85), WHITE)
        fill_shape(s, x, Inches(4.0), Inches(3.95), Inches(0.12), c)
        tb(s, x + Inches(0.22), Inches(4.25), Inches(3.5), Inches(0.55), h, size=18, color=NAVY, bold=True)
        tb(s, x + Inches(0.22), Inches(4.9), Inches(3.5), Inches(1.7), b, size=16, color=INK)

    s = slide(prs, "Különben nem látod a .docx-et", "Kapcsold be a kiterjesztést", "3")
    pic(s, img_dir / "win_ext.png", Inches(0.7), Inches(1.45), Inches(12.0), Inches(5.55))

    s = slide(prs, "Nyolc család", "Ezekkel találkozol a szakkörön", "4")
    families = [
        ("Szöveg", ".doc  .docx  .odt  .txt", DOC),
        ("Táblázat", ".xls  .xlsx  .ods", XLS),
        ("Bemutató", ".ppt  .pptx", PPTC),
        ("Tömörített", ".zip  .rar  .7z", ZIPC),
        ("Program", ".exe  .bat  .com", EXE),
        ("Hang", ".mp3  .wav", AUD),
        ("Film", ".mp4  .mov  .flv", VID),
        ("Kép", ".jpg  .png  .gif", IMG),
    ]
    for i, (head, body, col) in enumerate(families):
        r, c = divmod(i, 4)
        x = Inches(0.55) + c * Inches(3.2)
        y = Inches(1.5) + r * Inches(2.7)
        rounded(s, x, y, Inches(3.02), Inches(2.5), WHITE)
        fill_shape(s, x, y, Inches(3.02), Inches(0.14), _rgb(col))
        tb(s, x + Inches(0.2), y + Inches(0.4), Inches(2.6), Inches(0.6), head, size=22, color=NAVY, bold=True)
        tb(s, x + Inches(0.2), y + Inches(1.15), Inches(2.6), Inches(1.05), body, size=16, color=MUTED)

    family_slide(
        prs,
        n,
        "Amit írsz, olvasol",
        "Szöveg és dokumentum",
        "Word, LibreOffice Writer, Jegyzettömb, WordPad. A .pdf-et olvasni szoktuk, nem órai fogalmazásra.",
        [
            ("doc", "régi Word\nWord, Writer", DOC),
            ("docx", "mai Word\nWord, Writer", DOC),
            ("odt", "LibreOffice\nWriter, Word is", DOC),
            ("rtf", "egyszerű szöveg\nWord, WordPad", TXT),
            ("txt", "sima szöveg\nJegyzettömb", TXT),
        ],
        icon_dir,
        "5",
    )

    family_slide(
        prs,
        n,
        "Számok, oszlopok",
        "Táblázat",
        "Excel és LibreOffice Calc. A .xls a régi, az .xlsx a mai Excel.",
        [
            ("xls", "régi Excel\nExcel, Calc", XLS),
            ("xlsx", "mai Excel\nExcel, Calc", XLS),
            ("ods", "LibreOffice\nCalc, Excel is", XLS),
        ],
        icon_dir,
        "6",
    )

    family_slide(
        prs,
        n,
        "Kivetítőre",
        "Bemutató",
        "PowerPoint és LibreOffice Impress. A LearningApps-játékban a .ppt a szöveges csoportba kerül — ott aszerint rakd.",
        [
            ("ppt", "régi PowerPoint\nPowerPoint, Impress", PPTC),
            ("pptx", "mai PowerPoint\nPowerPoint, Impress", PPTC),
        ],
        icon_dir,
        "7",
    )

    family_slide(
        prs,
        n,
        "Sok fájl egy dobozban",
        "Tömörített fájlok",
        "Intéző (zip), 7-Zip, WinRAR. Először másold ki, aztán bontsd ki. Az .iso lemezkép — a játékban a tömörítettekhez tartozik.",
        [
            ("zip", "Windows is tudja\nIntéző, 7-Zip", ZIPC),
            ("rar", "WinRAR / 7-Zip", ZIPC),
            ("tar", "gyakori Linuxon\n7-Zip", ZIPC),
            ("7z", "7-Zip sajátja", ZIPC),
        ],
        icon_dir,
        "8",
    )

    s = slide(prs, "Ezt futtatod, nem olvasod", "Programok  ·  vigyázat", "9")
    ext_row(
        s,
        Inches(1.55),
        [
            ("exe", "kész program\ncsak ismert forrásból", EXE),
            ("bat", "parancsfájl\nJegyzettömbben olvasható", EXE),
            ("com", "régi program\nne nyisd ismeretlenül", EXE),
        ],
        icon_dir,
    )
    rounded(s, Inches(0.55), Inches(4.2), Inches(12.2), Inches(2.65), WHITE)
    fill_shape(s, Inches(0.55), Inches(4.2), Inches(0.16), Inches(2.65), CORAL)
    tb(s, Inches(1.0), Inches(4.4), Inches(11.3), Inches(0.55), "Szabály a gépteremben", size=20, color=CORAL, bold=True)
    tb(
        s,
        Inches(1.0),
        Inches(5.05),
        Inches(11.3),
        Inches(1.5),
        "Ismeretlen .exe-t és .bat-ot nem nyitunk. Dupla kattintás = a program elindul.\n"
        "Ha a tanár adta a mappából, az más: azt a tanár ellenőrizte.",
        size=18,
        color=INK,
    )

    family_slide(
        prs,
        n,
        "Fülhallgató",
        "Hang",
        "Groove Zene, Windows Media Player, VLC. A .mp3 a mindennapi, a .wav nagyobb, „nyers” hang.",
        [
            ("mp3", "zene, hanganyag\nGroove, VLC", AUD),
            ("wav", "tömörítetlen hang\nGroove, VLC", AUD),
        ],
        icon_dir,
        "10",
    )

    family_slide(
        prs,
        n,
        "Mozgókép",
        "Film, videó",
        "Filmek és TV, VLC. Az iskolai gépen a VLC gyakran többet tud, mint a beépített lejátszó.",
        [
            ("mp4", "mai film\nFilmek és TV, VLC", VID),
            ("mov", "gyakori telefonon\nVLC, QuickTime", VID),
            ("flv", "régi webes film\nVLC", VID),
            ("avi", "régi Windows-film\nVLC", VID),
        ],
        icon_dir,
        "11",
    )

    s = slide(prs, "Amit látsz", "Kép", "12")
    tb(s, Inches(0.55), Inches(1.38), Inches(12.2), Inches(0.4), "Fényképek, Paint, böngésző. A .gif mozoghat. A .jpg a fénykép, a .png az ábra.", size=16, color=MUTED)
    ext_row(
        s,
        Inches(1.85),
        [
            ("bmp", "nagy, nyers kép\nPaint, Fényképek", IMG),
            ("jpg", "fénykép\nFényképek, Paint", IMG),
            ("png", "ábra, logó\nPaint, Fényképek", IMG),
            ("gif", "lehet animált\nböngésző, Fényképek", IMG),
        ],
        icon_dir,
        )
    rounded(s, Inches(0.55), Inches(4.45), Inches(12.2), Inches(2.4), WHITE)
    tb(s, Inches(0.9), Inches(4.65), Inches(11.5), Inches(0.45), "Ugyanaz a kép, más doboz", size=18, color=NAVY, bold=True)
    tb(
        s,
        Inches(0.9),
        Inches(5.2),
        Inches(11.5),
        Inches(1.4),
        "A .jpeg ugyanaz, mint a .jpg. Paintben: Fájl → Mentés másként → típus.\n"
        "A minták a 6szk/mintak mappában: jpg, png, bmp, gif.",
        size=16,
        color=INK,
    )

    s = slide(prs, "Okosság — ügyeseknek / tanári demo", "A .docx belül egy ZIP", "13")
    tb(
        s,
        Inches(0.55),
        Inches(1.4),
        Inches(12.2),
        Inches(0.7),
        "A .docx, .xlsx, .pptx (és a .odt is) tömörített doboz. XML + képek. Másolaton próbáld, az eredetit ne bántsd.",
        size=16,
        color=MUTED,
    )
    pic(s, img_dir / "zip_flow.png", Inches(0.55), Inches(2.15), Inches(12.2), Inches(3.2))
    rounded(s, Inches(0.55), Inches(5.5), Inches(12.2), Inches(1.4), WHITE)
    tb(
        s,
        Inches(0.85),
        Inches(5.7),
        Inches(11.6),
        Inches(1.05),
        "Windows figyelmeztet: „ha megváltoztatod, lehet, hogy nem nyílik meg.” Ez most jó: a .zip-et ki lehet bontani.\n"
        "Utána: word/media  (Excelben: xl/media   PowerPointban: ppt/media).",
        size=15,
        color=INK,
    )

    s = slide(prs, "Egy kiterjesztés — egy program", "Társítás", "14")
    rounded(s, Inches(0.55), Inches(1.55), Inches(6.0), Inches(5.3), WHITE)
    fill_shape(s, Inches(0.55), Inches(1.55), Inches(6.0), Inches(0.7), TEAL)
    tb(s, Inches(0.85), Inches(1.65), Inches(5.4), Inches(0.5), "Társítás", size=22, color=WHITE, bold=True)
    tb(
        s,
        Inches(0.85),
        Inches(2.5),
        Inches(5.4),
        Inches(4.0),
        "A Windows összeköti a kiterjesztést és a programot.\n\n"
        ".jpg  →  Fényképek\n"
        ".docx  →  Word\n"
        ".mp3  →  zenelejátszó\n\n"
        "Dupla kattintás = az alapértelmezett program.",
        size=18,
        color=INK,
    )
    rounded(s, Inches(6.8), Inches(1.55), Inches(5.95), Inches(5.3), WHITE)
    fill_shape(s, Inches(6.8), Inches(1.55), Inches(5.95), Inches(0.7), CORAL)
    tb(s, Inches(7.1), Inches(1.65), Inches(5.4), Inches(0.5), "Megnyitás ezzel", size=22, color=WHITE, bold=True)
    tb(
        s,
        Inches(7.1),
        Inches(2.5),
        Inches(5.4),
        Inches(4.0),
        "Ugyanaz a .jpg megnyitható Paintben is, böngészőben is.\n\n"
        "Jobb klikk → Megnyitás ezzel.\n\n"
        "Ha bepipálod a „Mindig ez…”, az lesz az új alapértelmezett.",
        size=18,
        color=INK,
    )

    s = slide(prs, "Windows 10", "Alapértelmezett alkalmazás", "15")
    pic(s, img_dir / "win_defaults.png", Inches(0.7), Inches(1.4), Inches(12.0), Inches(5.6))

    s = slide(prs, "Windows 10", "Jobb klikk  ·  Megnyitás ezzel", "16")
    pic(s, img_dir / "win_openwith.png", Inches(0.7), Inches(1.4), Inches(12.0), Inches(5.6))

    s = slide(prs, "Lépésről lépésre", "Így állítod át (Win 10)", "17")
    steps = [
        "Start → fogaskerék (Beállítások).",
        "Alkalmazások → Alapértelmezett alkalmazások.",
        "Válassz típust (kép, zene, film), vagy görgess: fájltípus szerint.",
        "Vagy: a fájlon jobb klikk → Megnyitás ezzel → Másik alkalmazás.",
        "Pipa: Mindig ez az alkalmazás nyissa meg ezt a kiterjesztést.",
    ]
    for i, step in enumerate(steps):
        y = Inches(1.48) + i * Inches(1.05)
        ball = rounded(s, Inches(0.55), y + Inches(0.12), Inches(0.62), Inches(0.62), TEAL if i % 2 == 0 else CORAL)
        set_box_text(ball, [str(i + 1)], size=18, color=WHITE, align=PP_ALIGN.CENTER)
        rounded(s, Inches(1.4), y, Inches(11.35), Inches(0.9), WHITE)
        tb(s, Inches(1.7), y + Inches(0.22), Inches(10.8), Inches(0.5), step, size=18, color=INK)

    s = slide(prs, "Most ti jöttök", "Gyakorló: csoportosítás", "18")
    rounded(s, Inches(0.55), Inches(1.55), Inches(12.2), Inches(2.3), WHITE)
    fill_shape(s, Inches(0.55), Inches(1.55), Inches(0.16), Inches(2.3), TEAL)
    tb(s, Inches(1.0), Inches(1.7), Inches(11.3), Inches(0.5), "LearningApps — ha megy a net", size=22, color=NAVY, bold=True)
    tb(
        s,
        Inches(1.0),
        Inches(2.3),
        Inches(11.3),
        Inches(1.3),
        "Kiterjesztések csoportosítása  ·  puzzle\n" + LEARNINGAPPS,
        size=18,
        color=TEAL,
    )
    rounded(s, Inches(0.55), Inches(4.05), Inches(12.2), Inches(2.8), WHITE)
    fill_shape(s, Inches(0.55), Inches(4.05), Inches(0.16), Inches(2.8), GOLD)
    tb(s, Inches(1.0), Inches(4.2), Inches(11.3), Inches(0.45), "Ha nincs net: a Word gyakorló", size=22, color=NAVY, bold=True)
    tb(
        s,
        Inches(1.0),
        Inches(4.8),
        Inches(11.3),
        Inches(1.8),
        "A 6szk_gyakorlo.docx sárga mezőjébe betűt írsz: A szöveg, B kép, C hang/film, D program.\n"
        "A játékban a .ppt a szöveges csoportba megy — ott aszerint rakd.",
        size=18,
        color=INK,
    )

    s = slide(prs, "3 mondat, amit vidd magaddal", "Összefoglalás", "zárás")
    takes = [
        "A kiterjesztés megmondja, milyen fájl és melyik program nyissa.",
        "Társítás: dupla klikk = alapértelmezett. Jobb klikk = megnyitás ezzel.",
        "A .docx / .xlsx / .pptx belül zip. Programot (.exe) ismeretlenül nem nyitunk.",
    ]
    for i, t in enumerate(takes):
        y = Inches(1.55) + i * Inches(1.55)
        fill_shape(s, Inches(0.55), y, Inches(0.16), Inches(1.35), [TEAL, CORAL, GOLD][i])
        rounded(s, Inches(0.85), y, Inches(11.9), Inches(1.35), WHITE)
        tb(s, Inches(1.15), y + Inches(0.35), Inches(11.3), Inches(0.7), t, size=20, color=INK)
    return prs


def make_icons(icon_dir: Path) -> None:
    mapping = {
        "doc": DOC,
        "docx": DOC,
        "odt": DOC,
        "rtf": TXT,
        "txt": TXT,
        "xls": XLS,
        "xlsx": XLS,
        "ods": XLS,
        "ppt": PPTC,
        "pptx": PPTC,
        "zip": ZIPC,
        "rar": ZIPC,
        "tar": ZIPC,
        "7z": ZIPC,
        "exe": EXE,
        "bat": EXE,
        "com": EXE,
        "mp3": AUD,
        "wav": AUD,
        "mp4": VID,
        "mov": VID,
        "flv": VID,
        "avi": VID,
        "bmp": IMG,
        "jpg": IMG,
        "png": IMG,
        "gif": IMG,
    }
    for ext, col in mapping.items():
        ext_badge(icon_dir / f"{ext}.png", ext, col)


def make_samples(sample_dir: Path, img_dir: Path) -> None:
    sample_dir.mkdir(parents=True, exist_ok=True)
    (sample_dir / "01_olvasd_el.txt").write_text(
        "Ez egy .txt fájl. Jegyzettömb nyitja.\nA kiterjesztés: txt\n",
        encoding="utf-8",
    )
    jpg = mini_photo(sample_dir / "05_minta.jpg", "jpg")
    mini_photo(sample_dir / "06_minta.png", "png")
    mini_photo(sample_dir / "07_minta.bmp", "bmp")
    mini_gif(sample_dir / "08_minta.gif")

    doc = Document()
    doc.add_paragraph("Digitális kultúra 4.  ·  kiterjesztés-minta")
    doc.add_paragraph("Ez egy .docx fájl. A kép be van ágyazva — a zip-okossághoz.")
    doc.add_picture(str(jpg), width=DocInches(4.2))
    doc.add_paragraph("Tanári demo: másold, nevezd át .zip-re, bontsd ki, nyisd meg: word/media")
    docx_path = sample_dir / "02_dolgozat.docx"
    doc.save(docx_path)

    wb = Workbook()
    ws = wb.active
    ws.title = "minta"
    ws["A1"] = "Ez egy .xlsx fájl"
    ws["A2"] = "Excel vagy LibreOffice Calc nyitja."
    ws["B1"] = 4
    ws["B2"] = "osztály"
    wb.save(sample_dir / "03_tablazat.xlsx")

    mini = new_prs()
    sl = mini.slides.add_slide(mini.slide_layouts[6])
    fill_shape(sl, 0, 0, Inches(13.333), Inches(7.5), CREAM)
    tb(sl, Inches(0.8), Inches(2.4), Inches(11.5), Inches(1.2), "Ez egy .pptx fájl", size=36, color=NAVY, bold=True)
    tb(sl, Inches(0.8), Inches(3.7), Inches(11.5), Inches(0.8), "PowerPoint vagy Impress nyitja.", size=20, color=MUTED)
    mini.save(sample_dir / "04_bemutato.pptx")

    zpath = sample_dir / "09_csomag.zip"
    with zipfile.ZipFile(zpath, "w") as z:
        z.write(sample_dir / "01_olvasd_el.txt", "olvasd_el.txt")
        z.write(jpg, "minta.jpg")

    with zipfile.ZipFile(docx_path) as z:
        media = [n for n in z.namelist() if n.startswith("word/media/")]
        (sample_dir / "TANARNAK_zip_okossag.txt").write_text(
            "ZIP-okosság (másolaton!)\n"
            "1. Kapcsold be: Intéző → Nézet → Fájlnévkiterjesztések.\n"
            "2. Másold a 02_dolgozat.docx fájlt.\n"
            "3. A másolatot nevezd át: 02_dolgozat.zip\n"
            "4. Jobb klikk → Kibontás mind / Extract.\n"
            "5. word/media  — itt a kép.\n\n"
            f"Ebben a mintában: {', '.join(media) or '(nincs kép?)'}\n"
            "xlsx: xl/media     pptx: ppt/media     odt is zip.\n",
            encoding="utf-8",
        )


def teacher_notes() -> Document:
    doc = _new_doc()
    para(doc, "6. szakkör  ·  6szk", bold=True, size=11, color=W_TEAL, space_after=2)
    para(doc, "A fájl vége mesél", bold=True, size=22, color=W_NAVY)
    para(doc, "Az egész csomag a 6szk mappában van (a tanitas gyökérben, és a hálózati 6szk-ban is).", size=12)
    para(doc, "Kivetítő: 6szk_kiterjesztesek.pptx", size=12)
    para(doc, "Online gyakorló", bold=True, size=14, color=W_NAVY, space_before=10)
    para(doc, f"LearningApps — Kiterjesztések csoportosítása: {LEARNINGAPPS}", size=12)
    para(doc, "Puzzle. A tanár nyitja a kivetítőn, vagy a diák a gépén, ha a net megy.", size=12)
    para(
        doc,
        "A játék csoportjai: szöveges (.doc .docx .txt .wri .ppt .pdf), tömörített (.zip .rar .iso), "
        "hang (.wav .mp3 .wma), videó (.mp4 .wmv .mov .avi), futtatható (.com .bat .exe), "
        "kép (.png .bmp .jpg .jpeg .gif).",
        size=12,
    )
    para(doc, "Figyelem: a játékban a .ppt a szöveges csoportba tartozik. Mondd el, mielőtt játszanak.", size=12)
    para(doc, "Ha nincs net: 6szk_gyakorlo.docx — betűs csoportosítás (A–D).", size=12)
    para(doc, "Mintafájlok", bold=True, size=14, color=W_NAVY, space_before=10)
    para(doc, "6szk/mintak/  — txt, docx, xlsx, pptx, jpg, png, bmp, gif, zip.", size=12)
    para(doc, "Intézőben kapcsold be a kiterjesztést, aztán nézzétek a végződéseket és az ikonokat.", size=12)
    para(doc, "Zip-okosság (ügyesek / tanári demo)", bold=True, size=14, color=W_NAVY, space_before=10)
    para(doc, "Másolatot használj. mintak/02_dolgozat.docx → .zip → kibontás → word/media. Részlet: mintak/TANARNAK_zip_okossag.txt", size=12)
    para(doc, "Windows 10 társítás", bold=True, size=14, color=W_NAVY, space_before=10)
    para(doc, "Beállítások → Alkalmazások → Alapértelmezett alkalmazások. Vagy: jobb klikk → Megnyitás ezzel → Mindig ez…", size=12)
    para(doc, "A gépteremben az alapértelmezettet csak akkor állítsd, ha a gépprofil engedi. Elég a tanári gépen megmutatni.", size=12)
    return doc


def student_practice() -> Document:
    return student_doc(
        {
            "n": 6,
            "heading": "Digitális kultúra  ·  6. szakkör",
            "title": "Kiterjesztések",
            "save_as": "6szk_vezeteknev_keresztnev.docx",
            "practice": {
                "intro": "A sárga mezőbe csak egy betűt írj. Ha van net, a tanár a LearningApps-et is megnyitja.",
                "tasks": [
                    {
                        "kind": "choice",
                        "text": "Írd a sárga mezőbe a betűt. Netes párja: https://learningapps.org/6636364",
                        "choices": [
                            ("A", "szöveg / dokumentum"),
                            ("B", "kép"),
                            ("C", "hang vagy film"),
                            ("D", "program"),
                        ],
                        "items": [
                            (".docx", "A"),
                            (".jpg", "B"),
                            (".mp3", "C"),
                            (".exe", "D"),
                            (".txt", "A"),
                            (".png", "B"),
                            (".mp4", "C"),
                            (".bat", "D"),
                        ],
                    },
                    {
                        "kind": "choice",
                        "text": "Melyik program nyitja? Írd a betűt.",
                        "item_header": "Kiterjesztés",
                        "choices": [
                            ("A", "Word"),
                            ("B", "Excel"),
                            ("C", "PowerPoint"),
                            ("D", "Fényképek / Paint"),
                        ],
                        "items": [
                            (".docx", "A"),
                            (".xlsx", "B"),
                            (".pptx", "C"),
                            (".png", "D"),
                        ],
                    },
                ],
            },
        }
    )


def build_all(szk: Path, extra: Path | None = None) -> None:
    icon_dir = Path("/tmp/kiterjesztesek-icons")
    img_dir = Path("/tmp/kiterjesztesek-img")
    icon_dir.mkdir(parents=True, exist_ok=True)
    img_dir.mkdir(parents=True, exist_ok=True)
    make_icons(icon_dir)
    win_extensions_mock(img_dir / "win_ext.png")
    win_defaults_mock(img_dir / "win_defaults.png")
    win_openwith_mock(img_dir / "win_openwith.png")
    zip_flow_mock(img_dir / "zip_flow.png")
    if szk.exists():
        shutil.rmtree(szk)
    szk.mkdir(parents=True, exist_ok=True)
    make_samples(szk / "mintak", img_dir)
    build_ppt(icon_dir, img_dir).save(szk / "6szk_kiterjesztesek.pptx")
    save_doc(teacher_notes(), szk / "6szk_tanari.docx")
    save_doc(student_practice(), szk / "6szk_gyakorlo.docx")
    if extra:
        if extra.exists():
            shutil.rmtree(extra)
        shutil.copytree(szk, extra)
    print("OK 6szk", szk)
    if extra:
        print("OK háló", extra)


if __name__ == "__main__":
    repo = Path(__file__).resolve().parents[3]
    build_all(repo / "6szk", extra=repo / "oravazlatok" / "digitalis-kultura-4" / "halozat" / "6szk")
