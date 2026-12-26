-- One row per hour. Times are in UTC.
-- PRIMARY KEY means the same hour can never be saved twice.
CREATE TABLE IF NOT EXISTS weather_readings (
    time_utc      TIMESTAMP    PRIMARY KEY,
    temperature_c NUMERIC(4,1) NOT NULL
);
