SELECT VERSION();             -- Check MySQL server version

SHOW DATABASES;               -- List existing databases

Create database careflow_db;
Show databases;

Use careflow_db;
Select database();

CREATE TABLE ed_visits (
    visit_record_id BIGINT AUTO_INCREMENT PRIMARY KEY,

    VMONTH TINYINT,
    VDAYR TINYINT,
    REGION TINYINT,
    REGION_NAME VARCHAR(20),

    ARRTIME CHAR(4),
    ARRIVAL_HOUR TINYINT,

    WAITTIME DECIMAL(10,2),
    LOV DECIMAL(10,2),

    IMMEDR SMALLINT,
    TRIAGE_CATEGORY VARCHAR(40),

    ADMITHOS TINYINT,

    PATWT DECIMAL(12,5),

    ADISP SMALLINT,
    DISCHARGE_DESTINATION VARCHAR(50),

    BOARDED DECIMAL(10,2)
);

DESCRIBE ed_visits;