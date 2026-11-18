CREATE DATABASE IF NOT EXISTS weather_pipeline CHARACTER SET utf8mb4;
USE weather_pipeline;

CREATE TABLE IF NOT EXISTS cities (
  id        INT AUTO_INCREMENT PRIMARY KEY,
  name      VARCHAR(50)  NOT NULL UNIQUE,
  latitude  DECIMAL(8,4) NOT NULL,
  longitude DECIMAL(8,4) NOT NULL
);

INSERT IGNORE INTO cities (name, latitude, longitude) VALUES
  ('Navi Mumbai', 19.0300, 73.0300),
  ('Delhi',       28.6100, 77.2100),
  ('Bengaluru',   12.9700, 77.5900),
  ('Chennai',     13.0800, 80.2700),
  ('Kolkata',     22.5700, 88.3600);

CREATE TABLE IF NOT EXISTS raw_responses (
  id         BIGINT AUTO_INCREMENT PRIMARY KEY,
  city_id    INT         NOT NULL,
  source     VARCHAR(20) NOT NULL,
  fetched_at DATETIME    NOT NULL,
  payload    JSON        NOT NULL,
  FOREIGN KEY (city_id) REFERENCES cities(id)
);

CREATE TABLE IF NOT EXISTS readings (
  id                 BIGINT AUTO_INCREMENT PRIMARY KEY,
  city_id            INT      NOT NULL,
  observed_at        DATETIME NOT NULL,
  temperature_c      DECIMAL(5,1),
  humidity_pct       SMALLINT,
  precipitation_mm   DECIMAL(6,2),
  wind_speed_kmh     DECIMAL(5,1),
  wind_direction_deg SMALLINT,
  pm2_5              DECIMAL(6,1),
  pm10               DECIMAL(6,1),
  us_aqi             SMALLINT,
  ozone              DECIMAL(6,1),
  nitrogen_dioxide   DECIMAL(6,1),
  UNIQUE KEY uq_reading (city_id, observed_at),
  FOREIGN KEY (city_id) REFERENCES cities(id)
);

CREATE TABLE IF NOT EXISTS forecasts (
  id                 BIGINT AUTO_INCREMENT PRIMARY KEY,
  city_id            INT      NOT NULL,
  issued_at          DATETIME NOT NULL,
  target_at          DATETIME NOT NULL,
  temperature_c      DECIMAL(5,1),
  humidity_pct       SMALLINT,
  precipitation_mm   DECIMAL(6,2),
  wind_speed_kmh     DECIMAL(5,1),
  wind_direction_deg SMALLINT,
  pm2_5              DECIMAL(6,1),
  pm10               DECIMAL(6,1),
  us_aqi             SMALLINT,
  ozone              DECIMAL(6,1),
  nitrogen_dioxide   DECIMAL(6,1),
  UNIQUE KEY uq_forecast (city_id, issued_at, target_at),
  FOREIGN KEY (city_id) REFERENCES cities(id)
);

CREATE TABLE IF NOT EXISTS pipeline_runs (
  id            INT AUTO_INCREMENT PRIMARY KEY,
  started_at    DATETIME    NOT NULL,
  finished_at   DATETIME,
  status        VARCHAR(10) NOT NULL,
  rows_loaded   INT NOT NULL DEFAULT 0,
  rows_rejected INT NOT NULL DEFAULT 0,
  error_message TEXT
);

USE weather_pipeline;

CREATE TABLE IF NOT EXISTS locations (

    id BIGINT AUTO_INCREMENT PRIMARY KEY,

    location_name VARCHAR(150) NOT NULL,

    city VARCHAR(100),

    state VARCHAR(100),

    country VARCHAR(100),

    latitude DECIMAL(10,6) NOT NULL,

    longitude DECIMAL(10,6) NOT NULL,

    source VARCHAR(30) DEFAULT 'user_search',

    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

    UNIQUE KEY uq_location_coordinates (latitude, longitude)

);

SHOW TABLES;
SELECT * FROM cities;