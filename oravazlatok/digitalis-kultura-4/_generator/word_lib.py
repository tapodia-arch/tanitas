"""Tanári vázlat és diák Word (Word 2007-kompatibilis, nincs automatikus sorszámozás)."""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

from theme import (
    W_CORAL,
    W_HEADER,
    W_INK,
    W_NAVY,
    W_SOFT,
    W_TEAL,
    W_YELLOW,
    add_text,
    cell_text,
    para,
    set_narrow_margins,
    shade_cell,
)


def _new_doc():
    doc = Document()
    set_narrow_margins(doc.sections[0], 1.5)
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(12)
    return doc


def save_doc(doc, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def teacher_doc(L: dict) -> Document:
    doc = _new_doc()
    n = L["n"]
    para(doc, f"{n}. óra  ·  Digitális kultúra 4.", bold=True, size=11, color=W_TEAL, space_after=2)
    para(doc, L["title"], bold=True, size=22, color=W_NAVY, space_after=4)
    para(doc, f"{L['topic']}  ·  tankönyv: {L['tk']}  ·  45 perc  ·  4.b", size=11, color=W_INK, space_after=10)

    para(doc, "Célok", bold=True, size=14, color=W_NAVY, space_after=4)
    for g in L["goals"]:
        p = para(doc, f"—  {g}", size=12, space_after=3)
        p.paragraph_format.left_indent = Cm(0.2)

    para(doc, "Eszközök", bold=True, size=14, color=W_NAVY, space_before=8, space_after=4)
    para(doc, L["tools"], size=12)

    para(doc, "Hálózati meghajtó", bold=True, size=14, color=W_NAVY, space_before=8, space_after=4)
    para(
        doc,
        "A diák a [TANANYAG-MAPPA] mappából másolja a gyakorlót a [SAJÁT-MAPPA] mappájába. "
        "Ott dolgozik. Diákfájlban nincs valós meghajtóbetű. Mentés: "
        f"4dk_o{n:02d}_vezeteknev_keresztnev.docx",
        size=12,
    )

    para(doc, "Időbeosztás", bold=True, size=14, color=W_NAVY, space_before=8, space_after=4)
    tbl = doc.add_table(rows=1 + len(L["timing"]), cols=2)
    tbl.style = "Table Grid"
    cell_text(tbl.rows[0].cells[0], "Perc", bold=True, size=11, color=RGBColor(255, 255, 255), fill=W_HEADER)
    cell_text(tbl.rows[0].cells[1], "Mi történik", bold=True, size=11, color=RGBColor(255, 255, 255), fill=W_HEADER)
    for i, (mins, what) in enumerate(L["timing"], start=1):
        cell_text(tbl.rows[i].cells[0], mins, size=11, fill=W_SOFT if i % 2 == 0 else None)
        cell_text(tbl.rows[i].cells[1], what, size=11, fill=W_SOFT if i % 2 == 0 else None)

    para(doc, "Tanári megjegyzés", bold=True, size=14, color=W_NAVY, space_before=12, space_after=4)
    para(doc, L.get("notes", "A tankönyvi feladat a keret. A gyakorló Word a hálón a kötelező munka."), size=12)

    para(doc, "Kész online feladatok (kivetítőre / ha marad idő)", bold=True, size=14, color=W_NAVY, space_before=8, space_after=4)
    if L.get("nkp"):
        para(doc, f"NKP okostankönyv: {L['nkp']}", size=11)
    for title, url in L.get("links", []):
        para(doc, f"{title}: {url}", size=11)

    para(doc, "Differenciálás", bold=True, size=14, color=W_NAVY, space_before=8, space_after=4)
    para(doc, L.get("diff", "A plusz feladat csak akkor, ha a kötelező kész. SNI/BTMN: kevesebb gépelt mondat, szóbeli segítség, minta a kivetítőn."), size=12)

    para(doc, "Értékelés ezen az órán", bold=True, size=14, color=W_NAVY, space_before=8, space_after=4)
    para(doc, L.get("eval", "Szóbeli visszajelzés. Jegy csak a kijelölt számonkérő órákon."), size=12)

    if L.get("hw"):
        para(doc, "Házi / szorgalmi", bold=True, size=14, color=W_NAVY, space_before=8, space_after=4)
        para(doc, L["hw"], size=12)

    if L.get("key"):
        para(doc, "Javítókulcs (tanárnak)", bold=True, size=14, color=W_CORAL, space_before=10, space_after=4)
        for line in L["key"]:
            para(doc, line, size=12)

    para(
        doc,
        "A tankönyvi ábrák és feladatok az Oktatási Hivatal OH-DIG04TA kiadványából valók. "
        "Az online játékok (LearningApps, Wordwall, Code.org, Scratch) a készítők oldalán nyílnak meg.",
        size=9,
        color=W_INK,
        italic=True,
        space_before=14,
    )
    return doc


def student_doc(L: dict) -> Document:
    doc = _new_doc()
    n = L["n"]
    P = L["practice"]

    para(doc, f"Digitális kultúra 4.  ·  {n}. óra", bold=True, size=11, color=W_TEAL, space_after=2)
    para(doc, L["title"], bold=True, size=20, color=W_NAVY, space_after=6)

    box = doc.add_table(rows=1, cols=1)
    box.style = "Table Grid"
    cell_text(
        box.cell(0, 0),
        "1. Másold ezt a fájlt a [TANANYAG-MAPPA] mappából a [SAJÁT-MAPPA] mappádba.\n"
        "2. Csak a saját mappádban dolgozz.\n"
        f"3. Mentés másként, ez a név:  4dk_o{n:02d}_vezeteknev_keresztnev.docx\n"
        "   (a vezetékneved és a keresztneved kisbetűvel, ékezet nélkül)",
        size=12,
        fill=W_SOFT,
    )

    meta = doc.add_table(rows=2, cols=2)
    meta.style = "Table Grid"
    cell_text(meta.cell(0, 0), "Neved", bold=True, size=12, fill=W_HEADER, color=RGBColor(255, 255, 255))
    cell_text(meta.cell(0, 1), "", size=12, fill=W_YELLOW)
    cell_text(meta.cell(1, 0), "Dátum", bold=True, size=12, fill=W_HEADER, color=RGBColor(255, 255, 255))
    cell_text(meta.cell(1, 1), "", size=12, fill=W_YELLOW)
    meta.columns[0].width = Cm(4)
    meta.columns[1].width = Cm(14)

    para(doc, P.get("intro", "Írj a sárga mezőkbe. Nem kell nyomtatni."), size=12, space_before=10, space_after=8)

    for i, task in enumerate(P["tasks"], start=1):
        para(doc, f"Feladat {i}", bold=True, size=14, color=W_NAVY, space_before=10, space_after=4)
        para(doc, task["text"], size=12, space_after=4)
        rows = task.get("rows", 2)
        t = doc.add_table(rows=rows, cols=1)
        t.style = "Table Grid"
        for r in range(rows):
            cell_text(t.rows[r].cells[0], task.get("hint", "") if r == 0 else "", size=12, fill=W_YELLOW)
            t.rows[r].cells[0].width = Cm(18)

    if P.get("selfeval", True):
        para(doc, "Önértékelés", bold=True, size=14, color=W_NAVY, space_before=12, space_after=4)
        para(doc, "Mennyire ment az órai munka? Írj egy számot 1-től 5-ig. (1 = nehéz volt, 5 = jól ment)", size=12)
        ev = doc.add_table(rows=1, cols=2)
        ev.style = "Table Grid"
        cell_text(ev.cell(0, 0), "Az én számom", bold=True, size=12)
        cell_text(ev.cell(0, 1), "", size=16, fill=W_YELLOW)

    return doc


def extra_wordsearch(n: int, title: str, words: list[str], grid: list[str]) -> Document:
    """Betűháló — a diák begépeli a megtalált szavakat. Nem nyomtatós karikázás."""
    doc = _new_doc()
    para(doc, f"Digitális kultúra 4.  ·  {n}. óra  ·  extra", bold=True, size=11, color=W_TEAL)
    para(doc, title, bold=True, size=18, color=W_NAVY)
    para(
        doc,
        "Másold a [SAJÁT-MAPPA] mappába. A hálóban elrejtett szavakat írd be a sárga mezőkbe. "
        "A szavak vízszintesen vagy függőlegesen állnak, mind nagybetűvel.",
        size=12,
    )
    tbl = doc.add_table(rows=len(grid), cols=len(grid[0]))
    tbl.style = "Table Grid"
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            cell_text(tbl.rows[r].cells[c], ch, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, bold=True)
            tbl.rows[r].cells[c].width = Cm(0.7)

    para(doc, "Keresendő szavak:", bold=True, size=12, space_before=10)
    para(doc, "   ".join(words), size=12)
    para(doc, "A megtalált szavak (gépelés):", bold=True, size=12, space_before=8)
    ans = doc.add_table(rows=len(words), cols=2)
    ans.style = "Table Grid"
    for i, w in enumerate(words):
        cell_text(ans.rows[i].cells[0], f"{i+1}.", size=12)
        cell_text(ans.rows[i].cells[1], "", size=12, fill=W_YELLOW)
    return doc
