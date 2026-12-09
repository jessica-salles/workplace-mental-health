-- Data check: the five most frequent values in the employer-state column.
SELECT employer_state AS state, COUNT(*) AS n
FROM cat
GROUP BY employer_state
ORDER BY n DESC
LIMIT 5;
