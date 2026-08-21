"""Igényes, egységes 16:9 prezentáció — kevés szöveg, kártyák, nagy betű."""

from __future__ import annotations

from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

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
    blank_slide,
    content_slide,
    fill_shape,
    footer,
    header_bar,
    new_prs,
    rounded,
    set_box_text,
    tb,
    title_slide,
)


ACCENT = [TEAL, CORAL, GOLD, NAVY]


def build_ppt(L: dict):
    prs = new_prs()
    n = L["n"]
    title_slide(prs, n, L["topic"], L["title"], L.get("ppt_lead", L["goals"][0]), L["tk"])

    # célok
    s = content_slide(prs, n, f"{n}. óra  ·  {L['topic']}", "Ma ezt gyakoroljuk", "2")
    goals = L["goals"][:3]
    w = Inches(3.7)
    gap = Inches(0.28)
    left0 = Inches(0.55)
    for i, g in enumerate(goals):
        x = left0 + i * (w + gap)
        card = rounded(s, x, Inches(1.7), w, Inches(4.6), WHITE)
        card.line.color.rgb = SOFT
        num = rounded(s, x + Inches(0.25), Inches(1.95), Inches(0.7), Inches(0.7), ACCENT[i])
        set_box_text(num, [str(i + 1)], size=22, color=WHITE, align=PP_ALIGN.CENTER)
        tb(s, x + Inches(0.25), Inches(2.9), w - Inches(0.5), Inches(3.0), g, size=18, color=INK, bold=False)

    for spec in L.get("slides", []):
        kind = spec["kind"]
        if kind == "cards":
            _cards(prs, n, spec)
        elif kind == "two":
            _two(prs, n, spec)
        elif kind == "steps":
            _steps(prs, n, spec)
        elif kind == "idea":
            _idea(prs, n, spec)
        elif kind == "list":
            _list(prs, n, spec)

    # gyakorlat
    s = content_slide(prs, n, "Dolgozz a saját mappádban", "Most te jössz", str(3 + len(L.get("slides", [])) + 1))
    rounded(s, Inches(0.55), Inches(1.55), Inches(12.2), Inches(4.9), WHITE)
    tb(s, Inches(0.9), Inches(1.75), Inches(11.5), Inches(1.0), L.get("ppt_practice_title", "Gyakorló a hálózati meghajtón"), size=22, color=NAVY, bold=True)
    lines = L.get("ppt_practice", [
        "Másold a fájlt a [TANANYAG-MAPPA] mappából a [SAJÁT-MAPPA] mappádba.",
        "Írj a sárga mezőkbe.",
        f"Mentés: 4dk_o{n:02d}_vezeteknev_keresztnev.docx",
    ])
    y = Inches(2.85)
    for i, line in enumerate(lines, start=1):
        ball = rounded(s, Inches(0.95), y, Inches(0.48), Inches(0.48), TEAL)
        set_box_text(ball, [str(i)], size=16, color=WHITE, align=PP_ALIGN.CENTER)
        tb(s, Inches(1.6), y, Inches(10.6), Inches(0.7), line, size=18, color=INK)
        y += Inches(0.85)

    # források, ha vannak
    if L.get("links"):
        s = content_slide(prs, n, "Kész, működő feladatok", "Ha marad idő — kivetítőn", "online")
        tb(s, Inches(0.6), Inches(1.5), Inches(12), Inches(0.4), "Ezeket nem kell letölteni: a tanár megnyitja, a diák a gépen vagy a kivetítőn játszik.", size=14, color=MUTED)
        y = Inches(2.05)
        for i, (title, url) in enumerate(L["links"][:6]):
            rounded(s, Inches(0.55), y, Inches(12.2), Inches(0.72), WHITE)
            tb(s, Inches(0.8), y + Inches(0.08), Inches(12), Inches(0.28), title, size=16, color=NAVY, bold=True)
            tb(s, Inches(0.8), y + Inches(0.34), Inches(12), Inches(0.28), url, size=12, color=TEAL)
            y += Inches(0.8)

    # zárás
    s = content_slide(prs, n, "3 mondat, amit vidd magaddal", "Összefoglalás", "zárás")
    takes = L.get("takeaways", L["goals"][:3])
    for i, t in enumerate(takes[:3]):
        y = Inches(1.55) + i * Inches(1.55)
        bar = fill_shape(s, Inches(0.55), y, Inches(0.16), Inches(1.35), ACCENT[i])
        rounded(s, Inches(0.85), y, Inches(11.9), Inches(1.35), WHITE)
        tb(s, Inches(1.15), y + Inches(0.35), Inches(11.3), Inches(0.7), t, size=20, color=INK)

    return prs


