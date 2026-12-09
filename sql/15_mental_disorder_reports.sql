-- Reports with a mental-disorder diagnosis (ICD-10 chapter F) and how many were recorded as occupational disease.
SELECT COUNT(*) AS reports_with_icd_F,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM cat), 2) AS pct_of_all_reports,
       SUM(accident_type = 'Occupational disease') AS as_occupational_disease
FROM cat
WHERE icd_code LIKE 'F%';
