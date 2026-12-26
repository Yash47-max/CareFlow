Use careflow_db;
describe ed_visits;

SELECT COUNT(*) AS existing_records
FROM ed_visits;

USE careflow_db;

CREATE TABLE ed_visits_etl LIKE ed_visits;
SELECT COUNT(*) AS etl_records
FROM ed_visits_etl;

USE careflow_db;

SHOW TABLE STATUS
WHERE Name IN ('ed_visits', 'ed_visits_etl');

SELECT
    (SELECT COUNT(*) FROM ed_visits) AS original_records,
    (SELECT COUNT(*) FROM ed_visits_etl) AS etl_records;
    
USE careflow_db;

SELECT COUNT(*) AS etl_records
FROM ed_visits_etl;