-- The 8 most frequent causes (agents) of accidents, with % commuting and deaths.
SELECT agent,
       COUNT(*) AS reports,
       ROUND(100.0 * SUM(accident_type = 'Commuting') / COUNT(*), 0) AS pct_commuting,
       SUM(death) AS deaths
FROM cat
GROUP BY agent
ORDER BY reports DESC
LIMIT 8;
