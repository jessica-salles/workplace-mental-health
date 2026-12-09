# Mental health and safety at work: sick leave, employee attrition and accident reports

**A learning project in people analytics**

> This project is for learning purposes. It has three parts: official Brazilian data on sick leave for mental disorders, as context; a model of employee attrition (employees leaving the company) built on the **IBM HR Analytics dataset, which is fictional**; and a SQL analysis of half a million public work-accident reports. The analysis shows associations, **not causes**, and the model is a method demonstration, **not a tool to judge individuals**.

## Why this topic

Since May 2026, Brazil's updated occupational safety norm (NR-1) requires companies to identify and manage psychosocial risks, such as excessive demands, lack of support and poor relationships at work. That raises a practical question: which signals in the data a company already has point to teams at risk, and where should it act first?

## Part 1: Brazil, 2021–2025

**Data:** tables from the Brazilian Ministry of Social Security report *Informe de Previdência Social* (July 2025). I extracted them from the PDF with a script that checks every table against the published totals ([`src/extract_previdencia_tables.py`](src/extract_previdencia_tables.py)).

- **Growth:** benefits for mental and behavioral disorders **tripled**, from 188 thousand (2021) to 560 thousand (2025). Their share of all disability benefits rose from 9% to 13%.
- **Diagnoses:** anxiety and depressive episodes account for about half of these sick-leave benefits.
- **Who:** women receive 63% of them, and most go to people aged 30–54.
- **Data quality:** 87% of the records have no economic sector, so conclusions by sector are very limited. The age table also adds up to about 12 thousand more than the report's total.

## Part 2: a company case (**fictional data**)

The dataset covers 1,470 employees, and 16% of them left. Some survey variables are loosely similar to psychosocial risk dimensions: overtime, work-life balance, environment, relationship and job satisfaction, and job involvement.

- **Overtime:** employees working overtime left about three times as often (31% vs 10%).
- **Why accuracy misleads:** a "nobody leaves" model is 84% accurate and finds no one. That is why I use ROC AUC, recall and a gains chart.
- **Logistic regression:** ROC AUC of 0.77 with only the six survey-type variables, and 0.81 with all variables.
- **Gains chart:** contacting the 20% of employees with the highest predicted risk would reach about 58% of those who left (test set).
- **Cost estimate (stated assumptions):** with a replacement cost of 20% of annual salary and a program that keeps 20% of the leavers it reaches, the company could spend up to about 810 (**fictional** currency units) per person contacted and still break even. Cautious and optimistic scenarios are shown side by side.

![Attrition rate by factor](reports/figures/attrition_by_factor.png)

## Part 3: work-accident reports, 2025 (SQL)

**Data:** the 12 monthly open-data files of work-accident reports (CAT) published by INSS for 2025, joined and cleaned by [`src/prepare_cat.py`](src/prepare_cat.py), which also removes the employer ID, municipality and birth date. The analysis runs in SQLite with `GROUP BY`, a CTE and window functions ([`notebooks/02_work_accidents.ipynb`](notebooks/02_work_accidents.ipynb)). Each query is saved as its own file in [`sql/`](sql/), which the notebook reads and runs.

- **Data quality first:** the monthly files overlap (about 73 thousand exact duplicates removed), some months are clearly incomplete, and the accident-state column is scrambled (it never matches the employer state). Because totals are unreliable, I analyse **proportions** and check that they are stable across files.
- **Commuting is deadlier:** commuting accidents are a quarter of reports but more than twice as often fatal as accidents at work (0.83% vs 0.32%). Road vehicles, motorcycles and roads account for about 64% of reported deaths.
- **Who:** hospitals lead the reports by volume; production-line feeders and nursing technicians are the top occupations. The share of fatal reports rises with age.
- **Mental health is almost invisible here:** only about 0.9% of accident reports carry a mental-disorder diagnosis, compared with about 560 thousand mental-disorder sick-leave benefits in Part 1.
- **What the data cannot show:** the time of the accident and hours worked before it are not in the public files, so questions about fatigue cannot be answered.

![Reports by economic activity](reports/figures/cat_top_sectors.png)

## What I learned

- **Extracting data from a PDF** and validating it against published totals.
- **Data quality judgment:** when a field is mostly missing, say so before drawing conclusions.
- **Classification with imbalanced classes:** accuracy versus ROC AUC, recall and gains.
- **SQL on a large, messy public dataset:** checking how files fit together before counting anything.
- **Speaking the business language:** turning a model's ranking into a cost estimate with explicit assumptions and scenarios.
- **Responsible people analytics:** use models to find conditions and teams that need support, never to label individuals, and protect personal data (LGPD).

## Limitations

- **Part 1** uses aggregated tables without the number of workers per group, so no rates by sector or state.
- **Part 2** uses **fictional** data with only approximate psychosocial variables, at one point in time.
- **Part 3** covers only formal, reported accidents, and gives counts and shares, not rates.

## How to run it

```bash
pip install -r requirements.txt
# optional: rebuild the accident table from the INSS monthly CSVs (not included, about 300 MB)
python src/prepare_cat.py path/to/folder_with_csvs
cd notebooks
jupyter notebook   # 01_mental_health_and_attrition.ipynb, 02_work_accidents.ipynb
```

The IBM dataset is read directly from its public GitHub repository. The cleaned accident table is included in `data/processed/`.

## Tools

Python · pandas · SQL (SQLite) · scikit-learn · matplotlib · seaborn · Jupyter

## Sources

- Ministério da Previdência Social (2025). *Informe de Previdência Social*, vol. 37, n. 7. https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/informes-de-previdencia-social/2025/informe-julho-2025.pdf
- IBM HR Analytics Employee Attrition dataset (fictional), via https://github.com/IBM/employee-attrition-aif360
- Barbosa-Branco, A., Bültmann, U., & Steenstra, I. (2012). Sickness benefit claims due to mental disorders in Brazil. *Cad Saúde Pública*, 28(10), 1854–1866. https://doi.org/10.1590/s0102-311x2012001000005
- Silva-Junior, J. S., & Fischer, F. M. (2014). Long-term sickness absence due to mental disorders is associated with individual features and psychosocial work conditions. *PLoS One*, 9(12), e115885. https://doi.org/10.1371/journal.pone.0115885
- Instituto Nacional do Seguro Social (INSS). *Comunicações de Acidente de Trabalho – CAT – Plano de Dados Abertos Jun/2023 a dez/2027*, monthly files for 2025, dados.gov.br.
- Health and Safety Executive (2026). *Occupational Stress Consultation and Research: Project OSCAR* (RR1232). https://www.hse.gov.uk/research/rrhtm/rr1232.htm
- Boushey, H., & Glynn, S. J. (2012). *There are significant business costs to replacing employees*. Center for American Progress. https://www.americanprogress.org/article/there-are-significant-business-costs-to-replacing-employees/
- Ministério do Trabalho e Emprego. NR-1, chapter 1.5 (Portaria MTE nº 1.419/2024), in force since 26 May 2026.
