-- Data check: % of reports where the accident state and the employer state agree.
SELECT ROUND(100.0 * AVG(accident_state = employer_state), 1) AS pct_same_state
FROM cat;
