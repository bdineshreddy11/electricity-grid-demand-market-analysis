USE electricity_grid;
DROP PROCEDURE IF EXISTS sp_refresh_electricity_star_schema;
DELIMITER //
CREATE PROCEDURE sp_refresh_electricity_star_schema()
BEGIN
    DECLARE v_source_count BIGINT DEFAULT 0;
    DECLARE v_fact_count BIGINT DEFAULT 0;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        DROP TEMPORARY TABLE IF EXISTS tmp_state_types;
        RESIGNAL;
    END;
    START TRANSACTION;
    DROP TEMPORARY TABLE IF EXISTS tmp_state_types;

    CREATE TEMPORARY TABLE tmp_state_types AS
    SELECT
        state_name,
        geography_type
    FROM DimState;
    DELETE FROM FactElectricityDemand;
    DELETE FROM DimState;
    DELETE FROM DimDate;
    DELETE FROM DimSource;
    INSERT INTO DimState (
        state_name,
        geography_type
    )
    SELECT
        s.state_name,
        COALESCE(
            MAX(t.geography_type),
            CASE
                WHEN LOWER(s.state_name) = 'all india'
                THEN 'Aggregate'
                ELSE 'Unclassified'
            END
        )
    FROM (
        SELECT DISTINCT
            COALESCE(
                NULLIF(TRIM(state), ''),
                'Unknown'
            ) AS state_name
        FROM electricity_normalized
    ) s
    LEFT JOIN tmp_state_types t
        ON s.state_name = t.state_name
    GROUP BY s.state_name;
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
        CAST(
            DATE_FORMAT(DATE(`timestamp`), '%Y%m%d')
            AS UNSIGNED
        ),
        DATE(`timestamp`),
        YEAR(`timestamp`),
        QUARTER(`timestamp`),
        MONTH(`timestamp`),
        MONTHNAME(`timestamp`),
        DAY(`timestamp`),
        DAYNAME(`timestamp`)
    FROM electricity_normalized
    WHERE `timestamp` IS NOT NULL;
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
    VALUES (
        0, NULL, NULL, NULL, NULL,
        'Unknown', NULL, 'Unknown'
    );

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

    -- Step 7: Refresh Fact table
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

    -- Step 8: Validate record counts
    SELECT COUNT(*)
    INTO v_source_count
    FROM electricity_normalized;

    SELECT COUNT(*)
    INTO v_fact_count
    FROM FactElectricityDemand;

    IF v_source_count <> v_fact_count THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT =
        'Refresh failed: normalized and fact counts do not match';
    END IF;

    COMMIT;

    DROP TEMPORARY TABLE IF EXISTS tmp_state_types;

    SELECT
        'Refresh completed successfully' AS status,
        v_source_count AS normalized_records,
        v_fact_count AS fact_records;

END //

DELIMITER ;
