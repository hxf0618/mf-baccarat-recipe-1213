import os

TEXT = """Ruby Air — an original inspired-by home blend (not the commercial formula), 10 ml at ~18%.
Materials (perfumer's alcohol, pipettes, amber spray bottle): ambroxan 10%, amberwood accord, saffron accord, jasmine absolute 10%, fir balsam, Atlas cedar, ethyl maltol 10% (sugar-cane sweetness), oakmoss and ambergris accords.
Concentrate, by drops (~20 drops = 1 ml): ambroxan 40, amberwood 24, saffron 10, jasmine 8, ethyl maltol 8, fir balsam 4, cedar 4, ambergris accord 3, oakmoss 1. Add base first, then heart, saffron/jasmine last; swirl, rest 48 h.
Dilute: 1.8 ml concentrate + 8.2 ml perfumer's alcohol. Macerate sealed, dark and cool, 3 weeks, shaking gently twice a week; the saffron blaze softens and the amber turns glassy-sweet. If harsh, add 2 drops ethyl maltol; if flat, 2 drops saffron.
Wear: 2 sprays max (neck/chest) — it projects hard and lasts 8+ hours; don't rub. Store upright away from heat/light; use within a year. Patch-test first; keep off broken skin."""

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
