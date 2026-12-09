-- Data check: the five most frequent values in the accident-state column.
SELECT accident_state AS state, COUNT(*) AS n
FROM cat
GROUP BY accident_state
ORDER BY n DESC
LIMIT 5;
