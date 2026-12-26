USE careflow_db;

CREATE OR REPLACE VIEW vw_patient_flow_kpis AS

SELECT
    COUNT(*) AS total_ed_records,

    SUM(ADMITHOS = 1) AS admitted_patients,

    ROUND(
        SUM(ADMITHOS = 1) * 100.0 / COUNT(*),
        2
    ) AS admission_rate_percentage,

    COUNT(WAITTIME) AS valid_wait_records,

    ROUND(AVG(WAITTIME), 2) AS avg_wait_minutes,

    COUNT(LOV) AS valid_visit_records,

    ROUND(AVG(LOV), 2) AS avg_visit_minutes,

    COUNT(BOARDED) AS valid_boarding_records,

    ROUND(AVG(BOARDED), 2) AS avg_boarding_minutes

FROM ed_visits;

SELECT *
FROM vw_patient_flow_kpis;

CREATE OR REPLACE VIEW vw_patient_arrivals_by_hour AS

SELECT
    ARRIVAL_HOUR,
    COUNT(*) AS total_arrivals,
    ROUND(AVG(PATWT), 2) AS avg_survey_weight
FROM ed_visits
WHERE ARRIVAL_HOUR IS NOT NULL
GROUP BY ARRIVAL_HOUR;

SELECT *
FROM vw_patient_arrivals_by_hour
ORDER BY ARRIVAL_HOUR;

CREATE OR REPLACE VIEW vw_patient_arrivals_by_day AS

SELECT
    VDAYR AS day_code,

    CASE VDAYR
        WHEN 1 THEN 'Sunday'
        WHEN 2 THEN 'Monday'
        WHEN 3 THEN 'Tuesday'
        WHEN 4 THEN 'Wednesday'
        WHEN 5 THEN 'Thursday'
        WHEN 6 THEN 'Friday'
        WHEN 7 THEN 'Saturday'
    END AS day_name,

    COUNT(*) AS total_arrivals,

    ROUND(AVG(PATWT), 2) AS avg_survey_weight

FROM ed_visits
GROUP BY VDAYR;

SELECT *
FROM vw_patient_arrivals_by_day
ORDER BY day_code;

CREATE OR REPLACE VIEW vw_patient_arrivals_by_month AS
SELECT
    VMONTH AS month_number,
    MONTHNAME(
        STR_TO_DATE(
            CONCAT('2022-', LPAD(VMONTH, 2, '0'), '-01'),
            '%Y-%m-%d'
        )
    ) AS month_name,
    COUNT(*) AS total_arrivals,
    ROUND(AVG(PATWT), 2) AS avg_survey_weight
FROM ed_visits
GROUP BY VMONTH;
SELECT *
FROM vw_patient_arrivals_by_month
ORDER BY month_number;

CREATE OR REPLACE VIEW vw_wait_time_by_triage AS
SELECT
    TRIAGE_CATEGORY,
    COUNT(WAITTIME) AS valid_wait_records,
    ROUND(AVG(WAITTIME), 2) AS avg_wait_minutes,
    ROUND(MIN(WAITTIME), 2) AS min_wait_minutes,
    ROUND(MAX(WAITTIME), 2) AS max_wait_minutes
FROM ed_visits
WHERE WAITTIME IS NOT NULL
GROUP BY TRIAGE_CATEGORY;

SELECT *
FROM vw_wait_time_by_triage
ORDER BY avg_wait_minutes DESC;

CREATE OR REPLACE VIEW vw_admission_by_triage AS
SELECT
    TRIAGE_CATEGORY,
    COUNT(*) AS total_patients,
    SUM(ADMITHOS = 1) AS admitted_patients,
    ROUND(
        SUM(ADMITHOS = 1) * 100.0 / COUNT(*),
        2
    ) AS admission_rate_percentage
FROM ed_visits
WHERE TRIAGE_CATEGORY IN (
    'Immediate',
    'Emergent',
    'Urgent',
    'Semi-Urgent',
    'Nonurgent'
)
GROUP BY TRIAGE_CATEGORY;

SELECT *
FROM vw_admission_by_triage
ORDER BY admission_rate_percentage DESC;

CREATE OR REPLACE VIEW vw_visit_length_by_admission AS
SELECT
    CASE
        WHEN ADMITHOS = 1 THEN 'Admitted'
        ELSE 'Not Admitted'
    END AS admission_status,
    COUNT(LOV) AS valid_visit_records,
    ROUND(AVG(LOV), 2) AS avg_visit_minutes,
    ROUND(MIN(LOV), 2) AS min_visit_minutes,
    ROUND(MAX(LOV), 2) AS max_visit_minutes
FROM ed_visits
WHERE LOV IS NOT NULL
GROUP BY ADMITHOS;

SELECT *
FROM vw_visit_length_by_admission;