def _cards(prs, n, spec):
    items = spec["items"]
    s = content_slide(prs, n, spec.get("kicker", ""), spec["title"], spec.get("page", ""))
    cols = min(3, len(items))
    w = Inches(12.1 / cols - 0.15)
    for i, (head, body) in enumerate(items[:3]):
        x = Inches(0.55) + i * (w + Inches(0.22))
        rounded(s, x, Inches(1.6), w, Inches(5.2), WHITE)
        fill_shape(s, x, Inches(1.6), w, Inches(0.12), ACCENT[i % 4])
        tb(s, x + Inches(0.28), Inches(1.95), w - Inches(0.5), Inches(1.1), head, size=20, color=NAVY, bold=True)
        tb(s, x + Inches(0.28), Inches(3.15), w - Inches(0.5), Inches(3.3), body, size=16, color=INK)


def _two(prs, n, spec):
    s = content_slide(prs, n, spec.get("kicker", ""), spec["title"], spec.get("page", ""))
    left, right = spec["left"], spec["right"]
    for x, col, color in ((Inches(0.55), left, TEAL), (Inches(6.85), right, CORAL)):
        rounded(s, x, Inches(1.55), Inches(5.95), Inches(5.3), WHITE)
        fill_shape(s, x, Inches(1.55), Inches(5.95), Inches(0.7), color)
        tb(s, x + Inches(0.3), Inches(1.62), Inches(5.4), Inches(0.55), col[0], size=20, color=WHITE, bold=True)
        tb(s, x + Inches(0.35), Inches(2.5), Inches(5.3), Inches(4.0), col[1], size=18, color=INK)


def _steps(prs, n, spec):
    s = content_slide(prs, n, spec.get("kicker", "Lépésről lépésre"), spec["title"], spec.get("page", ""))
    steps = spec["steps"]
    for i, step in enumerate(steps[:5]):
        y = Inches(1.5) + i * Inches(1.05)
        ball = rounded(s, Inches(0.55), y + Inches(0.12), Inches(0.62), Inches(0.62), TEAL if i % 2 == 0 else CORAL)
        set_box_text(ball, [str(i + 1)], size=18, color=WHITE, align=PP_ALIGN.CENTER)
        rounded(s, Inches(1.4), y, Inches(11.35), Inches(0.9), WHITE)
        tb(s, Inches(1.7), y + Inches(0.22), Inches(10.8), Inches(0.5), step, size=18, color=INK)


def _idea(prs, n, spec):
    s = content_slide(prs, n, spec.get("kicker", ""), spec["title"], spec.get("page", ""))
    rounded(s, Inches(1.1), Inches(2.2), Inches(11.1), Inches(3.6), NAVY)
    tb(s, Inches(1.5), Inches(2.7), Inches(10.3), Inches(2.6), spec["text"], size=26, color=WHITE, align=PP_ALIGN.CENTER)


def _list(prs, n, spec):
    s = content_slide(prs, n, spec.get("kicker", ""), spec["title"], spec.get("page", ""))
    items = spec["items"]
    for i, item in enumerate(items[:6]):
        y = Inches(1.55) + i * Inches(0.85)
        rounded(s, Inches(0.55), y, Inches(12.2), Inches(0.72), WHITE)
        fill_shape(s, Inches(0.55), y, Inches(0.14), Inches(0.72), ACCENT[i % 4])
        tb(s, Inches(1.0), y + Inches(0.16), Inches(11.4), Inches(0.45), item, size=18, color=INK)
