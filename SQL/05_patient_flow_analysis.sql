USE careflow_db;

SELECT
    ARRIVAL_HOUR,
    COUNT(*) AS total_arrivals,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*)
         FROM ed_visits
         WHERE ARRIVAL_HOUR IS NOT NULL),
        2
    ) AS arrival_percentage,
    RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS demand_rank
FROM ed_visits
WHERE ARRIVAL_HOUR IS NOT NULL
GROUP BY ARRIVAL_HOUR
ORDER BY ARRIVAL_HOUR;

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
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM ed_visits),
        2
    ) AS arrival_percentage
FROM ed_visits
GROUP BY VDAYR
ORDER BY VDAYR;





SELECT
    VMONTH AS month_number,
    MONTHNAME(
        STR_TO_DATE(VMONTH, '%m')
    ) AS month_name,
    COUNT(*) AS total_arrivals,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM ed_visits),
        2
    ) AS arrival_percentage
FROM ed_visits
GROUP BY VMONTH
ORDER BY VMONTH;

SELECT
    TRIAGE_CATEGORY,
    COUNT(*) AS total_patients,
    COUNT(WAITTIME) AS valid_wait_records,
    ROUND(AVG(WAITTIME), 2) AS avg_wait_minutes,
    ROUND(MIN(WAITTIME), 2) AS min_wait_minutes,
    ROUND(MAX(WAITTIME), 2) AS max_wait_minutes
FROM ed_visits
WHERE WAITTIME IS NOT NULL
GROUP BY TRIAGE_CATEGORY
ORDER BY avg_wait_minutes DESC;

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
GROUP BY TRIAGE_CATEGORY
ORDER BY admission_rate_percentage DESC;

SELECT
    CASE
        WHEN ADMITHOS = 1 THEN 'Admitted'
        WHEN ADMITHOS = 0 THEN 'Not Admitted'
    END AS admission_status,
    COUNT(*) AS total_patients,
    ROUND(AVG(LOV), 2) AS avg_length_of_visit_minutes,
    ROUND(AVG(LOV) / 60, 2) AS avg_length_of_visit_hours,
    ROUND(MIN(LOV), 2) AS minimum_visit_minutes,
    ROUND(MAX(LOV), 2) AS maximum_visit_minutes
FROM ed_visits
WHERE ADMITHOS IN (0, 1)
  AND LOV IS NOT NULL
GROUP BY ADMITHOS
ORDER BY ADMITHOS DESC;

SELECT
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
GROUP BY VDAYR
ORDER BY VDAYR;

SELECT
    REGION_NAME,
    COUNT(*) AS total_patients,
    SUM(ADMITHOS = 1) AS admitted_patients,
    ROUND(
        SUM(ADMITHOS = 1) * 100.0 / COUNT(*),
        2
    ) AS admission_rate_percentage
FROM ed_visits
GROUP BY REGION, REGION_NAME
ORDER BY admission_rate_percentage DESC;

SELECT
    REGION_NAME,
    COUNT(*) AS total_patients,
    COUNT(WAITTIME) AS valid_wait_records,
    ROUND(AVG(WAITTIME), 2) AS avg_wait_minutes,
    ROUND(AVG(WAITTIME) / 60, 2) AS avg_wait_hours
FROM ed_visits
GROUP BY REGION, REGION_NAME
ORDER BY avg_wait_minutes DESC;

SELECT
    REGION_NAME,
    COUNT(*) AS total_patients,
    COUNT(LOV) AS valid_visit_records,
    ROUND(AVG(LOV), 2) AS avg_visit_minutes,
    ROUND(AVG(LOV) / 60, 2) AS avg_visit_hours
FROM ed_visits
GROUP BY REGION, REGION_NAME
ORDER BY avg_visit_minutes DESC;

SELECT
    DISCHARGE_DESTINATION,
    COUNT(*) AS total_patients,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*)
         FROM ed_visits
         WHERE DISCHARGE_DESTINATION IS NOT NULL),
        2
    ) AS percentage
FROM ed_visits
WHERE DISCHARGE_DESTINATION IS NOT NULL
GROUP BY DISCHARGE_DESTINATION
ORDER BY total_patients DESC;

SELECT
    COUNT(*) AS valid_boarding_records,
    ROUND(AVG(BOARDED), 2) AS avg_boarding_minutes,
    ROUND(AVG(BOARDED) / 60, 2) AS avg_boarding_hours,
    ROUND(MIN(BOARDED), 2) AS min_boarding_minutes,
    ROUND(MAX(BOARDED), 2) AS max_boarding_minutes
FROM ed_visits
WHERE BOARDED IS NOT NULL;

SELECT
    COUNT(*) AS valid_records,
    ROUND(AVG(BOARDED), 2) AS average_minutes,
    ROUND(MIN(BOARDED), 2) AS minimum_minutes,
    ROUND(MAX(BOARDED), 2) AS maximum_minutes,
    ROUND(STDDEV(BOARDED), 2) AS standard_deviation_minutes,
    ROUND(
        AVG(CASE WHEN BOARDED > 1440 THEN 1.0 ELSE 0.0 END) * 100,
        2
    ) AS percentage_over_24_hours
FROM ed_visits
WHERE BOARDED IS NOT NULL;

SELECT
    CASE
        WHEN BOARDED <= 60 THEN '0–1 hour'
        WHEN BOARDED <= 240 THEN '1–4 hours'
        WHEN BOARDED <= 480 THEN '4–8 hours'
        WHEN BOARDED <= 1440 THEN '8–24 hours'
        ELSE 'Above 24 hours'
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
        WHEN BOARDED <= 60 THEN '0–1 hour'
        WHEN BOARDED <= 240 THEN '1–4 hours'
        WHEN BOARDED <= 480 THEN '4–8 hours'
        WHEN BOARDED <= 1440 THEN '8–24 hours'
        ELSE 'Above 24 hours'
    END
ORDER BY
    CASE boarding_time_range
        WHEN '0–1 hour' THEN 1
        WHEN '1–4 hours' THEN 2
        WHEN '4–8 hours' THEN 3
        WHEN '8–24 hours' THEN 4
        ELSE 5
    END;
    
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

SELECT
    SUM(WAITTIME < 0) AS negative_wait_records,
    SUM(LOV < 0) AS negative_visit_records,
    SUM(BOARDED < 0) AS negative_boarding_records,
    SUM(PATWT <= 0) AS invalid_survey_weights
FROM ed_visits;


    