CREATE OR REPLACE VIEW vw_admission_by_day AS
SELECT
    VDAYR AS day_code,
    CASE VDAYR
        WHEN 1 THEN 'Sunday'
        WHEN 2 THEN 'Monday'
        WHEN 3 THEN 'Tuesday'
        WHEN 4 THEN 'Wednesday'
        WHEN 5 THEN 'Thursday'
        WHEN 6 THEN 'Friday'
        WHEN 7 THEN 'Saturday'
    END AS day_name,
    COUNT(*) AS total_patients,
    SUM(ADMITHOS = 1) AS admitted_patients,
    ROUND(
        SUM(ADMITHOS = 1) * 100.0 / COUNT(*),
        2
    ) AS admission_rate_percentage
FROM ed_visits
GROUP BY VDAYR;

SELECT *
FROM vw_admission_by_day
ORDER BY day_code;

CREATE OR REPLACE VIEW vw_admission_by_region AS
SELECT
    REGION,
    REGION_NAME,
    COUNT(*) AS total_patients,
    SUM(ADMITHOS = 1) AS admitted_patients,
    ROUND(
        SUM(ADMITHOS = 1) * 100.0 / COUNT(*),
        2
    ) AS admission_rate_percentage
FROM ed_visits
GROUP BY REGION, REGION_NAME;

SELECT *
FROM vw_admission_by_region
ORDER BY admission_rate_percentage DESC;

CREATE OR REPLACE VIEW vw_wait_time_by_region AS
SELECT
    REGION,
    REGION_NAME,
    COUNT(WAITTIME) AS valid_wait_records,
    ROUND(AVG(WAITTIME), 2) AS avg_wait_minutes,
    ROUND(MIN(WAITTIME), 2) AS min_wait_minutes,
    ROUND(MAX(WAITTIME), 2) AS max_wait_minutes
FROM ed_visits
WHERE WAITTIME IS NOT NULL
GROUP BY REGION, REGION_NAME;

SELECT *
FROM vw_wait_time_by_region
ORDER BY avg_wait_minutes DESC;

CREATE OR REPLACE VIEW vw_visit_length_by_region AS
SELECT
    REGION,
    REGION_NAME,
    COUNT(LOV) AS valid_visit_records,
    ROUND(AVG(LOV), 2) AS avg_visit_minutes,
    ROUND(MIN(LOV), 2) AS min_visit_minutes,
    ROUND(MAX(LOV), 2) AS max_visit_minutes
FROM ed_visits
WHERE LOV IS NOT NULL
GROUP BY REGION, REGION_NAME;

SELECT *
FROM vw_visit_length_by_region
ORDER BY avg_visit_minutes DESC;

CREATE OR REPLACE VIEW vw_discharge_destination AS
SELECT
    DISCHARGE_DESTINATION,
    COUNT(*) AS total_patients,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*)
         FROM ed_visits
         WHERE DISCHARGE_DESTINATION IS NOT NULL),
        2
    ) AS destination_percentage
FROM ed_visits
WHERE DISCHARGE_DESTINATION IS NOT NULL
GROUP BY DISCHARGE_DESTINATION;

SELECT *
FROM vw_discharge_destination
ORDER BY total_patients DESC;

CREATE OR REPLACE VIEW vw_boarding_time_kpis AS
SELECT
    COUNT(BOARDED) AS valid_boarding_records,
    ROUND(AVG(BOARDED), 2) AS avg_boarding_minutes,
    ROUND(MIN(BOARDED), 2) AS min_boarding_minutes,
    ROUND(MAX(BOARDED), 2) AS max_boarding_minutes,
    ROUND(
        AVG(BOARDED) / 60,
        2
    ) AS avg_boarding_hours
FROM ed_visits
WHERE BOARDED IS NOT NULL;

SELECT *
FROM vw_boarding_time_kpis;

CREATE OR REPLACE VIEW vw_boarding_time_distribution AS
SELECT
    CASE
        WHEN BOARDED <= 60 THEN '0-1 Hour'
        WHEN BOARDED <= 240 THEN '1-4 Hours'
        WHEN BOARDED <= 480 THEN '4-8 Hours'
        WHEN BOARDED <= 1440 THEN '8-24 Hours'
        ELSE 'Above 24 Hours'
    END AS boarding_time_range,

    COUNT(*) AS total_records,

    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*)
         FROM ed_visits
         WHERE BOARDED IS NOT NULL),
        2
    ) AS percentage

FROM ed_visits
WHERE BOARDED IS NOT NULL
GROUP BY
    CASE
        WHEN BOARDED <= 60 THEN '0-1 Hour'
        WHEN BOARDED <= 240 THEN '1-4 Hours'
        WHEN BOARDED <= 480 THEN '4-8 Hours'
        WHEN BOARDED <= 1440 THEN '8-24 Hours'
        ELSE 'Above 24 Hours'
    END;
    
    SELECT *
FROM vw_boarding_time_distribution
ORDER BY
    CASE boarding_time_range
        WHEN '0-1 Hour' THEN 1
        WHEN '1-4 Hours' THEN 2
        WHEN '4-8 Hours' THEN 3
        WHEN '8-24 Hours' THEN 4
        ELSE 5
    END;
    
    SELECT
    ADMITHOS,
    COUNT(*) AS total_records
FROM ed_visits
GROUP BY ADMITHOS
ORDER BY ADMITHOS;
