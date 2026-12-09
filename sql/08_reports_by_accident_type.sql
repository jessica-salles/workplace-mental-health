-- Reports, share of all reports, deaths and % fatal by accident type.
-- SUM(COUNT(*)) OVER () is a window function: the total of all groups, so each row can show its share.
SELECT accident_type,
       COUNT(*)                                       AS reports,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_reports,
       SUM(death)                                     AS deaths,
       ROUND(100.0 * AVG(death), 2)                   AS pct_fatal
FROM cat
GROUP BY accident_type
ORDER BY reports DESC;
