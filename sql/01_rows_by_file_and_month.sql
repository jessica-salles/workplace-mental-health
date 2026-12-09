-- Data check: how many rows each monthly file holds, split by the month the report was issued.
-- Table: files (source_file, issue_month, rows)
SELECT source_file, issue_month, rows
FROM files
WHERE rows > 100
ORDER BY source_file, issue_month;
