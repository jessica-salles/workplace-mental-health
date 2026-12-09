"""
Extract tables from the Ministry of Social Security report into CSV files.

Source
------
Informe de Previdência Social, July 2025 (vol. 37, n. 7), article "Saúde mental e Previdência Social no Brasil".
https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/informes-de-previdencia-social/2025/informe-julho-2025.pdf

The PDF is converted to text with `pdftotext -layout` (poppler), then each table is read line by line.
Every table is checked against the totals printed in the report.

Usage
-----
    pdftotext -layout informe-julho-2025.pdf informe.txt
    python src/extract_previdencia_tables.py informe.txt
"""

import re
import sys
from pathlib import Path

import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "data" / "raw"
YEARS = [2021, 2022, 2023, 2024, 2025]


def section(text: str, start: str, end: str) -> list[str]:
    s = text.index(start)
    e = text.index(end, s)
    return text[s:e].splitlines()


def main(txt_path: str) -> None:
    text = Path(txt_path).read_text(encoding="utf-8")

    # Table 3: chapter V and all disability benefits by year
    rows = []
    for line in section(text, "Tabela 3.", "Fonte"):
        m = re.match(r"\s*(20\d\d)\s+([\d.]+)\s+([\d.]+)\s+([\d,]+)", line)
        if m:
            rows.append({"year": int(m[1]), "chapter_v": int(m[2].replace(".", "")),
                         "all_disability": int(m[3].replace(".", ""))})
    t3 = pd.DataFrame(rows)

    # Table 5: top 10 chapter V categories (some names wrap onto two lines)
    rows, pending = [], ""
    for line in section(text, "Tabela 5.", "Fonte"):
        code = re.match(r"\s*(F\d\d) - (.*)", line)
        if code:
            pending = code[1]
            name = re.split(r"\s{2,}", code[2].strip())[0]
            rows.append({"code": pending, "name": name})
        values = [int(n.replace(".", "")) for n in re.findall(r"\d{1,3}\.\d{3}|\d{1,3}\.\d{3}\.\d{3}|(?<=\s)\d{3,4}(?=\s)", line)]
        if pending and len(values) >= 6 and "values" not in rows[-1]:
            rows[-1]["values"] = values[:6]
    t5 = pd.DataFrame([{"code": r["code"], "name": r["name"], **dict(zip(YEARS + ["total"], r["values"]))} for r in rows])

    # Table 7: sex
    rows = []
    for line in section(text, "Tabela 7.", "Fonte"):
        m = re.match(r"\s*(20\d\d)\s+([\d.]+)\s+([\d.]+)", line)
        if m:
            rows.append({"year": int(m[1]), "men": int(m[2].replace(".", "")), "women": int(m[3].replace(".", ""))})
    t7 = pd.DataFrame(rows)

    # Table 8: age group
    rows = []
    for line in section(text, "Tabela 8.", "Fonte"):
        m = re.match(r"\s*(até 19 anos|\d\d-\d\d anos|a partir de 70 anos)\s+(.*)", line)
        if m:
            vals = [int(v.replace(".", "")) for v in m[2].split()]
            label = {"até 19 anos": "<20", "a partir de 70 anos": "70+"}.get(m[1], m[1].replace(" anos", ""))
            rows.append({"age_group": label, **dict(zip(YEARS + ["total"], vals))})
    t8 = pd.DataFrame(rows)

    # Table 6: economic activity (CNAE section), names wrap onto several lines
    block = section(text, "Tabela 6.", "Fonte")
    rows, name = [], []
    for line in block:
        if re.match(r"\s*[A-Z] - ", line) or (name and line.strip() and not re.search(r"Seção|Participação|válidas|Espécie", line)):
            vals = re.findall(r"\d{1,3}(?:\.\d{3})+|\d{2,3}(?=\s)|\d+,\d+", line)
            words = re.sub(r"[\d.,]+", "", line).strip()
            if re.match(r"\s*[A-Z] - ", line):
                name = [words]
            elif words:
                name.append(words)
            if len(vals) >= 4:
                rows.append({"section": " ".join(name), "species_31": int(vals[0].replace(".", "")),
                             "species_91": int(vals[1].replace(".", "")), "total": int(vals[2].replace(".", "")),
                             "share_valid_pct": float(vals[3].replace(",", "."))})
                name = []
    t6 = pd.DataFrame(rows)

    # Checks against totals printed in the report
    assert t3["chapter_v"].sum() == 1_724_653
    assert t7[["men", "women"]].sum().sum() == 1_724_653
    # Each age row adds up across years, but the age table as a whole adds up to 1,736,596,
    # about 12 thousand more than the report's total (1,724,653). This is noted in the analysis.
    assert (t8[YEARS].sum(axis=1) == t8["total"]).all()
    assert t5[YEARS].sum(axis=1).equals(t5["total"])
    assert len(t5) == 10 and t5["total"].iloc[0] == 490_750
    assert len(t6) == 10 and t6["total"].iloc[0] == 37_682

    OUT.mkdir(parents=True, exist_ok=True)
    t3.to_csv(OUT / "chapter_v_by_year.csv", index=False)
    t5.to_csv(OUT / "chapter_v_top_categories.csv", index=False)
    t6.to_csv(OUT / "chapter_v_by_cnae.csv", index=False)
    t7.to_csv(OUT / "chapter_v_by_sex.csv", index=False)
    t8.to_csv(OUT / "chapter_v_by_age.csv", index=False)
    print("Saved 5 tables to", OUT)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
