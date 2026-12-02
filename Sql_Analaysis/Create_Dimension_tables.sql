create database if not exists electricity_grid;
use electricity_grid;
# create dimension tables
# 1. Create DimState table
create table if not exists dimstate (
    state_key int auto_increment primary key,
    state_name varchar(100) not null,
    geography_type varchar(50) not null default 'Unclassified',
    UNIQUE KEY unique_state (state_name)
)engine=InnoDB;

# 2. Create DimDate table

create table if not exists dimdate (
    date_key INT PRIMARY KEY,
    full_date DATE UNIQUE,
    year INT,
    quarter INT,
    month_number INT,
    month_name VARCHAR(20),
    day_number INT,
    day_name VARCHAR(20)
) ENGINE=InnoDB;

#3. Create DimSource table
create table if not exists dimsource (
    source_key INT AUTO_INCREMENT PRIMARY KEY,
    source_name VARCHAR(100) NOT NULL,
    source_type VARCHAR(100) NOT NULL,
    source_kind VARCHAR(100) NOT NULL,
    UNIQUE KEY unique_source (
        source_name,
        source_type,
        source_kind
    )
) ENGINE=InnoDB;

# fact table
# 4. Create FactElectricityDemand table
create table if not exists FactElectricityDemand (
    source_row_id INT PRIMARY KEY,
    state_key INT NOT NULL,
    date_key INT NOT NULL,
    source_key INT NOT NULL,
    collected_at DATETIME,
    observation_timestamp DATETIME,
    source_record_id VARCHAR(50),
    demand_mw DOUBLE,
    peak_mw DOUBLE,
    frequency_hz DOUBLE,

    FOREIGN KEY (state_key)
        REFERENCES DimState(state_key),

    FOREIGN KEY (date_key)
        REFERENCES DimDate(date_key),

    FOREIGN KEY (source_key)
        REFERENCES DimSource(source_key),

    INDEX idx_state (state_key),
    INDEX idx_date (date_key),
    INDEX idx_source (source_key)
) ENGINE=InnoDB;

# insert an dimstate record for unknown state:
INSERT INTO DimState (state_name, geography_type)
SELECT DISTINCT
    COALESCE(NULLIF(TRIM(state), ''), 'Unknown'),
    CASE
        WHEN LOWER(TRIM(state)) = 'all india'
        THEN 'Aggregate'
        ELSE 'Unclassified'
    END
FROM electricity_normalized;

#insert an dimdate record for unknown date:
INSERT INTO DimDate (
    date_key,
    full_date,
    year,
    quarter,
    month_number,
    month_name,
    day_number,
    day_name
)
SELECT DISTINCT
    CAST(DATE_FORMAT(DATE(`timestamp`), '%Y%m%d') AS UNSIGNED),
    DATE(`timestamp`),
    YEAR(`timestamp`),
    QUARTER(`timestamp`),
    MONTH(`timestamp`),
    MONTHNAME(`timestamp`),
    DAY(`timestamp`),
    DAYNAME(`timestamp`)
FROM electricity_normalized
WHERE `timestamp` IS NOT NULL;

# insert an dimsource record for unknown source:
INSERT INTO DimSource (
    source_name,
    source_type,
    source_kind
)
SELECT DISTINCT
    COALESCE(NULLIF(TRIM(source), ''), 'Unknown'),
    COALESCE(NULLIF(TRIM(source_type), ''), 'Unknown'),
    COALESCE(NULLIF(TRIM(source_kind), ''), 'Unknown')
FROM electricity_normalized;
# insert a recored factelectricitydemand record for unknown source:
INSERT INTO FactElectricityDemand (
    source_row_id,
    state_key,
    date_key,
    source_key,
    collected_at,
    observation_timestamp,
    source_record_id,
    demand_mw,
    peak_mw,
    frequency_hz
)
SELECT
    n.id,
    st.state_key,
    COALESCE(dt.date_key, 0),
    src.source_key,
    n.collected_at,
    n.`timestamp`,
    n.source_record_id,
    n.demand_mw,
    n.peak_mw,
    n.frequency_hz

FROM electricity_normalized n

INNER JOIN DimState st
    ON st.state_name =
       COALESCE(NULLIF(TRIM(n.state), ''), 'Unknown')

LEFT JOIN DimDate dt
    ON dt.full_date = DATE(n.`timestamp`)

INNER JOIN DimSource src
    ON src.source_name =
       COALESCE(NULLIF(TRIM(n.source), ''), 'Unknown')
    AND src.source_type =
       COALESCE(NULLIF(TRIM(n.source_type), ''), 'Unknown')
    AND src.source_kind =
       COALESCE(NULLIF(TRIM(n.source_kind), ''), 'Unknown');
       