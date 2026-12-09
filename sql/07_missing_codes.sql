-- Data check: % of reports with a missing occupation, sector or employer state.
SELECT ROUND(100.0 * AVG(occupation = '{ñ class}'), 1) AS pct_missing_occupation,
       ROUND(100.0 * AVG(cnae_code = 0), 1)            AS pct_missing_sector,
       ROUND(100.0 * AVG(employer_state = 'Zerado'), 1) AS pct_missing_state
FROM cat;
