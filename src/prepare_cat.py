"""Build a clean, de-identified table of 2025 work-accident reports (CAT) from the INSS open data.

Source: dados.gov.br, "Comunicações de Acidente de Trabalho - CAT - Plano de Dados Abertos Jun/2023 a dez/2027" (INSS).
Download the monthly files D.SDA.PDA.005.CAT.2025MM (CSV inside each ZIP) into one folder, then run:

    python src/prepare_cat.py path/to/folder_with_csvs

Outputs (data/processed/):
    cat_2025.csv.gz        one row per report, duplicates removed, without employer ID, municipality or birth date
    cat_file_summary.csv   rows per source file and emission month (used in the data-quality section)

Privacy: the raw files include the employer's CNPJ, the municipality and the worker's birth date. These are not needed
for the analysis, so the employer ID and municipality are dropped and the birth date is replaced by an age band.
"""
import sys
from pathlib import Path

import pandas as pd

COLUMNS = [
    "agent", "accident_date", "cbo_code", "occupation", "icd_code", "icd", "cnae_code", "sector",
    "issuer", "benefit_type", "insured_category", "death", "employer_municipality", "injury_nature",
    "registration_origin", "body_part", "sex", "accident_type", "accident_state", "employer_state",
    "leave_date", "benefit_decision_date", "accident_date_2", "birth_date", "issue_date",
    "employer_id_type", "employer_id",
]
KEEP = [
    "accident_date", "issue_date", "issue_month", "source_file", "accident_type", "death", "sex", "age_band",
    "employer_state", "accident_state", "cnae_code", "sector", "cbo_code", "occupation", "icd_code",
    "body_part", "agent", "injury_nature", "issuer",
]
TYPE_EN = {"Típico": "Typical (at work)", "Trajeto": "Commuting", "Doença": "Occupational disease"}


def read_month(path: Path) -> pd.DataFrame:
    d = pd.read_csv(path, sep=";", encoding="latin1", dtype=str, header=None, skiprows=1)
    assert d.shape[1] == len(COLUMNS), (path, d.shape)
    d.columns = COLUMNS
    d = d.apply(lambda s: s.str.strip())
    d["source_file"] = path.stem[-6:]
    return d


def main(folder: Path, out_dir: Path) -> None:
    raw = pd.concat([read_month(p) for p in sorted(folder.glob("D.SDA.PDA.005.CAT.2025*.csv"))], ignore_index=True)
    raw["issue_date"] = pd.to_datetime(raw.issue_date, format="%d/%m/%Y", errors="coerce")
    raw["issue_month"] = raw.issue_date.dt.strftime("%Y-%m")

    summary = raw.groupby(["source_file", "issue_month"]).size().rename("rows").reset_index()

    # Exact duplicates appear because some monthly files overlap (e.g. the June file also contains August reports).
    content_cols = [c for c in raw.columns if c != "source_file"]
    clean = raw.drop_duplicates(subset=content_cols, keep="first").copy()
    print(f"{len(raw)} rows read, {len(raw) - len(clean)} exact duplicates removed, {len(clean)} kept")

    clean["accident_date"] = pd.to_datetime(clean.accident_date, format="%d/%m/%Y", errors="coerce")
    birth = pd.to_datetime(clean.birth_date, format="%d/%m/%Y", errors="coerce")
    age = (clean.accident_date - birth).dt.days / 365.25
    clean["age_band"] = pd.cut(age, [14, 25, 35, 45, 55, 65, 100], right=False,
                               labels=["14-24", "25-34", "35-44", "45-54", "55-64", "65+"]).astype(str)
    clean.loc[age.isna(), "age_band"] = "unknown"
    clean["accident_type"] = clean.accident_type.map(TYPE_EN)
    clean["death"] = clean.death.map({"Sim": 1, "Não": 0})
    clean["sex"] = clean.sex.map({"Masculino": "Male", "Feminino": "Female"}).fillna("Not informed")
    assert clean.accident_type.notna().all() and clean.death.notna().all()

    out_dir.mkdir(parents=True, exist_ok=True)
    clean[KEEP].to_csv(out_dir / "cat_2025.csv.gz", index=False, compression="gzip")
    summary.to_csv(out_dir / "cat_file_summary.csv", index=False)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(__file__).resolve().parents[1] / "data" / "processed")
