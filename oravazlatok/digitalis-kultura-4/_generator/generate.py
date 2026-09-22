"""36 óra: tanári vázlat, PPT, gyakorló, extra, minták, forrásjegyzék."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side

from assets import make_all
from kiterjesztesek import build_all as build_kiterjesztesek
from lessons_a import all_lessons as a
from lessons_b import all_lessons as b
from lessons_c import all_lessons as c
from ppt_lib import build_ppt
from word_lib import extra_wordsearch, save_doc, student_doc, teacher_doc, _new_doc, para, cell_text
from theme import W_HEADER, W_NAVY, W_SOFT, W_TEAL
from docx.shared import RGBColor, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT = ROOT.parent
TANARI = OUT / "tanari"
HALO = OUT / "halozat"
FORRAS = OUT / "_forrasok"


def excel_o22(path: Path):
    wb = Workbook()
    ws = wb.active
    ws.title = "diagram"
    header = PatternFill("solid", fgColor="0B2D3E")
    yellow = PatternFill("solid", fgColor="FFF2CC")
    thin = Border(
        left=Side(style="thin", color="D5D0C4"),
        right=Side(style="thin", color="D5D0C4"),
        top=Side(style="thin", color="D5D0C4"),
        bottom=Side(style="thin", color="D5D0C4"),
    )
    ws["A1"] = "Digitális kultúra 4.  ·  22. óra  ·  oszlopdiagram"
    ws["A1"].font = Font(name="Calibri", size=14, bold=True, color="0B2D3E")
    ws.merge_cells("A1:D1")
    ws["A2"] = "Másold a [SAJÁT-MAPPA] mappába. A sárga cellákba írhatsz saját adatot. Kijelölés: A4:B9 → Beszúrás → Oszlop."
    ws.merge_cells("A2:D2")
    ws["A4"] = "Megnevezés"
    ws["B4"] = "Darab"
    for col in ("A", "B"):
        ws[f"{col}4"].font = Font(name="Calibri", bold=True, color="FFFFFF")
        ws[f"{col}4"].fill = header
    data = [("alma", 8), ("körte", 5), ("banán", 6), ("szőlő", 3), ("barack", 4)]
    for i, (name, n) in enumerate(data, start=5):
        ws[f"A{i}"] = name
        ws[f"B{i}"] = n
        ws[f"A{i}"].fill = yellow
        ws[f"B{i}"].fill = yellow
        ws[f"A{i}"].font = Font(name="Calibri", size=12)
        ws[f"B{i}"].font = Font(name="Calibri", size=12)
        ws[f"A{i}"].border = thin
        ws[f"B{i}"].border = thin
    ws["A11"] = "A diagram címe (ezt a diagramba is írd be):"
    ws["A12"] = "Osztály kedvenc gyümölcsei (minta — átírhatod)"
    ws["A12"].fill = yellow
    ws.column_dimensions["A"].width = 44
    ws.column_dimensions["B"].width = 14
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


def hasznalat():
    doc = _new_doc()
    para(doc, "Digitális kultúra 4. — hogyan használd", bold=True, size=22, color=W_NAVY)
    para(doc, "OH-DIG04TA  ·  4.b  ·  36 óra  ·  nincs nyomtatás  ·  Word 2007", size=12, color=W_TEAL)
    para(doc, "Mappák", bold=True, size=16, color=W_NAVY, space_before=12)
    para(doc, "tanari  — óravázlat (docx) és prezentáció (pptx). Ezt NE tedd a diákok tananyag-mappájába.")
    para(doc, "halozat  — ezt másold a [TANANYAG-MAPPA] mappába, óránkénti almappákkal (o01 … o36).")
    para(doc, "_forrasok  — letöltött kész anyagok: hivatalos tankönyv PDF, tanári közösségi példák, OkosDoboz kézikönyv. Tanárnak.")
    para(doc, "Diákfájlok", bold=True, size=16, color=W_NAVY, space_before=12)
    para(doc, "A gyakorlóban [TANANYAG-MAPPA] és [SAJÁT-MAPPA] áll. Valós T:\\ útvonal nincs. Sárga mezőbe gépelnek. Nincs húzás, pipa, automatikus sorszámozás.")
    para(doc, "Csoportosítás és dolgozat: a fogalom / kérdés mellett sárga cella van. Oda egy betűt kell írni (A, B, C). Így gépen is gyorsan megy, Word 2007-ben is.")
    para(doc, "Fájlnév: 4dk_o07_vezeteknev_keresztnev.docx")
    para(doc, "Számonkérés", bold=True, size=16, color=W_NAVY, space_before=12)
    para(doc, "7. gyakorlati mentés · 10. dolgozat I–II. (betűs) · 19. kártya+PPT · 26. dolgozat IV–V. (betűs) · 35–36. projekt")
    para(doc, "Jegy: 91–100% 5; 75–90% 4; 63–74% 3; 51–62% 2; 50% alatt 1.")
    para(doc, "Kész online feladatok", bold=True, size=16, color=W_NAVY, space_before=12)
    para(doc, "LearningApps, Wordwall, NKP, Code.org, Scratch: a tanári vázlatban és a PPT utolsó előtti diáin. Ezeket nem lehet jogszerűen „letölteni fájlba” — a tanár nyitja a kivetítőn. A letöltött PDF-ek a _forrasok mappában vannak.")
    para(doc, "OkosDoboz: nincs külön digitális kultúra tantárgy. Alsós matek/magyar gyakorlóra jó 5 percben, nem helyettesíti ezt a tanmenetet.")
    para(doc, "Scratch: fiók nélkül, Fájl → letöltés .sb3 a saját mappába. A zöld zászlóhoz kell az „amikor a zöld zászlóra kattintanak” sapka.")
    para(doc, "Szerzői jog", bold=True, size=16, color=W_NAVY, space_before=12)
    para(doc, "A tankönyv (OH-DIG04TA) az Oktatási Hivatalé — iskolai használatra a hivatalos PDF a _forrasok között. Az óravázlatok és a PPT-k ehhez a tanmenethez készültek, nem a tankönyv másolatai. LearningApps/Wordwall a készítők oldalán marad.")
    return doc


def forrasjegyzek(lessons):
    doc = _new_doc()
    para(doc, "Forrásjegyzék — Digitális kultúra 4.", bold=True, size=20, color=W_NAVY)
    para(doc, "Letöltve a _forrasok mappába", bold=True, size=14, color=W_NAVY, space_before=10)
    para(doc, "OH-DIG04TA_tankonyv.pdf — hivatalos tankönyv, tankonyvkatalogus.hu (Oktatási Hivatal).")
    para(doc, "tanmenet_pelda_tanari_kozosseg.pdf — tanári közösségi tanmenetpélda (Mozello), nem a 4.b hivatalos tanmenete.")
    para(doc, "alkotas_szamonkeres_pelda.pdf — alkotás témakör számonkérési minta (tanári).")
    para(doc, "okosdoboz_modszertani.pdf — OkosDoboz módszertani kézikönyv. Maga az OkosDoboz nem digitális kultúra-feladattár.")
    para(doc, "Állandó portálok", bold=True, size=14, color=W_NAVY, space_before=10)
    para(doc, "NKP okostankönyv: https://www.nkp.hu/tankonyv/digitalis-kultura-4/")
    para(doc, "Tankönyvkatalógus: https://www.tankonyvkatalogus.hu/tankonyv/OH-DIG04TA")
    para(doc, "Scratch: https://scratch.mit.edu/create")
    para(doc, "Code.org: https://studio.code.org/")
    para(doc, "Óránkénti online feladatok (tanári vázlatban is)", bold=True, size=14, color=W_NAVY, space_before=10)
    tbl = doc.add_table(rows=1, cols=3)
    tbl.style = "Table Grid"
    cell_text(tbl.rows[0].cells[0], "Óra", bold=True, size=10, color=RGBColor(255, 255, 255), fill=W_HEADER)
    cell_text(tbl.rows[0].cells[1], "Cím", bold=True, size=10, color=RGBColor(255, 255, 255), fill=W_HEADER)
    cell_text(tbl.rows[0].cells[2], "Linkek", bold=True, size=10, color=RGBColor(255, 255, 255), fill=W_HEADER)
    for L in lessons:
        row = tbl.add_row()
        cell_text(row.cells[0], str(L["n"]), size=10)
        cell_text(row.cells[1], L["title"], size=10)
        links = []
        if L.get("nkp"):
            links.append(L["nkp"])
        links.extend(u for _, u in L.get("links", []))
        cell_text(row.cells[2], "\n".join(links) if links else "—", size=9)
    return doc


def main():
    lessons = a() + b() + c()
    assert len(lessons) == 36, len(lessons)
    nums = [L["n"] for L in lessons]
    assert nums == list(range(1, 37)), nums

    make_all(OUT)
    excel_o22(HALO / "o22" / "4dk_o22_diagram.xlsx")
    build_kiterjesztesek(OUT)
    save_doc(hasznalat(), OUT / "00_OLVASD_EL.docx")
    save_doc(forrasjegyzek(lessons), FORRAS / "00_forrasjegyzek.docx")

    for L in lessons:
        n = L["n"]
        save_doc(teacher_doc(L), TANARI / f"4dk_o{n:02d}_tanari.docx")
        prs = build_ppt(L)
        TANARI.mkdir(parents=True, exist_ok=True)
        prs.save(TANARI / f"4dk_o{n:02d}.pptx")
        save_doc(student_doc(L), HALO / f"o{n:02d}" / f"4dk_o{n:02d}_gyakorlo.docx")
        if L.get("extra"):
            e = L["extra"]
            save_doc(
                extra_wordsearch(n, e["title"], e["words"], e["grid"]),
                HALO / f"o{n:02d}" / f"4dk_o{n:02d}_extra.docx",
            )

    print("OK", len(lessons), "óra")
    print("tanari", TANARI)
    print("halozat", HALO)


if __name__ == "__main__":
    main()
