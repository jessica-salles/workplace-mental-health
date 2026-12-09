-- Data check: are the shares (commuting, women, hospitals) stable across the monthly files?
-- In SQLite a condition such as (sex = 'Female') is 1 or 0, so SUM counts the rows where it is true.
SELECT source_file,
       COUNT(*) AS reports,
       ROUND(100.0 * SUM(accident_type = 'Commuting') / COUNT(*), 1) AS pct_commuting,
       ROUND(100.0 * SUM(sex = 'Female') / COUNT(*), 1) AS pct_female,
       ROUND(100.0 * SUM(cnae_code = 8610) / COUNT(*), 1) AS pct_hospitals
FROM cat
GROUP BY source_file
HAVING COUNT(*) > 1000
ORDER BY source_file;
