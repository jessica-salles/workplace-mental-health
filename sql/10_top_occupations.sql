-- The 8 occupations with the most reports, excluding unclassified occupations.
SELECT occupation, COUNT(*) AS reports
FROM cat
WHERE occupation <> '{ñ class}'
GROUP BY occupation
ORDER BY reports DESC
LIMIT 8;
