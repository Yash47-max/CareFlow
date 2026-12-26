Use careflow_db;

Select
	Count(*) as total_records,
    Count(Distinct visit_record_id) as unique_record_ids,
    COUNT(WAITTIME) AS valid_wait_times,
    COUNT(LOV) AS valid_length_of_visits,
    COUNT(PATWT) AS valid_survey_weights
FROM ed_visits;

SELECT
    COUNT(*) AS total_records,
    SUM(VMONTH IS NULL) AS missing_month,
    SUM(ARRIVAL_HOUR IS NULL) AS missing_arrival_hour,
    SUM(WAITTIME IS NULL) AS missing_waittime,
    SUM(LOV IS NULL) AS missing_lov,
    SUM(BOARDED IS NULL) AS missing_boarded,
    SUM(ADMITHOS IS NULL) AS missing_admission_status,
    SUM(ADISP IS NULL) AS missing_discharge
FROM ed_visits;

SELECT
    COUNT(BOARDED) AS valid_boarded_records,
    MIN(BOARDED) AS minimum_boarded,
    MAX(BOARDED) AS maximum_boarded
FROM ed_visits;

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT visit_record_id) AS unique_ids,
    COUNT(*) - COUNT(DISTINCT visit_record_id) AS duplicate_ids
FROM ed_visits;
