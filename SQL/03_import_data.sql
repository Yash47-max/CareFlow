SHOW SESSION VARIABLES LIKE 'local_infile';


USE careflow_db; -- Select our CareFlow database



-- WARNING: This import appends records to ed_visits.
-- Ensure the table is empty before running this script.
-- Repeated imports may create duplicate records.

-- Replace this with the full local path to careflow_curated.csv
LOAD DATA LOCAL INFILE 'REPLACE_WITH_LOCAL_CSV_PATH'
INTO TABLE ed_visits
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 LINES
(
    @VMONTH, @VDAYR, @REGION, @REGION_NAME,
    @ARRTIME, @ARRIVAL_HOUR, @WAITTIME, @LOV,
    @IMMEDR, @TRIAGE_CATEGORY, @ADMITHOS, @PATWT,
    @ADISP, @DISCHARGE_DESTINATION, @BOARDED
)
SET
    VMONTH = NULLIF(@VMONTH, ''),
    VDAYR = NULLIF(@VDAYR, ''),
    REGION = NULLIF(@REGION, ''),
    REGION_NAME = NULLIF(@REGION_NAME, ''),
    ARRTIME = NULLIF(@ARRTIME, ''),
    ARRIVAL_HOUR = NULLIF(@ARRIVAL_HOUR, ''),
    WAITTIME = NULLIF(@WAITTIME, ''),
    LOV = NULLIF(@LOV, ''),
    IMMEDR = NULLIF(@IMMEDR, ''),
    TRIAGE_CATEGORY = NULLIF(@TRIAGE_CATEGORY, ''),
    ADMITHOS = NULLIF(@ADMITHOS, ''),
    PATWT = NULLIF(@PATWT, ''),
    ADISP = NULLIF(@ADISP, ''),
    DISCHARGE_DESTINATION = NULLIF(@DISCHARGE_DESTINATION, ''),
    BOARDED = NULLIF(TRIM(@BOARDED), '');
    
    SHOW WARNINGS LIMIT 20;
SELECT COUNT(*) AS total_records
FROM ed_visits;