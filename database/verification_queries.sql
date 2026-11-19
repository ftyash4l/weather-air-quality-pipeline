USE weather_pipeline;

SHOW TABLES;

SELECT * FROM cities;

SELECT * FROM locations;

SELECT
    c.name,
    c.location_id,
    l.location_name
FROM cities c
LEFT JOIN locations l
    ON c.location_id = l.id;