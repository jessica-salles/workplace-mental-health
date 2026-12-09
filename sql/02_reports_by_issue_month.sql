-- Data check: number of reports per issue month after removing exact duplicates.
SELECT issue_month, COUNT(*) AS reports_after_removing_duplicates
FROM cat
GROUP BY issue_month
ORDER BY issue_month;
