# Data

## raw/

These CSV files are tables extracted from the *Informe de Previdência Social*, July 2025 (Ministério da Previdência Social), by `src/extract_previdencia_tables.py`. The extracted values were checked against the totals printed in the report.

| File | Report table | Content |
|---|---|---|
| `chapter_v_by_year.csv` | Table 3 | Benefits for ICD-10 chapter V (mental and behavioral disorders) and all disability benefits, 2021–2025 |
| `chapter_v_top_categories.csv` | Table 5 | Top 10 chapter V categories (F41, F32, ...), by year |
| `chapter_v_by_cnae.csv` | Table 6 | Benefits by economic sector (CNAE 2.0 section). Only records with a valid sector are included; 87% of records were "unknown". |
| `chapter_v_by_sex.csv` | Table 7 | Benefits by sex, by year |
| `chapter_v_by_age.csv` | Table 8 | Benefits by age group, by year. The table adds up to 1,736,596, which is about 12 thousand more than the report's total of 1,724,653. |

## IBM HR Analytics dataset

The notebook reads this fictional dataset directly from https://github.com/IBM/employee-attrition-aif360 (`data/emp_attrition.csv`). It has 1,470 employees and 35 columns, and it was created by IBM data scientists for teaching.

## Work-accident reports (Part 3)
- `processed/cat_2025.csv.gz`: 506,280 CAT reports from the INSS 2025 monthly open-data files, after removing exact duplicates. Employer ID (CNPJ), municipality and birth date were removed; age is kept only as a band.
- `processed/cat_file_summary.csv`: rows per source file and issue month, before removing duplicates.
- The raw monthly CSVs (about 300 MB) are not included. Download them from dados.gov.br ("Comunicações de Acidente de Trabalho – CAT – Plano de Dados Abertos Jun/2023 a dez/2027") and run `python src/prepare_cat.py <folder>`.
