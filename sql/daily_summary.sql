-- Lowest, average and highest temperature for each day.
SELECT
    time_utc::date               AS day,
    COUNT(*)                     AS readings,
    MIN(temperature_c)           AS min_c,
    ROUND(AVG(temperature_c), 1) AS avg_c,
    MAX(temperature_c)           AS max_c
FROM weather_readings
GROUP BY day
ORDER BY day;
