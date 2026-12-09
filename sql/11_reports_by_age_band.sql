-- Reports, share of reports, % commuting and % fatal by age band.
-- The CTE (WITH ...) first builds a small table of counts by age band, then the shares are calculated from it.
WITH age_counts AS (
    SELECT age_band,
           COUNT(*)  AS reports,
           SUM(death) AS deaths,
           SUM(accident_type = 'Commuting') AS commuting
    FROM cat
    WHERE age_band <> 'unknown'
    GROUP BY age_band
)
SELECT age_band, reports,
       ROUND(100.0 * reports / SUM(reports) OVER (), 1) AS pct_of_reports,
       ROUND(100.0 * commuting / reports, 1)           AS pct_commuting,
       ROUND(100.0 * deaths / reports, 2)              AS pct_fatal
FROM age_counts
ORDER BY age_band;
