-- The 6 causes (agents) with the most deaths and their share of all deaths.
SELECT agent, SUM(death) AS deaths,
       ROUND(100.0 * SUM(death) / (SELECT SUM(death) FROM cat), 1) AS pct_of_all_deaths
FROM cat
GROUP BY agent
ORDER BY deaths DESC
LIMIT 6;
