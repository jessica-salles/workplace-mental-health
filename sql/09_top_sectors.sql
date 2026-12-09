-- The 10 economic activities (CNAE) with the most reports, excluding reports with no sector.
SELECT cnae_code, sector, COUNT(*) AS reports,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM cat WHERE cnae_code <> 0), 1) AS pct_known_sector
FROM cat
WHERE cnae_code <> 0
GROUP BY cnae_code, sector
ORDER BY reports DESC
LIMIT 10;
