-- Reports, share of reports and % fatal by sex.
SELECT sex, COUNT(*) AS reports,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_reports,
       ROUND(100.0 * AVG(death), 2) AS pct_fatal
FROM cat
WHERE sex <> 'Not informed'
GROUP BY sex;
