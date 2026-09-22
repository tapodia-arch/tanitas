"""Tanári vázlat és diák Word (Word 2007-kompatibilis, nincs automatikus sorszámozás)."""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from theme import (
    W_CORAL,
    W_HEADER,
    W_INK,
    W_NAVY,
    W_SOFT,
    W_TEAL,
    W_YELLOW,
    cell_text,
    para,
    set_narrow_margins,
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


def _plain(it) -> str:
    if isinstance(it, (list, tuple)):
        return str(it[0])
    return str(it)


def _answer(it) -> str:
    if isinstance(it, (list, tuple)) and len(it) >= 2:
        return str(it[1])
    return ""


def _set_row_height(row, twips=420):
    tr = row._tr
    trPr = tr.get_or_add_trPr()
    for old in trPr.findall(qn("w:trHeight")):
        trPr.remove(old)
    h = OxmlElement("w:trHeight")
    h.set(qn("w:val"), str(twips))
    h.set(qn("w:hRule"), "atLeast")
    trPr.append(h)


def _set_widths(table, widths_cm):
    table.autofit = False
    for row in table.rows:
        for i, w in enumerate(widths_cm):
            row.cells[i].width = Cm(w)


def _choice_answer_lines(L: dict) -> list[str]:
    lines = []
    tasks = L.get("practice", {}).get("tasks", [])
    for i, task in enumerate(tasks, start=1):
        kind = task.get("kind", "write")
        bits = []
        if kind in ("choice", "letters"):
            for j, it in enumerate(task.get("items", []), start=1):
                a = _answer(it)
                if a:
                    bits.append(f"{j}={a}")
        elif kind == "mc":
            for j, q in enumerate(task.get("questions", []), start=1):
                a = q.get("answer")
                if a:
                    bits.append(f"{j}={a}")
        if bits:
            lines.append(f"Feladat {i}: " + ", ".join(bits))
    return lines


def _render_task(doc, i: int, task: dict) -> None:
    title = f"Feladat {i}"
    if task.get("points"):
        title += f"  ·  {task['points']} pont"
    para(doc, title, bold=True, size=14, color=W_NAVY, space_before=10, space_after=4)
    para(doc, task["text"], size=12, space_after=4)

    kind = task.get("kind", "write")
    if kind in ("choice", "letters"):
        _choice_block(doc, task)
    elif kind == "mc":
        _mc_block(doc, task)
    else:
        rows = task.get("rows", 2)
        t = doc.add_table(rows=rows, cols=1)
        t.style = "Table Grid"
        for r in range(rows):
            cell_text(t.rows[r].cells[0], task.get("hint", "") if r == 0 else "", size=12, fill=W_YELLOW)
            t.rows[r].cells[0].width = Cm(18)
            _set_row_height(t.rows[r], 360)


def _choice_block(doc, task: dict) -> None:
    choices = task.get("choices") or []
    if choices:
        legend = doc.add_table(rows=1, cols=len(choices))
        legend.style = "Table Grid"
        for j, ch in enumerate(choices):
            letter, label = ch[0], ch[1]
            cell_text(
                legend.rows[0].cells[j],
                f"{letter} = {label}",
                bold=True,
                size=12,
                color=RGBColor(255, 255, 255),
                fill=W_HEADER,
                align=WD_ALIGN_PARAGRAPH.CENTER,
            )
        _set_widths(legend, [18 / len(choices)] * len(choices))
        para(doc, "", space_after=4)

    items = task.get("items") or []
    header = task.get("item_header", "Fogalom")
    t = doc.add_table(rows=1 + len(items), cols=3)
    t.style = "Table Grid"
    cell_text(t.rows[0].cells[0], "#", bold=True, size=11, color=RGBColor(255, 255, 255), fill=W_HEADER, align=WD_ALIGN_PARAGRAPH.CENTER)
    cell_text(t.rows[0].cells[1], header, bold=True, size=11, color=RGBColor(255, 255, 255), fill=W_HEADER)
    cell_text(t.rows[0].cells[2], "Betű", bold=True, size=11, color=RGBColor(255, 255, 255), fill=W_HEADER, align=WD_ALIGN_PARAGRAPH.CENTER)
    for r, it in enumerate(items, start=1):
        cell_text(t.rows[r].cells[0], str(r), size=12, fill=W_SOFT if r % 2 == 0 else None, align=WD_ALIGN_PARAGRAPH.CENTER)
        cell_text(t.rows[r].cells[1], _plain(it), size=12, fill=W_SOFT if r % 2 == 0 else None)
        cell_text(t.rows[r].cells[2], "", size=16, fill=W_YELLOW, align=WD_ALIGN_PARAGRAPH.CENTER)
        t.rows[r].cells[2].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        _set_row_height(t.rows[r], 420)
    _set_widths(t, [1.4, 14.1, 2.5])


def _mc_block(doc, task: dict) -> None:
    questions = task.get("questions") or []
    t = doc.add_table(rows=1 + len(questions), cols=3)
    t.style = "Table Grid"
    cell_text(t.rows[0].cells[0], "#", bold=True, size=11, color=RGBColor(255, 255, 255), fill=W_HEADER, align=WD_ALIGN_PARAGRAPH.CENTER)
    cell_text(t.rows[0].cells[1], "Kérdés", bold=True, size=11, color=RGBColor(255, 255, 255), fill=W_HEADER)
    cell_text(t.rows[0].cells[2], "Betű", bold=True, size=11, color=RGBColor(255, 255, 255), fill=W_HEADER, align=WD_ALIGN_PARAGRAPH.CENTER)
    for r, q in enumerate(questions, start=1):
        opts = "     ".join(f"{let} = {lab}" for let, lab in q.get("choices", []))
        body = q["q"] + ("\n" + opts if opts else "")
        cell_text(t.rows[r].cells[0], str(r), size=12, fill=W_SOFT if r % 2 == 0 else None, align=WD_ALIGN_PARAGRAPH.CENTER)
        cell_text(t.rows[r].cells[1], body, size=12, fill=W_SOFT if r % 2 == 0 else None)
        cell_text(t.rows[r].cells[2], "", size=16, fill=W_YELLOW, align=WD_ALIGN_PARAGRAPH.CENTER)
        t.rows[r].cells[2].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        _set_row_height(t.rows[r], 700)
    _set_widths(t, [1.4, 14.1, 2.5])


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

    auto = _choice_answer_lines(L)
    if auto:
        para(doc, "Betűs megoldás (gyors javítás)", bold=True, size=14, color=W_CORAL, space_before=10, space_after=4)
        for line in auto:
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
    heading = L.get("heading") or f"Digitális kultúra 4.  ·  {n}. óra"
    save_as = L.get("save_as") or f"4dk_o{n:02d}_vezeteknev_keresztnev.docx"

    para(doc, heading, bold=True, size=11, color=W_TEAL, space_after=2)
    para(doc, L["title"], bold=True, size=20, color=W_NAVY, space_after=6)

    box = doc.add_table(rows=1, cols=1)
    box.style = "Table Grid"
    cell_text(
        box.cell(0, 0),
        "1. Másold ezt a fájlt a [TANANYAG-MAPPA] mappából a [SAJÁT-MAPPA] mappádba.\n"
        "2. Csak a saját mappádban dolgozz.\n"
        f"3. Mentés másként, ez a név:  {save_as}\n"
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
        _render_task(doc, i, task)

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
